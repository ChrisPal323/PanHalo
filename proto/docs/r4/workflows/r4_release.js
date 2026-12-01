export const meta = {
  name: 'r4-release',
  description: 'P1 r4 release: integrate the packages, export and verify the assembly STEP, bring the order package and the guides up to date, final independent check',
  phases: [
    { title: 'Integrate', detail: 'assembly, full checks, STEP export with read-back, renders', model: 'opus' },
    { title: 'Documents', detail: 'order package and purchase list; assembly, cartridge and cleaning guides', model: 'opus' },
    { title: 'Final check', detail: 'the whole package as the founder receives it' },
    { title: 'Correct', detail: 'corrections of the final check', model: 'opus' },
  ],
}

const PRE = `You are an engineer on a hardware project: prototype P1 of a glass pan lid with a battery fume extractor on top (redesign round r4, release step). The repository is /home/user/PanHalo (git, branch main). Other engineers may work in the same working tree at the same time.

READ FIRST, in this order: HANDOFF.md (section 1 is the founder's notes word for word: they are the job; section 4 is how to work); proto/PROTO_BRIEF.md sections 10.12 to the end (10.15 onward are the lead engineer's rulings for this round; they are binding; a later section wins over an earlier one and over every definition); PROGRESS.md; proto/docs/r4/ (the definitions R4_*.md, their reviews, the packages' hand-over notes HANDOVER_*.md and independent checks *_check.md); proto/docs/r4/LEAD_NOTES_release.md (the lead's notes for this step: what each job must not forget); then the files your task names.

RULES
- Write for the founder (a mechanical-engineering student): plain words, short sentences, numbers with units (SI; pan sizes in inches). Mark estimates "(est.)" and anything nobody has confirmed "UNCONFIRMED". Say what you checked and how. Never claim a check you did not run.
- Never write AI model names or AI tool names into project files. Never put the founder's name, e-mail address or the product's name into a web search or any request to an outside service.
- Verify on the files, not on intentions: build, export, read back, measure, render and LOOK at the pictures (open each PNG) before you report anything.
- If your output files already exist when you start (an earlier engineer on this job was interrupted), read them, read the last lines of proto/docs/r4/AGENT_LOG.md and "git log --oneline -15", and continue from where the work stops; do not start again.
- Save early and often. Commit after every finished piece and at least every 20 minutes: "git add <your files>" (never "git add -A" or "git add ."), "git commit -m '<what; say unfinished if it is>'", then "git push origin main". If git says index.lock exists, wait a few seconds and retry. Never rebase, reset, stash, amend, switch branch or touch other people's uncommitted files. If the push is refused, leave it: the lead pushes. Files over 50 MB never go into git (the unzipped assembly STEP files are listed in .gitignore; the zip is committed).
- Append one line to proto/docs/r4/AGENT_LOG.md when you start, at each commit and when you finish:  echo "- $(date -u +%H:%M) <your job name>: <what is done, what is next>" >> proto/docs/r4/AGENT_LOG.md   and include that file in your commits.
- Your final message is read by the lead engineer, not the founder: 150 to 300 words, facts only: what you delivered (file paths), the key numbers, what failed or is unfinished, and what the lead must rule on.

`

