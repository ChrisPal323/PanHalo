export const meta = {
  name: 'r4-head-definition',
  description: 'P1 r4: the head definition from the lead\'s baseline, by two engineers at once (mechanics; light and USB port), then its reviews and closing revision',
  phases: [
    { title: 'Design', detail: 'mechanics of the head; light and USB port' },
    { title: 'Lens reviews', detail: 'three independent reviews', model: 'opus' },
    { title: 'Close', detail: 'closing revision' },
  ],
}

const PRE = `You are an engineer on a hardware project: prototype P1 of a glass pan lid with a battery fume extractor on top (redesign round r4). The repository is /home/user/PanHalo (git, branch main). Other engineers work in the same working tree at the same time.

READ FIRST, in this order and no more than this: HANDOFF.md (section 1 is the founder's notes word for word: they are the job; section 4 is how to work); proto/PROTO_BRIEF.md sections 10.15, 10.18, 10.19, 10.23 and 10.26 (the lead engineer's rulings for this round; they are binding); proto/docs/r4/R4_head_baseline.md (the lead's baseline design for the head: your starting point); proto/docs/r4/LEAD_NOTES.md section B; then the files your task names. Do not read whole large files: open the sections named, and use grep for the rest.

HOW TO WORK ON THIS JOB (important: an earlier engineer on it spent an hour thinking without writing a line)
- Work in small written steps. Within ten minutes of starting, write your file's skeleton with the baseline's numbers in it and commit it. Then take one sub-system at a time: think briefly, write the decision with its numbers into the file, test it with a short script on the model, correct, commit; then the next. Do not try to settle the whole design in your head before you write. If a question is hard, write the two options down with numbers and let a script or a calculation decide.
- Start from the baseline. Change one of its numbers only where a calculation or a measurement shows that it must change, and say why in one line.

RULES
- Write for the founder (a mechanical-engineering student): plain words, short sentences, numbers with units (SI). Mark estimates "(est.)" and anything nobody has confirmed "UNCONFIRMED". Say what you checked and how.
- Never write AI model names or AI tool names into project files. No web searches (the project's search allowance is used up): work from the repository's research files and from calculation.
- Verify, do not assume: measure on the model (python3 with CadQuery 2.8; "cd proto/cad/p1 && python3 -c 'import assembly; parts, D, _ = assembly.build(verbose=False, only=[\\"puck_top\\", \\"puck_head\\", \\"harness\\", \\"boards\\"])'" builds the head, the drum top and the coloured boards in about 30 s; each part is a lib.Part with .pn, .name, .shape; the head board's Part has .subs = named, coloured sub-shapes of every component; proto/cad/p1/review/r4_tools.py has picture helpers).
- Do NOT edit the model modules (proto/cad/p1/*.py), the guides or the order files: a model engineer follows your definition next, after three reviewers and a closing revision.
- Commit after every finished section and at least every 15 minutes: "git add <your files>" (never "git add -A" or "git add ."), "git commit -m '<what; say unfinished if it is>'", then "git push origin main". If git says index.lock exists, wait a few seconds and retry. Never rebase, reset, stash, amend, switch branch or touch other people's uncommitted files. If the push is refused, leave it: the lead pushes.
- Append one line to proto/docs/r4/AGENT_LOG.md when you start, at each commit and when you finish:  echo "- $(date -u +%H:%M) <your job name>: <what is done, what is next>" >> proto/docs/r4/AGENT_LOG.md   and include that file in your commits.
- Your final message is read by the lead engineer: 150 to 300 words, facts only: what you delivered (file paths), the decisions with their key numbers, where you changed the baseline and why, what is unconfirmed, and what the lead must rule on.

`

