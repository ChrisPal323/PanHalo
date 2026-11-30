export const meta = {
  name: 'r4-close-definition',
  description: 'P1 r4: two more independent reviews of a design definition (strength and physics; the founder\'s eye and the user\'s hands), then the closing revision that resolves every finding',
  phases: [
    { title: 'Lens reviews', detail: 'strength, physics and tolerances; the founder\'s eye and the user\'s hands', model: 'opus' },
    { title: 'Close', detail: 'closing revision of the definition: every finding resolved with numbers' },
  ],
}

const PRE = `You are an engineer on a hardware project: prototype P1 of a glass pan lid with a battery fume extractor on top (redesign round r4). The repository is /home/user/PanHalo (git, branch main). Other engineers work in the same working tree at the same time.

READ FIRST, in this order: HANDOFF.md (section 1 is the founder's notes word for word: they are the job; section 4 is how to work); proto/PROTO_BRIEF.md sections 10.12 to the end (10.15 onward are the lead engineer's rulings for this round; they are binding; a later section wins over an earlier one); then the files your task names.

RULES
- Write for the founder (a mechanical-engineering student): plain words, short sentences, numbers with units (SI; pan sizes in inches). Mark estimates "(est.)" and anything nobody has confirmed "UNCONFIRMED". Say what you checked and how.
- Never write AI model names or AI tool names into project files. Never put the founder's name, e-mail address or the product's name into a web search or any request to an outside service. The shared web-search allowance of this project is used up: work from the repository's research files (proto/research/R1 to R13) and from calculation.
- Verify, do not assume: measure on the model (python3 with CadQuery 2.8; "cd proto/cad/p1 && python3 assembly.py" builds all parts in about 70 s; assembly.build(only=[...module names...]) builds single modules; proto/cad/p1/review/r4_tools.py has picture and STEP round-trip helpers), re-compute the number with your own script.
- Stay inside your task's files. Do not edit the model modules (proto/cad/p1/*.py).
- If your output files already exist when you start (an earlier engineer on this job was interrupted), read them and continue from where they stop.
- Save early and often. Commit at least every 20 minutes and when you finish: "git add <your files>" (never "git add -A" or "git add ."), "git commit -m '<what; say unfinished if it is>'", then "git push origin main". If git says index.lock exists, wait a few seconds and retry. Never rebase, reset, stash, amend, switch branch or touch other people's uncommitted files. If the push is refused, leave it: the lead pushes.
- Append one line to proto/docs/r4/AGENT_LOG.md when you start, at each commit and when you finish:  echo "- $(date -u +%H:%M) <your job name>: <what is done, what is next>" >> proto/docs/r4/AGENT_LOG.md   and include that file in your commits.
- Your final message is read by the lead engineer, not the founder: 150 to 300 words, facts only: what you delivered (file paths), the decisions or findings with their key numbers, what is unconfirmed, and what the lead must rule on.

`