const INTEGRATE = `YOUR JOB (name: I-model integration): make release r4 of the whole CadQuery model (proto/cad/p1) from the work of the round's packages (cartridge, rim, joint, head, boards), and export it.

Yours: proto/cad/p1/assembly.py, checks.py, lid_checks.py, puck_checks.py, export.py, part_style.py, revision.py, part_list.py, renders_simple.py, step_readback.py, review/write_assembly_only.py, review/lid_rows_of_checks.py, review/upper_rows_of_checks.py, README.md, DESIGN_NOTES.md, PART_LIST.md, STATUS.md (append only), everything under out/ and renders/, proto/docs/r4/RELEASE_r4.md and proto/docs/r4/INTEGRATION_findings.md.
Not yours: the part modules (lid_*.py, puck_*.py, boards.py, board_models.py, harness.py, params.py, params_r4_*.py, bought/). If a part is wrong, write the finding with numbers into INTEGRATION_findings.md and tell the lead in your final message. Plain mistakes of five lines or fewer (a wrong sign, a stale name, a missing sub-assembly tag) you may correct yourself; list each one.

Steps
1. Read every HANDOVER_*.md (their lists "changes needed in shared files") and every *_check.md. Build: "python3 assembly.py" must build every module; list the parts with masses.
2. part_style.py: a plain unique name and the true colour for every new or changed part (the light tray and the three window segments white; the gasket G1 black (brief 10.32); the pan silicone S1 red (brief 10.30); brass inserts brass; screws by their material from bought/fasteners.py; the boards keep the colours their package gives them: the head board white (brief 10.31), the fan board green, gold pads); only the glass dome is see-through. revision.py: release r4 (parts changed or new in round r4 carry _r4 in their file names; unchanged parts keep their tag; deleted parts' files are removed from out/ and listed); assembly file names out/P1_assembly_r4.step, P1_lower_lid_r4.step, P1_upper_lid_r4.step; .gitignore must list these three unzipped files.
3. checks.py and the two half check modules: call each package's r4_checks_<package>.run() and show its rows in the report; update or remove every older row that round r4 changes on purpose, each with a comment naming the ruling (brief section); interference: designed contacts only in ALLOWED, each with its reason; the height rows by brief 10.15; every flow-area row within 2 % of its r3 value or explained by a ruling; a row that fails if any Part still takes a screw or nut from fits.M3 / fits.M2 instead of bought/fasteners.py, and a row that lists every fastener set with its McMaster number. Run "python3 checks.py --quick" until clean, then start the full run in the background with its output in out/checks_p1.txt (it is slow: go on with steps 4 to 7 while it runs, then read the result). Every FAILED row is either corrected (if it is yours) or reported with numbers.
4. export.py: one STEP per part and the assembly STEP with named parts, true colours, the groups, the boards as coloured sub-assemblies, every fastener set named with its McMaster number. Read the assembly back with the XCAF reader (step_readback.py): every solid valid, names and colours as written, only the glass see-through, volumes as the model's. Also read back every single part STEP: every solid valid. Write out/P1_assembly_r4_readback.txt. Zip the assembly to out/P1_assembly_r4_step.zip and check that the zip is under 50 MB and opens.
5. out/fasteners_r4.csv, made by a script from the model (not by hand): McMaster part number, description, where it is used, how many one lid uses, pack size, packs to buy, how the number was confirmed (bought/fasteners.py). The same for the inserts and washers.
6. renders_simple.py: the whole lid, the axis section, both exploded views, and close-ups for round r4: the head from above (button, chamfer; one version with the three lit segments drawn light), the head's left side with the release pinhole (brief 10.38), the USB port with the cover open, the fresh-air inlet from glass level and from 20 and 45 degrees above it, the hub's lock features with the upper lid off, the rim from above and from a low angle, the exhaust seam looked into at a column, the filter cartridge in place and lifted out, the boards with the head cap off. Look at every picture; a fault you see is a finding.
7. Height (nominal and the worst cases of brief 10.15) and mass (3.0 and 4.0 mm glass) from the model; part_list.py; README.md, DESIGN_NOTES.md (a section for r4), STATUS.md.
8. proto/docs/r4/RELEASE_r4.md: the numbers of the release (parts, check rows passed and failed, STEP files written and read back, height, mass), the parts changed, new and deleted against r3, the pictures, and every open item.
Aim for about 70 minutes. If time runs short: the assembly STEP that is valid, read back and zipped comes first, then the checks, then the pictures, then the documents.`

