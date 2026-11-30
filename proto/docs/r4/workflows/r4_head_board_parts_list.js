export const meta = {
  name: 'r4-head-board-parts-list',
  description: 'P1 r4: the head board\'s r4 parts list (eighteen white LEDs, switch grade), white solder mask in the order sheets and in the board model, then an independent check',
  phases: [
    { title: 'Change', detail: 'new parts list beside the released one, order sheets, board model colours', model: 'opus' },
    { title: 'Check', detail: 'independent line-by-line check of the change', model: 'opus' },
  ],
}

const PRE = `You are an engineer on a hardware project: prototype P1 of a glass pan lid with a battery fume extractor on top (redesign round r4). The repository is /home/user/PanHalo (git, branch main). Other engineers work in the same working tree at the same time.

READ FIRST: HANDOFF.md (sections 1 and 4); proto/PROTO_BRIEF.md sections 10.12, 10.13, 10.20, 10.26, 10.27, 10.31 item 7 and 10.35 items 2 and 5 (the lead engineer's rulings; binding); then the files your task names.

RULES
- Write for the founder (a mechanical-engineering student): plain words, short sentences, numbers with units. Mark estimates "(est.)" and anything nobody has confirmed "UNCONFIRMED". Say what you checked and how. Never write AI model names or AI tool names into project files. No web searches (the project's allowance is used up): work from the repository.
- The released fabrication files of the boards (gerbers, placement files, the released parts lists, the KiCad files) are NOT edited or deleted. A wrong parts list means wrongly assembled boards and weeks lost: every changed line is checked against the board's own files.
- Commit after every finished piece: "git add <your files>" (never "git add -A" or "git add ."), "git commit -m '<what>'", then "git push origin main". If git says index.lock exists, wait a few seconds and retry. Never rebase, reset, stash, amend or switch branch. If the push is refused, leave it.
- Append one line to proto/docs/r4/AGENT_LOG.md when you start, at each commit and when you finish:  echo "- $(date -u +%H:%M) <your job name>: <what is done, what is next>" >> proto/docs/r4/AGENT_LOG.md   and include that file in your commits.
- Your final message is read by the lead engineer: 150 to 250 words, facts only: files, what changed line by line, what is unconfirmed, what the lead must rule on.

`