const PKG = {
  lid: {
    files: 'proto/docs/r4/R4_rim.md and proto/docs/r4/R4_cartridge.md (scripts in proto/docs/r4/lid/)',
    general: 'proto/docs/r4/R4_lid_review.md',
    notes: 'no glass fibre near food and filters reasonably safe; a replacement filter cartridge and what it looks like; the parts that get dirty are cleanable; no visible bolt heads, especially around the rim; the exact bolt modelled; parts structurally sound and actually required',
    physics: 'the rim: thread strength of the blind M3 threads in the top ring\'s bosses (stripping, the boss wall), the screw\'s clamp force against the edge tube\'s and gaskets\' reaction, the metal-to-metal stop, the countersink\'s remaining metal, flatness and stiffness of both rings between screws, thermal growth of the rim against the glass on a gas flame (the r3 numbers in proto/docs/P1_r2_lid_group.md sections 4.1, 4.2, 9), the tolerance stack that decides whether a head is flush under the pan silicone, the mass. The cartridge: pressure loss of the pleat pack and carbon at Low 4.0, Medium 5.1 and High 7.2 L/s against the r3 budget (proto/research/R5 and R12), every flow area of proto/docs/P1_r2_lid_group.md section 6, the seals\' squeeze and the force to seat and remove the unit by hand, temperatures of every plastic against its limit (section 8 of the lid definition), thermal growth of a printed frame in the machined cap, what holds the unit when the lid is turned over or dropped, the filter\'s life estimate',
    lead: 'section C', scriptdir: 'lid',
    hands: 'changing the cartridge with wet or greasy hands; putting it in the wrong way or leaving it out; a basket pushed on crooked; washing the basket, glass and rim in a sink and (wrongly) in a dishwasher; closing the rim upside down alone at a kitchen table with the glass, gasket and tube staying in place; bonding the pan silicone over the screw heads and opening the rim again after a broken glass; making a cartridge with scissors, the pleating press and a tube of sealant; what the rim looks like from every side in the STEP',
  },
  rim: {
    files: 'proto/docs/r4/R4_rim.md (its scripts are proto/docs/r4/lid/rim_r4_check.py and r4_lid_lib.py; the same engineer is writing the cartridge definition R4_cartridge.md in that folder at this moment: do not touch the cartridge files)',
    general: 'proto/docs/r4/R4_rim_review.md',
    inlineGeneral: true,
    scriptdir: 'lid',
    notes: 'no visible bolt heads, "especially around the rim"; the exact bolt modelled in the STEP; parts structurally sound and actually required',
    physics: 'thread strength of the blind M3 threads in the top ring\'s bosses (stripping, the boss wall of 0.9 mm in tension and bending, a lid dropped on its rim), the screw\'s clamp force against the reaction of the edge tube and gaskets, the metal-to-metal stop and what the bosses and pads do when tolerances stack, the countersink\'s remaining metal and whether every real head (McMaster 6.0 x 1.7 and the ISO extremes) ends flush or under, flatness and stiffness of both rings between screws compared with r3, thermal growth of the rim against the glass on a gas flame (the r3 numbers in proto/docs/P1_r2_lid_group.md sections 4.1, 4.2 and 9), the mass, and every claim that a size holding the glass, the tube gland or the pan range is unchanged (rebuild the r3 and the defined r4 sections and compare)',
    hands: 'closing the rim upside down alone at a kitchen table with the glass, gasket and tube staying in place (the tape, the bowl, the turn-over); finding the threads by turning the top ring to its stops; a screw that bottoms or a thread that is tight after anodising; bonding the pan silicone over twelve screw heads with paper squares and waiting 72 h; opening the rim again after a broken glass and bonding a new ring (how many rings does the sheet on the purchase list really give: its size is 500 x 500 mm, the ring is 326 mm across); what the rim looks like from above, from the side, from a low angle and from below in the STEP: is any fastener, hole, boss or step visible, and does the band still read as one clean ring',
    lead: 'section C, points 1 and 2',
  },
  cart: {
    files: 'proto/docs/r4/R4_cartridge.md (the cartridge\'s design) and proto/docs/r4/R4_cartridge_use.md (making it, changing it, its life, cleaning, the product version), both written from the lead\'s baseline proto/docs/r4/R4_cartridge_baseline.md (scripts in proto/docs/r4/lid/ with names beginning cart_; the rim files in that folder belong to another job: do not touch them)',
    general: 'proto/docs/r4/R4_cart_review.md',
    inlineGeneral: true,
    scriptdir: 'lid',
    notes: 'no glass fibre near food and filters reasonably safe; a replacement filter cartridge and what it looks like; the parts that get dirty are cleanable; parts structurally sound and actually required',
    physics: 'pressure loss of the pleat pack and carbon at Low 4.0, Medium 5.1 and High 7.2 L/s against the r3 budget (proto/research/R5 and R12), every flow area of proto/docs/P1_r2_lid_group.md section 6, the seals\' squeeze and the force to seat and remove the unit by hand, temperatures of every plastic against its limit (section 8 of the lid definition), thermal growth of a printed frame in the machined cap, what holds the unit when the lid is turned over or dropped, the filter\'s life estimate',
    hands: 'changing the cartridge with wet or greasy hands; putting it in the wrong way or leaving it out; lifting it out of an upturned greasy lid without tipping dust or fluff onto the lid; a basket pushed on crooked; washing the basket, glass and rim in a sink and (wrongly) in a dishwasher; making a cartridge with scissors, the pleating press and a tube of sealant, including the oven check; what the cartridge looks like in the STEP and in the founder\'s hand',
    lead: 'section C, points 3 and 4',
  },
  joint: {
    files: 'proto/docs/r4/R4_joint.md (scripts in proto/docs/r4/joint/)',
    general: 'proto/docs/r4/R4_joint_review.md',
    notes: 'the upper lid\'s twist and lock: "the tabs coming from the lower lid are absolutely gonna break, these need to be super rigid and provide a twist fit that isn\'t too hard to twist apart again"; "make this gap that lets air in more intentional, right now it just looks like a missing gap on the bottom"; the exhaust lip with trapped nuts showing: heat-set inserts instead; no visible bolt heads; parts structurally sound and actually required',
    physics: 'the whole load path when the lid (1.40 kg lower lid) is lifted by the head with a shock factor of 3 and nylon at 130 C, and when the head is pushed sideways with 50 N on a pan: every section from the fingers to the glass (bearing, shear, bending at roots, the inserts, the column screws and sleeves, the collar and neck, the hub flange on its gasket and the glass under it), creep of nylon under the preload, the preload element\'s force over the tolerance stack (plus or minus 0.35 mm) and over temperature, the twist torque to lock and unlock cold, at 100 C, dry and greasy, the detent, thermal growth of the nylon drum against the aluminium hub (20 to 110 C) at every fit of the bayonet, every fresh-air flow section against its r3 value, the seam\'s entry area',
    lead: 'section A', scriptdir: 'joint',
    hands: 'fitting the upper lid without looking, with greasy hands, at the wrong angle, pressing too hard or twisting past the stop; twisting it off when hot; carrying the lid by the head and knocking the head on a shelf; whether the hub\'s lock features look strong in the STEP of the lower lid alone; what is seen through the fresh-air gap from every height; cleaning the hub and the drum\'s inlet; installing the heat-set inserts in the column heads and collar with a soldering iron (access, order, what happens when one goes in crooked); reaching every screw with its key',
  },
  head: {
    files: 'proto/docs/r4/R4_head.md (mechanics) and proto/docs/r4/R4_head_light_port.md (the light and the USB port), both written from the lead\'s baseline proto/docs/r4/R4_head_baseline.md (scripts in proto/docs/r4/head/)',
    general: 'proto/docs/r4/R4_head_review.md',
    inlineGeneral: true,
    notes: 'the button "is easy to press and if stored in a drawer or something could cause issues, so maybe let\'s just make it smaller and make sure the button feels good, it looks like right now it would wobble around"; "the LEDs should look more like from the V2 design review, like that light-up chamfer instead of flat on top ... makes the product look a lot more premium and shouldn\'t cost extra"; hiding bolt heads; the USB-C port: with the plug removed "you can see inside the PCB and stuff too much"; parts structurally sound and actually required',
    physics: 'the closure: lugs, hard stop and latch under 5 N m of twist in both directions, the 45 N lift with shock through the cap, squeezing the cup between fingers (ovalising against the lugs\' overlap), MJF tolerances of plus or minus 0.3 at every fit and thermal growth to 70 C, rattle; the button: the stack over the switch with every tolerance (pre-travel 0.05 to 0.3 mm, never held down, always clicks), the flexure\'s stiffness, stress and fatigue, creep at 60 C, what a 30 N press does; the light: an independent estimate of the evenness along a lit segment for the chosen ring section and material (your own small Monte Carlo of diffuse scattering and reflection, with the assumptions stated), brightness at the LED currents of proto/pcb/head_board/DESIGN.md, leaks; the battery pocket\'s temperature with the new insulation (heat balance of proto/docs/P1_architecture_r2.md 5.9); the height stack, nominal and worst case',
    lead: 'section B', scriptdir: 'head',
    hands: 'the lid in a drawer under other utensils (can anything press the button; can the cap come open); pressing the button with a wet thumb or a knuckle; what the cook sees of the light from across the kitchen in daylight and what each pattern means; opening the head for the battery and closing it again (alignment marks, which way to turn, what can be pinched: wires, the board); plugging a USB-C cable with a thick plug and what is visible in the port; lifting the hot lid by the head with a towel; the look of the head from every side in the STEP: seams, gaps, the latch, the chamfer ring unlit',
  },
}