const ORDER = `YOUR JOB (name: I-order order package): bring the order package to release r4, so that the founder can order from it without asking anybody.

Yours: proto/order/ (ORDER_GUIDE.md, PURCHASE_LIST.md, purchase_list.csv, STATUS.md, and the folders JLC3DP, JLCCNC, sheet_metal: the STEP files, drawings and order sheets of the made parts; JLCPCB and glass_dome are NOT changed: the boards and the glass drawing are released), proto/cad/p1/order.py and proto/cad/p1/order/ (the order sheets it writes), proto/cad/p1/lid_drawings.py and puck_drawings.py with proto/cad/p1/drawings/ (run them; correct a spec only where a drawing is wrong), proto/VERIFICATION.md.

Read: proto/docs/r4/RELEASE_r4.md and proto/cad/p1/out/fasteners_r4.csv (from the integration engineer), the hand-over notes of the packages, proto/research/R11 (links), R12 (filter), R13 (fasteners), brief 10.21 and 10.23 to 10.25, the r3 ORDER_GUIDE.md.

Do
1. order.py: one order sheet per made part of r4 (process, material, colour or finish, quantity for one lid and spares, the remarks the supplier needs, tolerances that matter, the revision); delete the sheets of deleted parts. Drawings: regenerate every changed machined or sheet part's PDF (and DXF for sheet parts) with the r4 title block; open one page of each and look at it.
2. Copy the order tree: for every made part its STEP (from proto/cad/p1/out/step, the r4 names), drawing and sheet into the right folder of proto/order/; remove files of deleted parts; a script (keep it in proto/cad/p1/review/) lists every made part of proto/cad/p1/PART_LIST.md against the tree and must report none missing and none stale.
3. ORDER_GUIDE.md for r4: what to order where, in which order, the gates (the motor check, the glass factory's confirmation, the "check before you pay" list), what changed since r3 in plain words, heat-set inserts and the soldering iron, home printing (the light tray and the window segments are home prints in white PETG by brief 10.31; the USB cover; the cartridge frame if its definition allows it).
4. PURCHASE_LIST.md and purchase_list.csv: complete the lines the r4 design sets: every fastener, washer and insert with its McMaster-Carr part number, the product address https://www.mcmaster.com/<part number>/, what it is, how many one lid uses, the pack size and the number of packs (from out/fasteners_r4.csv), how the number was confirmed, and the two stated exceptions of brief 10.23 item 4; the filter media and carbon of brief 10.24 with the exact pages from R12; white PETG filament for the light tray and segments (10.31); the pan silicone S1 as two sheets of opaque red food-grade silicone (10.30); the black silicone sheet for G1 (10.32); the 1.3 mm hex key (10.35); the soldering iron with insert tips (10.18, 10.23); the practice block and every other line a hand-over note asks for; remove lines r4 no longer uses (the M3 and M2 assortment kits, nuts, the aerogel sheet, the black M2 cap screws if they are gone); keep the motor note of brief 10.25 with the four-pack as a stated option. Totals recomputed. Every line keeps "how it was confirmed"; nothing is called confirmed that was only seen in a search result.
5. proto/VERIFICATION.md: the "check before you pay" list for r4 (open each purchase link and each McMaster page and compare with the list; the motor's three ruler checks if the four-pack is bought; the cable's pin order; the glass factory's written confirmation; the boards' datasheet checks as before) and what in release r4 is verified by model checks only (not built, not measured).
Aim for about 45 minutes.`

