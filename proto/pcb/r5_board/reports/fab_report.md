# Fabrication report: P1_R5_board20

Made by tools/jlc/jlc_fab.py on 2027-01-02T05:08:22+00:00 with KiCad 9.0.8.

**Verdict: PASS with items for a person to check.** 44 passed, 3 for a person to check, 0 failed, 2 for information.

| Group | Check | Result | Detail |
|---|---|---|---|
| rules | rules file parses | PASS | 12 rules |
| rules | rules file matches tools/jlc/jlcpcb_4layer.kicad_dru | PASS | missing: none; changed: none; project-only rules: ["USB socket lands to the routed notch: 0.2 (JLC's limit), these 16 lands only"] |
| rules | board-setup minimums not looser than jlc_rules.json | PASS | all at or above |
| schematic | ERC (errors and warnings) | PASS | 0 findings |
| board | DRC (errors and warnings) | PASS | 0 findings |
| board | DRC: every connection routed | PASS | 0 unconnected |
| board | DRC: board matches schematic | PASS | 0 differences |
| rules | rules canary: DRC applies the custom JLC rules | PASS | seeded fault (track on +3V3 narrowed to 0.25 mm) was caught |
| board | copper layers | PASS | 4 in the board, 4 expected |
| board | drill/place origin at the outline's bottom-left corner | PASS | origin (56.211, 143.789); outline left 56.211, bottom 143.789; board 87.578 x 87.335 mm |
| board | copper pours filled | PASS | 22 pours, 0 unfilled |
| gerbers | gerber files present | PASS | missing: none; unexpected: none |
| gerbers | outline size and origin | PASS | Gerber outline 87.578 x 87.335 mm from (0.000, 0.000); board file 87.578 x 87.335 mm from (0, 0) |
| gerbers | top copper: copper to board edge | PASS | closest copper 0.403 mm from the edge (rule 0.3 mm; note: a box test, exact for rectangular boards) |
| gerbers | top copper: thinnest drawn line | PASS | line widths used: [0.2, 0.25, 0.3, 0.4, 0.5, 0.6, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3, 1.5] mm (rule min 0.127 mm) |
| gerbers | bottom copper: copper to board edge | PASS | closest copper 0.403 mm from the edge (rule 0.3 mm; note: a box test, exact for rectangular boards) |
| gerbers | bottom copper: thinnest drawn line | PASS | line widths used: [0.2, 0.25, 0.3] mm (rule min 0.127 mm) |
| gerbers | inner copper 1 (In1.Cu): copper to board edge | PASS | closest copper 0.403 mm from the edge (rule 0.3 mm; note: a box test, exact for rectangular boards) |
| gerbers | inner copper 1 (In1.Cu): thinnest drawn line | PASS | line widths used: [] mm (rule min 0.127 mm) |
| gerbers | inner copper 2 (In2.Cu): copper to board edge | PASS | closest copper 0.403 mm from the edge (rule 0.3 mm; note: a box test, exact for rectangular boards) |
| gerbers | inner copper 2 (In2.Cu): thinnest drawn line | PASS | line widths used: [] mm (rule min 0.127 mm) |
| gerbers | top paste layer matches SMD parts | PASS | 482 paste openings; 156 SMD parts on top |
| gerbers | drill files present | PASS | P1_R5_board20-NPTH.drl, P1_R5_board20-PTH.drl |
| gerbers | hole count equals the board's | PASS | 548 holes in the drill files, 548 in the board file (548 plated, 0 plain) |
| gerbers | every board hole is in the drill files at the same place, size and plating | PASS | unmatched: none |
| gerbers | drill sizes within the rules | PASS | sizes [0.3, 0.6, 1.7] mm; smallest plated 0.3, smallest plain None; rules: plated >= 0.3, plain >= 0.5, all <= 6.3 |
| gerbers | every hole inside the outline | PASS | 0 outside |
| gerbers | slot width | PASS | 2 slots, narrowest 0.6 mm (JLC plated slot minimum 0.5 mm, recalled) |
| gerbers | zip for upload | PASS | P1_R5_board20_gerbers.zip: P1_R5_board20-B_Cu.gbl, P1_R5_board20-B_Mask.gbs, P1_R5_board20-B_Paste.gbp, P1_R5_board20-B_Silkscreen.gbo, P1_R5_board20-Edge_Cuts.gm1, P1_R5_board20-F_Cu.gtl, P1_R5_board20-F_Mask.gts, P1_R5_board20-F_Paste.gtp, P1_R5_board20-F_Silkscreen.gto, P1_R5_board20-In1_Cu.g1, P1_R5_board20-In2_Cu.g2, P1_R5_board20-NPTH.drl, P1_R5_board20-PTH.drl |
| bom | every assembled part has an LCSC number | PASS | 152 parts in 35 lines; missing or malformed: none |
| bom | LCSC numbers checked against jlcpcb.com/parts | WARN | 152 not marked verified: C1, C10, C11, C12, C13, C14, C15, C16, C17, C18, C19, C2, C20, C21, C22, C23, C24, C25, C26, C3, C4, C5, C6, C7, C8, C9, D1, D11, D12, D13, D14, D15, D16, D17, D18, D19, D2, D20, D21, D22, D23, D24, D25, D26, D27, D28, D29, D30, D31, D32, D33, D34, D35, D36, D37, D38, D39, D40, D41, D42, D43, D44, D45, D46, F1, J1, L1, L2, L3, Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8, R1, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R2, R20, R21, R22, R23, R24, R25, R26, R27, R28, R29, R3, R30, R31, R32, R33, R34, R35, R36, R37, R38, R39, R4, R40, R41, R42, R43, R44, R45, R46, R47, R48, R49, R5, R50, R51, R52, R53, R54, R55, R56, R57, R58, R59, R6, R60, R61, R62, R63, R64, R65, R66, R7, R8, R9, RT1, RT2, SW1, U1, U2, U3, U4, U5, U6 (stock, price and the part behind each number must be confirmed on the website) |
| bom | basic vs extended parts | INFO | 18 basic lines, 17 extended or unmarked (JLC charges a set-up fee per extended part type; recalled, about USD 3 each) |
| bom | BOM and board hold the same parts | PASS | only in BOM: none; only on board: none |
| bom | LCSC numbers the same in schematic and board | PASS | all equal (update the board from the schematic if not) |
| cpl | placement file and JLC BOM hold the same parts | PASS | 152 placed; only in BOM: none; only placed: none |
| cpl | every placement inside the board outline | PASS | outside: none (origin at the bottom-left corner, mm, Y up) |
| cpl | all parts on one side | PASS | bottom-side parts: none (JLC's economic assembly places one side; recalled) |
| cpl | through-hole parts in the JLC order | PASS | none: JLC fits these only on its standard assembly service, at extra cost per joint (recalled); otherwise mark JLC_Assemble = no and solder by hand |
| cpl | parts whose footprint origin is not the pad centre | WARN | J1: origin (43.79, 89.87), pad centre (43.79, 83.39), used origin + JLC_Offset (0, -4.71); U5: origin (14.49, 43.79), pad centre (17.19, 43.79), used origin + JLC_Offset (0, 2.7). Check each in JLC's placement preview; correct with JLC_Offset |
| cpl | orientation to confirm in JLC's placement preview | WARN | 57 parts with a polarity or pin 1: D1 0, D2 0, D11 348.4, D12 343, D13 335, D14 325, D15 315, D16 305, D17 295, D18 285, D19 275, D20 265, D21 255, D22 245, D23 235, D24 225, D25 215, D26 205, D27 195, D28 185, D29 175, D30 165, D31 155, D32 145, D33 135, D34 125, D35 115, D36 105, D37 95, D38 85, D39 75, D40 65, D41 55, D42 45, D43 35, D44 28.2, D45 15.8, D46 11.4, F1 270, J1 180, Q1 270, Q2 90, Q3 270, Q4 0, Q5 0, Q6 0, Q7 0, Q8 180, RT1 270, RT2 270, SW1 0, U1 180, U2 180, U3 270, U4 180, U5 90, U6 90. JLC's own footprints often differ from KiCad's by 90 or 180 degrees; fix with the JLC_Rotation field, never by hand in the CSV |
| step | every assembled part has a 3D model file | PASS | missing: none |
| step | STEP export without missing-model messages | PASS | 6.63 MB |
| step | STEP imports into CadQuery | PASS | 504 solids, CadQuery 2.8.0 |
| step | one solid or more per part model, plus the board | PASS | 504 solids for 152 part models + 1 board |
| step | box covers the board outline | PASS | STEP box 87.58 x 89.87 x 3.40 mm (x 0.00..87.58, y -0.00..89.87, z -0.01..3.39); board 87.58 x 87.33 mm |
| step | board body size and thickness | PASS | largest solid 87.58 x 87.34 x 0.910 mm, z 0.000..0.910; expected the dielectric, 0.910 mm (KiCad default (no stack-up in the board file)). KiCad's STEP body leaves out copper and mask: the real board is 1.0 mm nominal, so CAD fits must use the full thickness and its tolerance |
| step | board corner at the origin (same frame as the placement file) | PASS | board body from (0.00, -0.00); expected (0, 0): exported with --drill-origin |
| step | every part's model sits at its placement position | PASS | parts with no model solid over their position: none |
| step | tallest part above the board top | INFO | 2.48 mm above the top face; 0.01 mm below the bottom face (leads, pegs) |

## Files

| File | Bytes | SHA-256 (first 16) |
|---|---|---|
| fab/P1_R5_board20.step | 6632802 | 0418c73dafba2525 |
| fab/P1_R5_board20_bom_full.csv | 8077 | 03b979b4774e65d6 |
| fab/P1_R5_board20_bom_jlc.csv | 1827 | e2bde7dd2f545c04 |
| fab/P1_R5_board20_cpl_jlc.csv | 4418 | 05e1b66e58d065ad |
| fab/P1_R5_board20_gerbers.zip | 383997 | 3ea857b508aec6c6 |
| fab/plots/P1_R5_board20_board_fab.pdf | 229836 | 5aabbc158157d817 |
| fab/plots/P1_R5_board20_bottom.svg | 287660 | 58718c27ad472a12 |
| fab/plots/P1_R5_board20_gerber_bottom_seen_from_top.png | 46359 | 3a8af39fccf4268c |
| fab/plots/P1_R5_board20_gerber_top.png | 95405 | 3f516fcccefcba58 |
| fab/plots/P1_R5_board20_schematic.pdf | 854915 | 93462a31394ab355 |
| fab/plots/P1_R5_board20_top.svg | 1084724 | 31f8d68224a91dc2 |
| fab/gerbers/P1_R5_board20-B_Cu.gbl | 174962 | 84b0e0ccd4736bbc |
| fab/gerbers/P1_R5_board20-B_Mask.gbs | 680 | 45674b80ac0129fa |
| fab/gerbers/P1_R5_board20-B_Paste.gbp | 503 | e374bdd7531ca63b |
| fab/gerbers/P1_R5_board20-B_Silkscreen.gbo | 36572 | a448032649aa69ff |
| fab/gerbers/P1_R5_board20-Edge_Cuts.gm1 | 10246 | 299def47738ff004 |
| fab/gerbers/P1_R5_board20-F_Cu.gtl | 463300 | 6571254d42ea1935 |
| fab/gerbers/P1_R5_board20-F_Mask.gts | 24721 | 3cbcfea6fc50078e |
| fab/gerbers/P1_R5_board20-F_Paste.gtp | 24323 | 06bce6d31ce6c606 |
| fab/gerbers/P1_R5_board20-F_Silkscreen.gto | 116699 | bbd7f0740f4fb02b |
| fab/gerbers/P1_R5_board20-In1_Cu.g1 | 180122 | e6777277d352d1ea |
| fab/gerbers/P1_R5_board20-In2_Cu.g2 | 511530 | 085cd27ab967f7f8 |
| fab/gerbers/P1_R5_board20-NPTH-drl_map.gbr | 12199 | a8ba3e71ba857915 |
| fab/gerbers/P1_R5_board20-NPTH.drl | 283 | 54111f80f1f0c8e3 |
| fab/gerbers/P1_R5_board20-PTH-drl_map.gbr | 112241 | 079b88cbbe8fa4dc |
| fab/gerbers/P1_R5_board20-PTH.drl | 8707 | 03a066b78aa86bb7 |
| fab/gerbers/P1_R5_board20-job.gbrjob | 3718 | e1ad231a6026e90d |
| fab/gerbers/P1_R5_board20_pos_kicad.csv | 10541 | 1fe39f44c83874ac |

## Commands run

    kicad-cli sch erc --format json --severity-all --exit-code-violations -o reports/erc.json P1_R5_board20.kicad_sch
    kicad-cli pcb drc --format json --severity-all --schematic-parity --exit-code-violations -o reports/drc.json P1_R5_board20.kicad_pcb
    kpython /home/user/panhalo/proto/pcb/tools/jlc/seed_fault.py /home/user/panhalo/proto/pcb/_canary_P1_R5_board20/P1_R5_board20.kicad_pcb power_track_0p25
    kicad-cli pcb drc --format json --severity-error -o /home/user/panhalo/proto/pcb/r5_board/reports/rules_canary_drc.json /home/user/panhalo/proto/pcb/_canary_P1_R5_board20/P1_R5_board20.kicad_pcb
    kpython /home/user/panhalo/proto/pcb/tools/jlc/board_info.py P1_R5_board20.kicad_pcb /home/user/panhalo/proto/pcb/r5_board/reports/board_info.json
    kicad-cli pcb export gerbers -o fab/gerbers/ --layers F.Cu,B.Cu,In1.Cu,In2.Cu,F.Paste,B.Paste,F.Silkscreen,B.Silkscreen,F.Mask,B.Mask,Edge.Cuts --subtract-soldermask --no-x2 --no-netlist --use-drill-file-origin --precision 6 P1_R5_board20.kicad_pcb
    kicad-cli pcb export drill -o fab/gerbers/ --format excellon --drill-origin plot --excellon-units mm --excellon-zeros-format decimal --excellon-oval-format alternate --excellon-separate-th --generate-map --map-format gerberx2 P1_R5_board20.kicad_pcb
    kpython -I -W ignore /home/user/panhalo/proto/pcb/tools/jlc/check_gerbers.py fab/gerbers reports/board_info.json /home/user/panhalo/proto/pcb/tools/jlc/jlc_rules.json 4 reports/gerber_check.json
    kicad-cli sch export bom -o fab/P1_R5_board20_bom_full.csv --fields Value,Reference,Footprint,LCSC,${QUANTITY},MPN,Manufacturer,JLC_Tier,LCSC_Status,JLC_Assemble,JLC_Rotation --labels Value,Reference,Footprint,LCSC,Qty,MPN,Manufacturer,JLC_Tier,LCSC_Status,JLC_Assemble,JLC_Rotation --group-by Value,Footprint,LCSC,JLC_Assemble --ref-range-delimiter  --exclude-dnp P1_R5_board20.kicad_sch
    kicad-cli pcb export pos -o fab/gerbers/P1_R5_board20_pos_kicad.csv --format csv --units mm --side both --use-drill-file-origin --exclude-dnp P1_R5_board20.kicad_pcb
    kicad-cli pcb export step --force --subst-models --no-dnp --drill-origin -o /home/user/panhalo/proto/pcb/r5_board/fab/P1_R5_board20.step P1_R5_board20.kicad_pcb
    python3 /home/user/panhalo/proto/pcb/tools/jlc/check_step.py /home/user/panhalo/proto/pcb/r5_board/fab/P1_R5_board20.step reports/board_info.json reports/step_check.json
    kicad-cli pcb export svg -o fab/plots/P1_R5_board20_top.svg --layers F.Cu,F.Paste,F.Silkscreen,F.Mask,Edge.Cuts --mode-single --page-size-mode 2 --exclude-drawing-sheet P1_R5_board20.kicad_pcb
    kicad-cli pcb export svg -o fab/plots/P1_R5_board20_bottom.svg --layers B.Cu,B.Silkscreen,B.Mask,Edge.Cuts --mode-single --page-size-mode 2 --mirror --exclude-drawing-sheet P1_R5_board20.kicad_pcb
    kicad-cli pcb export pdf -o fab/plots/P1_R5_board20_board_fab.pdf --layers F.Fab,F.Silkscreen,Edge.Cuts P1_R5_board20.kicad_pcb
    kicad-cli sch export pdf -o fab/plots/P1_R5_board20_schematic.pdf P1_R5_board20.kicad_sch
    k9root gerbv --export=png --dpi=400 --border=2 --background=#202020 --output=fab/plots/P1_R5_board20_gerber_top.png --foreground=#c0c0c0 fab/gerbers/P1_R5_board20-Edge_Cuts.gm1 --foreground=#ffffff fab/gerbers/P1_R5_board20-F_Silkscreen.gto --foreground=#d4a017 fab/gerbers/P1_R5_board20-F_Cu.gtl --foreground=#000000 fab/gerbers/P1_R5_board20-PTH.drl fab/gerbers/P1_R5_board20-NPTH.drl
    k9root gerbv --export=png --dpi=400 --border=2 --background=#202020 --output=fab/plots/P1_R5_board20_gerber_bottom_seen_from_top.png --foreground=#c0c0c0 fab/gerbers/P1_R5_board20-Edge_Cuts.gm1 --foreground=#ffffff fab/gerbers/P1_R5_board20-B_Silkscreen.gbo --foreground=#d4a017 fab/gerbers/P1_R5_board20-B_Cu.gbl --foreground=#000000 fab/gerbers/P1_R5_board20-PTH.drl fab/gerbers/P1_R5_board20-NPTH.drl