const CHANGE = `YOUR JOB (name: B-parts-list head board r4): carry out brief 10.31 item 7 and 10.35 items 2 and 5 for the head board M-E01.

Yours: proto/pcb/head_board/fab/P1_M-E01_head-board_bom_jlc_r4.csv (new, beside the released ..._bom_jlc.csv, which stays), proto/pcb/head_board/R4_PARTS_LIST_CHANGE.md (new: what changed and why, line by line), the lines on colour and parts list in proto/pcb/head_board/README.md, proto/pcb/SIMPLIFIED_BUILD.md and proto/order/JLCPCB/ (the order instructions and its copy of the parts list: add the r4 file there, name it in the instructions, keep the released one as "the alternative with amber and red"), proto/cad/p1/board_models.py and boards.py (colours only: white solder mask on the head board, black print is not drawn; the six changed LEDs drawn white), proto/docs/r4/R4_board_models.md (its rows for these parts), proto/cad/p1/r4_checks_boards.py (only if a row names the changed colours).

Do
1. Read the released parts list and placement file (proto/pcb/head_board/fab/*_bom_jlc.csv, *_cpl_jlc.csv, *_bom_full.csv), proto/pcb/head_board/reports/led_table.csv and the LED and switch lines of proto/pcb/head_board/DESIGN.md (grep "LED", "ballast", "SW1", "TS-1187"), proto/pcb/SIMPLIFIED_BUILD.md (which parts are not placed and how that file words a parts-list change), proto/research/R8_low_profile_board_parts.md (grep "TS-1187" for the switch grades and their part numbers).
2. The LEDs: the six amber and red positions (led_table.csv: colour A or R: D2, D5, D8, D11, D14, D17: check this against the table yourself) take the same part as the white positions; their six ballast resistors (the table's ballast column) take the white positions' resistor value. In the r4 parts list this means moving those six LED references and six resistor references onto the existing white-LED line and the existing white-ballast line (same footprint: check in the placement file and the full parts list that the footprints are identical), and deleting the amber and red LED lines and the old ballast line if nothing else uses them. No new part number may be introduced for this. State the forward voltage and current check in words: with the driver's port current per single LED set to the white LEDs' per-LED current, does the supply leave headroom with the white ballast value (use the figures in DESIGN.md)? If the design files do not let you confirm it, say UNCONFIRMED and put it on the founder's "check before you pay" list in your change note.
3. The switch SW1: if the board's files or R8 give a part number of the same switch in its 2.5 N (250 gf) grade with the same footprint, put it in the r4 parts list and say where the number comes from; if not, leave SW1 as released and write "2.5 N grade: part number UNCONFIRMED, not changed".
4. The colour: the head board is ordered with WHITE solder mask and BLACK print (brief 10.31 item 7). Change the order instructions (proto/order/JLCPCB/ and the board's README) and nothing in the fabrication files. Note for the founder: if the assembler's review reports solder-mask bridges it cannot hold in white, accept its default openings.
5. The firmware note: add to your change note the port map for a white segment after the change (which three ports now light one segment, at which current each), taken from DESIGN.md's port table, and the state patterns of brief 10.35 item 2 as first values.
6. The board model: head board body white (a warm paper white, not pure white), the six LEDs white like the other twelve; rebuild the boards (python3 -c "import assembly; assembly.build(only=['boards'])" in proto/cad/p1), write the coloured board STEP again with board_models.write_r4_steps() (or the function that the boards' hand-over note proto/docs/r4/HANDOVER_boards.md names), read it back (every solid valid), run r4_checks_boards.py --quick, and make one picture of the head board's top with review/boards_pictures.py or review/r4_tools.picture; look at it.
Aim for about 30 minutes.`

const CHECK = `YOUR JOB (name: V-parts-list check): independent check of the head board's r4 parts list, written by another engineer a moment ago (proto/pcb/head_board/R4_PARTS_LIST_CHANGE.md says what was meant). A wrong line means wrongly assembled boards, so check it as if you had to pay for them.

Yours: proto/pcb/head_board/R4_PARTS_LIST_CHECK.md (your report), and you may correct the r4 parts list, the change note and the order instructions directly where they are wrong (say exactly what you corrected). Do not touch the released files.

Do: (1) diff the r4 parts list against the released one with a script (keep it in proto/pcb/head_board/tools or beside your report): every reference of the released list appears exactly once in the r4 list or is listed in the change note as deliberately dropped; no reference appears twice; quantities equal the number of references on each line; only the six LED references, the six ballast references and (if changed) SW1 moved. (2) For each moved reference: the footprint in the placement file and in the full parts list equals the footprint of the line it moved to; the placement file itself is unchanged (git diff shows no change to any released file). (3) Recompute the LED current and headroom from proto/pcb/head_board/DESIGN.md's figures yourself and compare with the change note. (4) The six references are really the amber and red positions of proto/pcb/head_board/reports/led_table.csv. (5) The order instructions in proto/order/JLCPCB/ name the r4 parts list, the white solder mask and black print, and still tell the founder which parts are not placed (proto/pcb/SIMPLIFIED_BUILD.md). (6) The board model: the head board's body is white and all eighteen LEDs are white in proto/cad/p1 (build the boards and list the sub-shapes' colours), the coloured STEP reads back valid.
Write the report: a table of the checks with pass or fail and the evidence, what you corrected, and what the founder must check on the assembler's order page before paying. Aim for about 20 minutes.`

phase('Change')
const change = await agent(PRE + CHANGE, { label: 'B-parts-list head board r4', phase: 'Change', model: 'opus', effort: 'xhigh' })
phase('Check')
const check = await agent(PRE + CHECK, { label: 'V-parts-list check', phase: 'Check', model: 'opus', effort: 'xhigh' })
return { change, check }