const GUIDES = `YOUR JOB (name: I-guides founder's guides): write the founder's guides for release r4. The founder builds this lid at home with basic hand tools; the guides are what they follow.

Yours: proto/guide/ASSEMBLY.md (rewrite for r4), proto/guide/FILTER_CARTRIDGE.md (new), proto/guide/CLEANING.md (new), proto/guide/img/ (pictures you make from the model), proto/START_HERE.md, proto/firmware/REQUIREMENTS_r4.md (new: the rules the firmware job must follow, collected from the definitions).

Read: the r3 proto/guide/ASSEMBLY.md and proto/START_HERE.md (keep their plain style), the definitions proto/docs/r4/R4_*.md (their sections "changed assembly steps", the cartridge's making procedure, the cleaning table, the firmware rules), the hand-over notes, proto/docs/r4/RELEASE_r4.md, proto/cad/p1/PART_LIST.md, proto/cad/p1/out/fasteners_r4.csv, proto/pcb/SIMPLIFIED_BUILD.md (the two hand tie-offs), brief 10.16 to 10.25.

Do
1. ASSEMBLY.md: every step in the order that works, checked in the model (each part can reach its place: use the model's assembly steps and the packages' sweeps). For each step: the parts by number and plain name, the fasteners by size and McMaster number with the key size, the tool, what to check before going on, and a picture from the model where a picture helps (make them with proto/cad/p1/review/r4_tools.picture into proto/guide/img/, look at each one, and link them). Heat-set inserts first (which insert into which hole, iron temperature for nylon about 220 to 250 C (est.), flush or 0.1 under, let it cool): one section with a picture of every insert position. The rim is closed with the lid upside down: say how. The boxed note for the four-pack motor (brief 10.25). First power-on. "Using it" at the end: fitting and removing the upper lid (the twist-lock), the button and the light exactly as the head's definition and brief 10.31 and 10.35 rule them (hold 0.6 s to start, press to change speed, hold for off, 45-minute auto-off, white light patterns only), how the head's cap is opened (the pinhole of brief 10.38) and when, charging, what not to do (no high gas flame; food cooked under this prototype is not eaten).
2. FILTER_CARTRIDGE.md: what the cartridge is (picture: in place, lifted out, exploded), how to change it (bare hands, in which order, how you know it is seated), how to make one (materials with their purchase-list lines, cutting, pleating, potting, cure time, the oven check), how long it lasts and how the lid tells you, what the product's cartridge would be and cost (est.).
3. CLEANING.md: a table for every part that gets dirty: with what, how it comes off without tools, dishwasher or hand wash or wipe, what must stay dry, how often; then the routine after each cook and the deeper clean.
4. START_HERE.md: one page: what P1 r4 is, what changed since r3 in ten plain lines (each of the founder's notes and what was done about it), the order of work with links, the status (what is finished, what is not, what is unconfirmed).
5. proto/firmware/REQUIREMENTS_r4.md: the button's timing, the light patterns per segment (speed, battery, charging, change filter, fault), the filter-hours counter and its reset, the battery and motor protections that stay from brief 10.12; one table, each rule with its source.
Aim for about 45 minutes.`

const FINAL = `YOUR JOB (name: V-final final check): the final independent check of release r4, as the founder will receive it. You took no part in the design, the model or the documents. The founder's notes (HANDOFF.md section 1) are the yardstick: go through them sentence by sentence.

Yours: proto/docs/r4/FINAL_CHECK.md and your scripts and pictures under proto/docs/r4/check/final/. You may NOT edit anything else: you report, another engineer corrects.

Do
1. The STEP the founder opens: unzip proto/cad/p1/out/P1_assembly_r4_step.zip into a scratch folder, read it with the XCAF reader (proto/cad/p1/step_readback.py shows how): every solid valid, every part named, colours sensible (boards: the head board white, the fan board green, gold pads, real part colours; only the glass see-through), the height from the seat plane (z -73.0) to the highest point of the model (127.6 mm or less nominal). Count the fasteners by name against proto/cad/p1/out/fasteners_r4.csv and the purchase list.
2. Look, as the founder will: render the assembly from the read-back shapes (not from the model's own code if you can avoid it; proto/cad/p1/review/r4_tools.picture takes any shapes with colours) from above, the cook's side, the USB side, low angles all round, from below, and close-ups; open every picture. For every sentence of the founder's notes: what was done, where it shows, and your verdict (fixed / partly / not fixed), with the picture or number.
3. Hunt for what is still wrong: any screw head, nut, insert or pocket visible from outside (test by rays from outside directions onto fastener solids, or by pictures with the fasteners coloured red); anything that looks thin enough to break (measure it); the button's guide and recess; evenness of the lit ring's chamber (read the definition's estimate critically); the view into the USB port; the inlet's look; fibres or dust anywhere in the material list; parts that cannot be reached for cleaning; parts that are not needed.
4. The papers against the model: every made part of PART_LIST.md has its STEP, drawing and order sheet in proto/order/; every bought part has an exact link and a quantity; fastener counts agree between the model, the purchase list and the assembly guide; every assembly step can be done in its order (spot-check ten steps in the model, including the hardest ones); the guides do not mention parts that no longer exist (search for the deleted parts' names and for "nut", "slit", "aerogel", "glass-fibre", "kit").
5. Honesty of the claims: every "confirmed" in the purchase list and guides is backed by what the research files say; estimates are marked.

Write proto/docs/r4/FINAL_CHECK.md: (1) the table of the founder's notes with verdicts; (2) findings numbered with class BLOCKER / MAJOR / MINOR, evidence, and the correction you propose; (3) what you verified as correct; (4) what remains unverified by anybody (built or measured by nobody). Keep it under 400 lines. Aim for about 40 minutes.`