const MECH = `YOUR JOB (name: D-head mechanics): write the design definition of the head's mechanics in round r4: proto/docs/r4/R4_head.md. Your scripts and sketches go under proto/docs/r4/head/ with names beginning "mech_". Another engineer writes the light and the USB port at the same time (proto/docs/r4/R4_head_light_port.md, scripts "light_" and "port_"): the baseline's last section says which zone is whose.

Read as needed: proto/cad/p1/PARTS_PUCK.md (the r3 head part by part: sections M-G01, M-G02, M-G03, M-G05, M-T01 collar, M-S02, the height table); proto/cad/p1/puck_head.py and puck_top.py (only the functions you need: the base's posts and pocket, the collar and lobes); the "up14" block of proto/cad/p1/params.py; proto/docs/P1_architecture_r2.md sections 3.1 (height, worst-case method), 3.6 (head), 5.9 (battery pocket heat balance), 6.4 (assembly), by grep for their headings; proto/research/R1_jlc_processes.md section 6.1 (MJF rules).

Sections to write, in this order, each with its numbers and its check:
1. In plain words (write it last, but leave the heading first).
2. The stack and the height: every layer from the collar's top (z 37.0) to the head's top, nominal and worst case by the method of architecture 3.1 (printed parts +-0.3); the head top stays z 54.6; state the worst case with the design glass and with the most unfavourable glass (brief 10.15).
3. The closure: the cap's four lugs and the base's notches (sizes, angles, clearances for MJF), the turn (angle, direction compared with the drum's clockwise lock, and why), the hard stop, the printed latch (shape, where, how a fingernail releases it from below, its shear area), what stops rattle. Strength by calculation: 5 N m either way on stop and latch, 45 N lift with shock through the lugs, a 30 N pinch on the cup (how far the 1.5 mm wall goes oval and whether the lugs stay engaged), nylon at 60 to 70 C. A sweep script: the cap moved down and then turned in 1 degree steps against the board (with every component), the tray's envelope and the base: 0 overlap, smallest clearance stated.
4. The top plate: its support (pads on the tray or other), deflection under a 30 N press at the worst place, clearance to the tallest part under it (0.3 mm or more also when pressed).
5. The button: the dished diaphragm of the baseline against a separate button on a printed flexure under a hole in the cap. For each: the stack over the switch with tolerances (pre-travel 0.05 to 0.3 mm; never held down; always clicks), force at the finger (2 to 6 N in all, with the spread from the print's thickness tolerance), stress and fatigue, a 30 N poke, the drawer test (a flat plate, a 10 mm ball, a 3 mm rod pressed on the top with 20 N), water and grease, part count. Choose one and give its exact section (r, z points).
6. Board and tray fixing: the posts with M2 inserts (boss, hole, how the insert is set), the tray's four countersunk lugs (your side of the interface: position, thickness, the screw 92125A052 and its engagement), board support under a 10 N button press (deflection onto the pack: architecture 3.6 has the earlier figure).
7. Head to collar: M3 inserts 94459A130 in the collar's lobes (positions as the r3 collar nuts unless they must move; hole and boss; how they are set), the screw (exact part), the spacers M-S02 kept or deleted with the reason, the load path when the lid is lifted by the head.
8. Insulation: silicone sponge 0.8 mm in place of the aerogel disc; the pack's temperature re-stated with the heat balance of architecture 5.9 (what changes and by how many kelvin, est.).
9. Assembly order of the whole head with wire lengths and where the slack lies (r3 steps in architecture 6.4 and PARTS_PUCK "Wiring"), and the service steps (opening the head, changing the pack, closing it).
10. Closing sections: (1) parts new / changed / deleted with part numbers; (2) the parameter block for proto/cad/p1/params_r4_head.py (a python dict literal, every value with a comment); (3) the checks the model must pass (rows: what is measured, limit); (4) changed assembly and service steps; (5) firmware rules that follow (button timing of brief 10.19 item 2); (6) risks and UNCONFIRMED; (7) requests to the other definition (light and port); (8) questions for the lead, each with your recommendation.
Aim to finish in about 45 minutes.`