const flow = (args && args.flow) || 'none'
if (!PKG[flow]) throw new Error('pass args.flow = lid | rim | cart | joint | head')
const p = PKG[flow]

const PHYS = `YOUR JOB (name: lens review ${flow}: strength, physics and tolerances): an independent audit of the numbers in the design definition ${p.files}, before anything is modelled. You did not write it. Another reviewer has made a general review (${p.general}); you go deep on the engineering numbers only.

Yours: proto/docs/r4/R4_${flow}_review_physics.md and scripts under proto/docs/r4/review/${flow}_physics/.

Recompute, with your own scripts and the real geometry (build mock solids from the definition's parameters against the r3 parts of proto/cad/p1 where shapes matter), every number the definition rests on. In particular: ${p.physics}. For each: the definition's value, your value, the method and the assumptions, and whether the brief's limits hold (10.15: no load-carrying nylon cantilever under 2.0 mm; nylon 3 MPa long-term and 12 MPa in a shock at 110 C; root radii 0.5 or more; the rulings of 10.16 to 10.19). Use worst-case tolerances by process (proto/cad/p1/fits.py; proto/research/R1_jlc_processes.md section 6; R9), and material data with its source (PA12 from MJF loses about half its strength by 110 to 130 C; state what you use).

Write: a table "quantity / definition says / recomputed / limit / verdict", then findings numbered with class BLOCKER / MAJOR / MINOR, the evidence, and the fix you propose with numbers; then what you could not check and why. Under 300 lines. Aim for about 25 minutes.`