const FIXFINAL = `YOUR JOB (name: F-final corrections): correct release r4 for the findings of the final check proto/docs/r4/FINAL_CHECK.md: every BLOCKER and MAJOR, and the MINOR ones that take minutes. You may edit any file of proto/cad/p1, proto/order, proto/guide, proto/START_HERE.md, proto/VERIFICATION.md that a finding names (no other engineer is working now); keep each correction small and verified. After model corrections: the package's r4_checks module, "python3 checks.py --quick", the STEP round trip of the changed parts, then "python3 export.py" again with the read-back, the zip, the affected pictures (look at them) and the order tree's copies of changed files. After document corrections: re-read the corrected passage against the model. Write proto/docs/r4/FINAL_CORRECTIONS.md: a table "finding -> what was done -> evidence", and the list of findings NOT corrected with the reason. Where you think a finding is wrong, show the measurement. Aim for about 45 minutes; blockers first.`

const flow = (args && args.flow) || 'none'
const LEAD = args && args.notes ? '\n\nTHE LEAD ENGINEER\'S NOTES FOR THIS RUN (they win over the text above)\n' + args.notes : ''
const OPX = { model: 'opus', effort: 'xhigh' }
const OPH = { model: 'opus', effort: 'high' }

if (flow === 'integrate') return { integrate: await agent(PRE + INTEGRATE + LEAD, { label: 'I-model integration', phase: 'Integrate', ...OPX }) }
if (flow === 'documents') {
  const [order, guides] = await parallel([
    () => agent(PRE + ORDER + LEAD, { label: 'I-order order package', phase: 'Documents', ...OPH }),
    () => agent(PRE + GUIDES + LEAD, { label: 'I-guides founder guides', phase: 'Documents', ...OPH }),
  ])
  return { order, guides }
}
if (flow === 'guides') return { guides: await agent(PRE + GUIDES + LEAD, { label: 'I-guides founder guides', phase: 'Documents', ...OPH }) }
if (flow === 'order') return { order: await agent(PRE + ORDER + LEAD, { label: 'I-order order package', phase: 'Documents', ...OPH }) }
if (flow === 'fixfinal') return { fix: await agent(PRE + FIXFINAL + LEAD, { label: 'F-final corrections', phase: 'Correct', ...OPX }) }
if (flow === 'final') {
  const check = await agent(PRE + FINAL + LEAD, { label: 'V-final final check', phase: 'Final check', ...OPX })
  const fix = await agent(PRE + FIXFINAL + LEAD, { label: 'F-final corrections', phase: 'Correct', ...OPX })
  return { check, fix }
}
throw new Error('pass args.flow = integrate | documents | guides | order | final | fixfinal')