const LIGHT = `YOUR JOB (name: D-head light and port): write the design definition of the head's light and of its USB-C port in round r4: proto/docs/r4/R4_head_light_port.md. Your scripts and sketches go under proto/docs/r4/head/ with names beginning "light_" or "port_". Another engineer writes the head's mechanics at the same time (proto/docs/r4/R4_head.md, scripts "mech_"): the baseline's last section says which zone is whose.

Read as needed: proto/cad/p1/PARTS_PUCK.md (sections M-G02, M-G06 light arcs, M-G07 USB cover, M-G01's USB surround, the slits table); proto/cad/p1/puck_head.py (only the functions for the USB port, the cover and the light arcs); proto/pcb/head_board/reports/led_table.csv and the lines of proto/pcb/head_board/DESIGN.md on the LEDs (part numbers, currents: grep "LED"); proto/pcb/for_cad/P1_M-E01_head-board_outline.txt; the V2 look: page/assets/hero.webp (convert to PNG with PIL and look at it) and cad/PARAMS_v4.md (grep halo); proto/research/R1_jlc_processes.md section 6 (materials and rules for MJF, SLS and SLA at JLC3DP: grep the headings); proto/research/R8_low_profile_board_parts.md section 3.6 (LED heights).

Part A, the light. Sections, in this order, each with its numbers and its check:
A1. In plain words (write it last, but leave the heading first).
A2. The section of the light chamber, the tray M-G06 and the window ring M-G08 in the light zone (r, z points), with every clearance to the LEDs, the resistors and the cap, also while the cap with the window ring turns over the stationary tray.
A3. Materials and processes: the tray (white) and the window ring (translucent): compare JLC3DP white nylon, JLC3DP translucent resin and home-printed PETG (white, natural) for reflectance or transmission at your wall thicknesses (est., with the source of each figure), softening temperature against the head's 60 to 70 C, smallest wall, price for one lid; choose, and give the home-print alternative with the filament to buy.
A4. The optics, by a small Monte Carlo script (rays from each lit LED as a Lambertian emitter; diffuse reflection at white walls with your reflectance; the black board where the floor is open; the foil roof; the window as a diffuser with transmission by thickness): the brightness along a lit white segment, the darkest and brightest places (they will be at the amber and red LEDs and at the white LEDs), and how the window's graded thickness or a baffle evens it. Target: brightest to darkest about 2 to 1 or better and no visible point of light. State the result honestly, with its sensitivity to the reflectance and to the chamber height; state the share of the LED's light that leaves the chamfer and the brightness in daylight at 2.5 mA per white LED (the driver can give more: say what current you recommend).
A5. Amber and red through the same window (what the cook sees for "charging", "low battery", "change filter", "fault"); the look unlit; light leaks into the head, through the cap, at the bridges and at the port.
A6. How the tray is located and held (its four countersunk lugs for the M2 flat-head screws 92125A052 are shared with the mechanics engineer: you give the tray's whole shape), how the window ring is keyed and held in the cap, how both are printed (orientation, supports), and the bench test the founder can do with a phone torch before the boards arrive.

Part B, the USB-C port:
B1. The opening in the cap's wall for a plug body of 12.35 x 6.5 mm, how it meets the chamfer above it, and the cover M-G07 with its tether on a cap that turns to close (the cover must be out while the cap turns? say so and make it obvious).
B2. The shroud round the socket's shell (8.94 x 3.26 mm, z 47.6 to 50.9, mouth at y 38.0): closed black plastic with 0.2 mm or less to the shell, although the board with its socket is lowered into the base from above: show the parts' shapes and the order.
B3. A ray-cast script: from eye points all round the open port (straight on, 30 and 60 degrees to each side, above and below, and with a torch), which solids can be seen through the opening: only the cap, the shroud and the socket's mouth may be hit. Use the r3 solids for everything you do not change and mock-up solids for your new shapes.

Closing sections: (1) parts new / changed / deleted with part numbers; (2) the parameter block for proto/cad/p1/params_r4_head.py (a python dict literal under the key "light_port", every value with a comment); (3) the checks the model must pass (rows: what is measured, limit); (4) changed assembly steps; (5) firmware rules that follow (which LEDs, which current, the patterns per state); (6) risks and UNCONFIRMED; (7) requests to the other definition (mechanics); (8) questions for the lead, each with your recommendation.
Aim to finish in about 45 minutes.`

phase('Design')
const [mech, light] = await parallel([
  () => agent(PRE + MECH, { label: 'D-head mechanics', phase: 'Design', effort: 'xhigh' }),
  () => agent(PRE + LIGHT, { label: 'D-head light and port', phase: 'Design', effort: 'xhigh' }),
])
log('head definitions written; reviews and closing revision next')
const closed = await workflow({ scriptPath: '/home/user/PanHalo/proto/docs/r4/workflows/r4_close.js' }, { flow: 'head' })
return { mech, light, closed }