const HANDS = `YOUR JOB (name: lens review ${flow}: the founder's eye and the user's hands): an independent review of the design definition ${p.files} from two sides: the founder, who will open the STEP file and judge every detail by eye and has already rejected the last revision for looking unfinished; and the people who assemble, use, clean and service the lid. You did not write the definition. Another reviewer has made a general review (${p.general}); you look only at what a person sees and does.

Yours: proto/docs/r4/R4_${flow}_review_hands.md and scripts or pictures under proto/docs/r4/review/${flow}_hands/.

Do
1. Take the founder's own sentences for this package (${p.notes}) one by one: would the founder, looking at the model this definition leads to, say "yes, that is what I meant"? Build quick mock-up solids from the definition's numbers where the look decides it (proto/cad/p1/review/r4_tools.picture renders any shapes), look at the pictures yourself, and say what the founder will see: seams, gaps, steps, parts that look thin, anything that looks like a fix rather than a design.
2. Walk through, step by step and in the first person, these situations and any other you think of: ${p.hands}. At each step: what the hand does, what can go wrong, what the design does about it.
3. Assembly by a student at home with hex keys, screwdrivers, a knife, a ruler, a multimeter, an FDM printer and (new) a soldering iron: every step of the definition's assembly order, the mistakes that are easy to make, and whether a mistake can be seen and undone.
4. Cost and part count: does the definition add cost against r3 where the founder said "shouldn't cost extra"; is every new part needed; is anything left that only exists to hide or hold something.

Write: findings numbered with class BLOCKER (the founder's complaint is not answered, or a person cannot do the step) / MAJOR / MINOR, what you saw or walked through, and the change you propose with numbers. Then a short list of what is good and should not be changed by later corrections. Under 300 lines. Aim for about 25 minutes.`

