# Fabrication report: P1_M-E01_head-board

Made by tools/jlc/jlc_fab.py on 2026-11-28T01:19:35+00:00 with KiCad 9.0.8.

**Verdict: PASS with items for a person to check.** 43 passed, 4 for a person to check, 0 failed, 2 for information.

| Group | Check | Result | Detail |
|---|---|---|---|
| rules | rules file parses | PASS | 11 rules |
| rules | rules file matches tools/jlc/jlcpcb_4layer.kicad_dru | PASS | missing: none; changed: none; project-only rules: none |
| rules | board-setup minimums not looser than jlc_rules.json | PASS | all at or above |
| schematic | ERC (errors and warnings) | PASS | 0 findings |
| board | DRC (errors and warnings) | PASS | 0 findings |
| board | DRC: every connection routed | PASS | 0 unconnected |
| board | DRC: board matches schematic | PASS | 0 differences |
| rules | rules canary: DRC applies the custom JLC rules | PASS | seeded fault (track on VBUS narrowed to 0.25 mm) was caught |
| board | copper layers | PASS | 4 in the board, 4 expected |
| board | drill/place origin at the outline's bottom-left corner | PASS | origin (109.0, 191.0); outline left 109.0, bottom 191.0; board 82.0 x 81.6 mm |
| board | copper pours filled | PASS | 10 pours, 0 unfilled |
| gerbers | gerber files present | PASS | missing: none; unexpected: none |
| gerbers | outline size and origin | PASS | Gerber outline 82.000 x 81.600 mm from (0.000, 0.000); board file 82.000 x 81.600 mm from (0, 0) |
| gerbers | top copper: copper to board edge | PASS | closest copper 0.301 mm from the edge (rule 0.3 mm; note: a box test, exact for rectangular boards) |
| gerbers | top copper: thinnest drawn line | PASS | line widths used: [0.15, 0.2, 0.25, 0.3, 0.4, 0.6, 0.8] mm (rule min 0.127 mm) |
| gerbers | bottom copper: copper to board edge | PASS | closest copper 0.300 mm from the edge (rule 0.3 mm; note: a box test, exact for rectangular boards) |
| gerbers | bottom copper: thinnest drawn line | PASS | line widths used: [0.15, 0.2, 0.3, 0.4, 0.5, 0.6, 0.8] mm (rule min 0.127 mm) |
| gerbers | inner copper 1 (In1.Cu): copper to board edge | PASS | closest copper 0.300 mm from the edge (rule 0.3 mm; note: a box test, exact for rectangular boards) |
| gerbers | inner copper 1 (In1.Cu): thinnest drawn line | PASS | line widths used: [0.15, 0.2, 0.3] mm (rule min 0.127 mm) |
| gerbers | inner copper 2 (In2.Cu): copper to board edge | PASS | closest copper 0.300 mm from the edge (rule 0.3 mm; note: a box test, exact for rectangular boards) |
| gerbers | inner copper 2 (In2.Cu): thinnest drawn line | PASS | line widths used: [0.15, 0.2, 0.3] mm (rule min 0.127 mm) |
| gerbers | top paste layer matches SMD parts | PASS | 194 paste openings; 66 SMD parts on top |
| gerbers | drill files present | PASS | P1_M-E01_head-board-NPTH.drl, P1_M-E01_head-board-PTH.drl |
| gerbers | hole count equals the board's | PASS | 359 holes in the drill files, 359 in the board file (353 plated, 6 plain) |
| gerbers | every board hole is in the drill files at the same place, size and plating | PASS | unmatched: none |
| gerbers | drill sizes within the rules | PASS | sizes [0.3, 0.6, 0.65, 0.95, 1.0, 1.5, 3.2] mm; smallest plated 0.3, smallest plain 0.65; rules: plated >= 0.3, plain >= 0.5, all <= 6.3 |
| gerbers | every hole inside the outline | PASS | 0 outside |
| gerbers | slot width | PASS | 4 slots, narrowest 0.6 mm (JLC plated slot minimum 0.5 mm, recalled) |
| gerbers | zip for upload | PASS | P1_M-E01_head-board_gerbers.zip: P1_M-E01_head-board-B_Cu.gbl, P1_M-E01_head-board-B_Mask.gbs, P1_M-E01_head-board-B_Paste.gbp, P1_M-E01_head-board-B_Silkscreen.gbo, P1_M-E01_head-board-Edge_Cuts.gm1, P1_M-E01_head-board-F_Cu.gtl, P1_M-E01_head-board-F_Mask.gts, P1_M-E01_head-board-F_Paste.gtp, P1_M-E01_head-board-F_Silkscreen.gto, P1_M-E01_head-board-In1_Cu.g1, P1_M-E01_head-board-In2_Cu.g2, P1_M-E01_head-board-NPTH.drl, P1_M-E01_head-board-PTH.drl |
| bom | every assembled part has an LCSC number | PASS | 131 parts in 48 lines; missing or malformed: none |
| bom | LCSC numbers checked against jlcpcb.com/parts | WARN | 131 not marked verified: C1, C10, C11, C12, C13, C14, C15, C16, C17, C18, C19, C20, C21, C22, C23, C24, C3, C4, C5, C6, C7, C8, C9, D1, D10, D11, D12, D13, D14, D15, D16, D17, D18, D2, D20, D3, D4, D5, D6, D7, D8, D9, F1, J1, J2, J3, J4, JP1, L1, Q1, Q10, Q11, Q12, Q13, Q2, Q3, Q4, Q5, Q6, Q7, Q8, R1, R10, R101, R102, R103, R104, R105, R106, R107, R108, R109, R11, R110, R111, R112, R113, R114, R115, R116, R117, R118, R12, R15, R16, R17, R18, R19, R2, R20, R21, R22, R23, R25, R26, R27, R28, R29, R3, R30, R31, R32, R33, R34, R35, R36, R37, R38, R39, R4, R40, R41, R42, R43, R44, R45, R46, R5, R6, R7, R8, R9, SW1, SW2, SW3, TH1, U1, U2, U3, U4, U5 (stock, price and the part behind each number must be confirmed on the website) |
| bom | basic vs extended parts | INFO | 32 basic lines, 16 extended or unmarked (JLC charges a set-up fee per extended part type; recalled, about USD 3 each) |
| bom | BOM and board hold the same parts | PASS | only in BOM: none; only on board: none |
| bom | LCSC numbers the same in schematic and board | PASS | all equal (update the board from the schematic if not) |
| cpl | placement file and JLC BOM hold the same parts | PASS | 131 placed; only in BOM: none; only placed: none |
| cpl | every placement inside the board outline | PASS | outside: none (origin at the bottom-left corner, mm, Y up) |
| cpl | all parts on one side | PASS | bottom-side parts: ['C1', 'C3', 'C9', 'C10', 'C11', 'C12', 'C13', 'C14', 'C15', 'C16', 'C17', 'C18', 'C19', 'C20', 'C21', 'C22', 'D20', 'F1', 'J1', 'J2', 'J3', 'J4', 'JP1', 'L1', 'Q1', 'Q3', 'Q4', 'Q5', 'Q6', 'Q7', 'Q11', 'Q12', 'Q13', 'R4', 'R8', 'R9', 'R10', 'R11', 'R22', 'R23', 'R25', 'R26', 'R27', 'R28', 'R29', 'R30', 'R31', 'R32', 'R33', 'R34', 'R35', 'R36', 'R37', 'R38', 'R39', 'R40', 'R41', 'R42', 'R43', 'R44', 'R45', 'TH1', 'U1', 'U3', 'U5'] (JLC's economic assembly places one side; recalled) |
| cpl | through-hole parts in the JLC order | WARN | J1, J2, J3, JP1: JLC fits these only on its standard assembly service, at extra cost per joint (recalled); otherwise mark JLC_Assemble = no and solder by hand |
| cpl | parts whose footprint origin is not the pad centre | WARN | J1: origin (72.00, 55.30), pad centre (72.00, 57.20), used pad centre; J2: origin (54.75, 66.00), pad centre (41.00, 66.00), used pad centre; J3: origin (13.00, 24.00), pad centre (11.75, 24.00), used pad centre; J4: origin (41.00, 78.40), pad centre (41.00, 76.94), used origin; JP1: origin (20.40, 65.60), pad centre (20.40, 64.33), used pad centre. Check each in JLC's placement preview; correct with JLC_Offset |
| cpl | orientation to confirm in JLC's placement preview | WARN | 46 parts with a polarity or pin 1: D20 180, F1 180, J1 90, J2 180, J3 180, J4 0, JP1 180, Q1 180, Q3 180, Q4 180, Q5 180, Q6 180, Q7 180, Q11 180, Q12 180, Q13 180, TH1 180, U1 0, U3 180, U5 90, D1 71, D2 79, D3 103, D4 137, D5 161, D6 169, D7 191, D8 199, D9 223, D10 257, D11 281, D12 289, D13 311, D14 319, D15 343, D16 197, D17 41, D18 49, Q2 0, Q8 0, Q10 0, SW1 0, SW2 0, SW3 0, U2 270, U4 0. JLC's own footprints often differ from KiCad's by 90 or 180 degrees; fix with the JLC_Rotation field, never by hand in the CSV |
| step | every assembled part has a 3D model file | PASS | missing: none |
| step | STEP export without missing-model messages | PASS | 3.21 MB |
| step | STEP imports into CadQuery | PASS | 176 solids, CadQuery 2.8.0 |
| step | one solid or more per part model, plus the board | PASS | 176 solids for 131 part models + 1 board |
| step | box covers the board outline | PASS | STEP box 82.00 x 82.05 x 11.94 mm (x -0.00..82.00, y 0.00..82.05, z -8.63..3.32); board 82.00 x 81.60 mm |
| step | board body size and thickness | PASS | largest solid 82.00 x 81.60 x 1.510 mm, z 0.000..1.510; expected the dielectric, 1.510 mm (KiCad default (no stack-up in the board file)). KiCad's STEP body leaves out copper and mask: the real board is 1.6 mm nominal, so CAD fits must use the full thickness and its tolerance |
| step | board corner at the origin (same frame as the placement file) | PASS | board body from (-0.00, 0.00); expected (0, 0): exported with --drill-origin |
| step | every part's model sits at its placement position | PASS | parts with no model solid over their position: none |
| step | tallest part above the board top | INFO | 1.81 mm above the top face; 8.63 mm below the bottom face (leads, pegs) |

## Files

| File | Bytes | SHA-256 (first 16) |
|---|---|---|
| fab/P1_M-E01_head-board.step | 3205210 | 4bc1054ee546579d |
| fab/P1_M-E01_head-board_bom_full.csv | 10445 | 0f1e348d18275989 |
| fab/P1_M-E01_head-board_bom_jlc.csv | 2311 | 935d3c0ed0d44bc3 |
| fab/P1_M-E01_head-board_cpl_jlc.csv | 3987 | fc1da9ae4a2fa470 |
| fab/P1_M-E01_head-board_gerbers.zip | 397151 | 221169d9a2062e2b |
| fab/plots/P1_M-E01_head-board_board_fab.pdf | 168733 | 06db389372dd0199 |
| fab/plots/P1_M-E01_head-board_bottom.svg | 515902 | 12c2028948d00010 |
| fab/plots/P1_M-E01_head-board_gerber_bottom_seen_from_top.png | 66828 | 747b18d8a637319d |
| fab/plots/P1_M-E01_head-board_gerber_top.png | 81420 | 94cb692364a712cb |
| fab/plots/P1_M-E01_head-board_schematic.pdf | 768869 | 8c2357b8cbc3069b |
| fab/plots/P1_M-E01_head-board_top.svg | 651179 | 4ae47bff532a87fb |
| fab/gerbers/P1_M-E01_head-board-B_Cu.gbl | 309773 | cd8997fa4fbff375 |
| fab/gerbers/P1_M-E01_head-board-B_Mask.gbs | 9394 | 212a9a776b8f058f |
| fab/gerbers/P1_M-E01_head-board-B_Paste.gbp | 7759 | 521090128c093b5a |
| fab/gerbers/P1_M-E01_head-board-B_Silkscreen.gbo | 81174 | af920d3b20683fde |
| fab/gerbers/P1_M-E01_head-board-Edge_Cuts.gm1 | 671 | 924a9e745fba7994 |
| fab/gerbers/P1_M-E01_head-board-F_Cu.gtl | 353433 | 0cb2387067494345 |
| fab/gerbers/P1_M-E01_head-board-F_Mask.gts | 12882 | 0c246a826c951d01 |
| fab/gerbers/P1_M-E01_head-board-F_Paste.gtp | 11382 | 14648bdef7ff8426 |
| fab/gerbers/P1_M-E01_head-board-F_Silkscreen.gto | 109774 | b3b6c3a8443b75f2 |
| fab/gerbers/P1_M-E01_head-board-In1_Cu.g1 | 207507 | 977c6d9d7a0eec33 |
| fab/gerbers/P1_M-E01_head-board-In2_Cu.g2 | 353994 | 30e3d5c2d20a2a03 |
| fab/gerbers/P1_M-E01_head-board-NPTH-drl_map.gbr | 36103 | c9610696ec8ee71f |
| fab/gerbers/P1_M-E01_head-board-NPTH.drl | 485 | d81fcc8c0b690232 |
| fab/gerbers/P1_M-E01_head-board-PTH-drl_map.gbr | 110557 | c7a3454ae96a2f11 |
| fab/gerbers/P1_M-E01_head-board-PTH.drl | 5230 | af1d4bda3fbb72b1 |
| fab/gerbers/P1_M-E01_head-board-job.gbrjob | 3815 | f7a11c0af2d90d7e |
| fab/gerbers/P1_M-E01_head-board_pos_kicad.csv | 9207 | 3d9e9b63ff5c3fbc |

## Commands run

    kicad-cli sch erc --format json --severity-all --exit-code-violations -o reports/erc.json P1_M-E01_head-board.kicad_sch
    kicad-cli pcb drc --format json --severity-all --schematic-parity --exit-code-violations -o reports/drc.json P1_M-E01_head-board.kicad_pcb
    kpython /home/user/panhalo/proto/pcb/tools/jlc/seed_fault.py /home/user/panhalo/proto/pcb/_canary_P1_M-E01_head-board/P1_M-E01_head-board.kicad_pcb power_track_0p25
    kicad-cli pcb drc --format json --severity-error -o /home/user/panhalo/proto/pcb/head_board/reports/rules_canary_drc.json /home/user/panhalo/proto/pcb/_canary_P1_M-E01_head-board/P1_M-E01_head-board.kicad_pcb
    kpython /home/user/panhalo/proto/pcb/tools/jlc/board_info.py P1_M-E01_head-board.kicad_pcb /home/user/panhalo/proto/pcb/head_board/reports/board_info.json
    kicad-cli pcb export gerbers -o fab/gerbers/ --layers F.Cu,B.Cu,In1.Cu,In2.Cu,F.Paste,B.Paste,F.Silkscreen,B.Silkscreen,F.Mask,B.Mask,Edge.Cuts --subtract-soldermask --no-x2 --no-netlist --use-drill-file-origin --precision 6 P1_M-E01_head-board.kicad_pcb
    kicad-cli pcb export drill -o fab/gerbers/ --format excellon --drill-origin plot --excellon-units mm --excellon-zeros-format decimal --excellon-oval-format alternate --excellon-separate-th --generate-map --map-format gerberx2 P1_M-E01_head-board.kicad_pcb
    kpython -I -W ignore /home/user/panhalo/proto/pcb/tools/jlc/check_gerbers.py fab/gerbers reports/board_info.json /home/user/panhalo/proto/pcb/tools/jlc/jlc_rules.json 4 reports/gerber_check.json
    kicad-cli sch export bom -o fab/P1_M-E01_head-board_bom_full.csv --fields Value,Reference,Footprint,LCSC,${QUANTITY},MPN,Manufacturer,JLC_Tier,LCSC_Status,JLC_Assemble,JLC_Rotation --labels Value,Reference,Footprint,LCSC,Qty,MPN,Manufacturer,JLC_Tier,LCSC_Status,JLC_Assemble,JLC_Rotation --group-by Value,Footprint,LCSC,JLC_Assemble --ref-range-delimiter  --exclude-dnp P1_M-E01_head-board.kicad_sch
    kicad-cli pcb export pos -o fab/gerbers/P1_M-E01_head-board_pos_kicad.csv --format csv --units mm --side both --use-drill-file-origin --exclude-dnp P1_M-E01_head-board.kicad_pcb
    kicad-cli pcb export step --force --subst-models --no-dnp --drill-origin -o /home/user/panhalo/proto/pcb/head_board/fab/P1_M-E01_head-board.step P1_M-E01_head-board.kicad_pcb
    python3 /home/user/panhalo/proto/pcb/tools/jlc/check_step.py /home/user/panhalo/proto/pcb/head_board/fab/P1_M-E01_head-board.step reports/board_info.json reports/step_check.json
    kicad-cli pcb export svg -o fab/plots/P1_M-E01_head-board_top.svg --layers F.Cu,F.Paste,F.Silkscreen,F.Mask,Edge.Cuts --mode-single --page-size-mode 2 --exclude-drawing-sheet P1_M-E01_head-board.kicad_pcb
    kicad-cli pcb export svg -o fab/plots/P1_M-E01_head-board_bottom.svg --layers B.Cu,B.Silkscreen,B.Mask,Edge.Cuts --mode-single --page-size-mode 2 --mirror --exclude-drawing-sheet P1_M-E01_head-board.kicad_pcb
    kicad-cli pcb export pdf -o fab/plots/P1_M-E01_head-board_board_fab.pdf --layers F.Fab,F.Silkscreen,Edge.Cuts P1_M-E01_head-board.kicad_pcb
    kicad-cli sch export pdf -o fab/plots/P1_M-E01_head-board_schematic.pdf P1_M-E01_head-board.kicad_sch
    k9root gerbv --export=png --dpi=400 --border=2 --background=#202020 --output=fab/plots/P1_M-E01_head-board_gerber_top.png --foreground=#c0c0c0 fab/gerbers/P1_M-E01_head-board-Edge_Cuts.gm1 --foreground=#ffffff fab/gerbers/P1_M-E01_head-board-F_Silkscreen.gto --foreground=#d4a017 fab/gerbers/P1_M-E01_head-board-F_Cu.gtl --foreground=#000000 fab/gerbers/P1_M-E01_head-board-PTH.drl fab/gerbers/P1_M-E01_head-board-NPTH.drl
    k9root gerbv --export=png --dpi=400 --border=2 --background=#202020 --output=fab/plots/P1_M-E01_head-board_gerber_bottom_seen_from_top.png --foreground=#c0c0c0 fab/gerbers/P1_M-E01_head-board-Edge_Cuts.gm1 --foreground=#ffffff fab/gerbers/P1_M-E01_head-board-B_Silkscreen.gbo --foreground=#d4a017 fab/gerbers/P1_M-E01_head-board-B_Cu.gbl --foreground=#000000 fab/gerbers/P1_M-E01_head-board-PTH.drl fab/gerbers/P1_M-E01_head-board-NPTH.drl