const CLOSE = `YOUR JOB (name: closing revision ${flow}): close the design definition ${p.files}. Three independent reviews are written: the general review ${p.general}, the strength and physics audit proto/docs/r4/R4_${flow}_review_physics.md, and the founder's-eye and user's-hands review proto/docs/r4/R4_${flow}_review_hands.md. You are the senior engineer who decides: resolve every finding, so that a model engineer can follow the definition without asking anybody.

Yours: the definition file(s) themselves (you revise them in place: mark the result "Revision B, closed" at the top and keep a short record of what changed), their scripts under proto/docs/r4/${p.scriptdir}/, and proto/docs/r4/R4_${flow}_closing.md.

If one of the three review files is missing or does not yet end with its verdict or its findings list, its reviewer is still writing: wait up to 12 minutes (look every 2 minutes) while you read the rest, then go on with what exists and say so in your closing file.

Do
1. Read the definition, its scripts, the three reviews, and the brief's rulings 10.15 to the end again (10.23 fasteners, 10.24 filter and 10.25 motor were written after the definition was started: make the definition agree with them).
2. For every finding of every review decide: accepted (change the design: new numbers, checked with the definition's scripts, which you update and re-run), accepted in part (say which part and why), or rejected (show the measurement or the calculation that proves the finding wrong). Where two reviews contradict each other, decide and say why. Where a finding shows that a concept does not work, replace the concept, do not patch it: the founder rejected the last revision for parts that would break, wobble or look unfinished, and wants quality before price ("I'd rather do quality engineering and raise the price 10 dollars than the opposite").
3. Bring the definition's closing sections in line with the changes: parts new / changed / deleted, the parameter block for the model (exact and final: the model engineer pastes it), the checks the model must pass (add a row for every accepted finding so that it cannot come back), the assembly, use and service steps, risks and UNCONFIRMED.
4. Re-run every script of the definition; look at the sketches again; state the final key numbers.
5. Write proto/docs/r4/R4_${flow}_closing.md: a table "finding (review, number, class) -> decision -> what changed in the definition (section, numbers) or the proof it is wrong", then "For the lead": only the genuine choices that need the lead's ruling (each with your recommendation and what it costs either way), then "Not confirmed by anybody" (what only a built part can show).
Aim for about 45 minutes. A closed definition with every blocker and major finding resolved comes first; minor findings after.`

const NOTES = `\n\nTHE LEAD'S NOTES: read proto/docs/r4/LEAD_NOTES.md, ${p.lead}: points the lead engineer wants examined and, in the closing revision, decided with numbers.${(args && args.notes) ? ' Also: ' + args.notes : ''}\n`
const GENERAL = `YOUR JOB (name: review of R4_${flow}): independent first-round review of the design definition ${p.files} (written by another engineer) before anything is modelled. You did not write it. Your job is to find what is wrong, missing or cannot be built, not to praise it.

Yours: ${p.general} and scripts under proto/docs/r4/review/R4_${flow}/. Do not edit the definition, the model modules, the guides or the order files.

Do: read the definition and its scripts; re-compute its key numbers yourself with your own short scripts; build the r3 neighbours from the model (proto/cad/p1) and test the definition's claimed clearances against them; check every ruling of brief 10.15 to the end that applies, line by line (a table: ruling, met / not met / partly, evidence); check manufacturability against proto/research/R1_jlc_processes.md section 6 and R9_lid_parts_and_jlc.md (JLCCNC), and the fastener data against proto/research/R13_fasteners_inserts.md and proto/cad/p1/bought/fasteners.py; walk through the assembly, use and service steps looking for a step that cannot be done with basic hand tools or in the stated order; look for the founder's complaints coming back in another form.

Write: findings numbered, each with its class (BLOCKER / MAJOR / MINOR), the evidence and the fix you propose with numbers. Then a short list "confirmed by recomputation". Then your verdict: ready to model / ready after the listed fixes / needs redesign of <which part>. Under 400 lines. Aim for about 20 minutes.`

const thunks = [
  () => agent(PRE + PHYS + NOTES, { label: 'lens ' + flow + ': strength and physics', phase: 'Lens reviews', model: 'opus', effort: 'xhigh' }),
  () => agent(PRE + HANDS + NOTES, { label: 'lens ' + flow + ': founder\'s eye and hands', phase: 'Lens reviews', model: 'opus', effort: 'xhigh' }),
]
if (p.inlineGeneral) thunks.push(() => agent(PRE + GENERAL, { label: 'general review ' + flow, phase: 'Lens reviews', model: 'opus', effort: 'xhigh' }))
const [phys, hands] = (args && args.closeOnly) ? ['(reviews already written)', '(reviews already written)'] : await parallel(thunks)
const closing = await agent(PRE + CLOSE + NOTES, { label: 'closing revision ' + flow, phase: 'Close', model: 'opus', effort: 'xhigh' })
return { package: flow, physics: phys, hands, closing }
