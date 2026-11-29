# Fabrication report: P1_M-E02_fan-board

Made by tools/jlc/jlc_fab.py on 2026-11-28T18:04:17+00:00 with KiCad 9.0.8.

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
| rules | rules canary: DRC applies the custom JLC rules | PASS | seeded fault (track on /VM narrowed to 0.25 mm) was caught |
| board | copper layers | PASS | 4 in the board, 4 expected |
| board | drill/place origin at the outline's bottom-left corner | PASS | origin (25.1573, 75.0); outline left 25.1573, bottom 75.0; board 49.8427 x 50.0 mm |
| board | copper pours filled | PASS | 6 pours, 0 unfilled |
| gerbers | gerber files present | PASS | missing: none; unexpected: none |
| gerbers | outline size and origin | PASS | Gerber outline 49.843 x 50.000 mm from (0.000, 0.000); board file 49.843 x 50.000 mm from (0, 0) |
| gerbers | top copper: copper to board edge | PASS | closest copper 0.301 mm from the edge (rule 0.3 mm; note: a box test, exact for rectangular boards) |
| gerbers | top copper: thinnest drawn line | PASS | line widths used: [0.127, 0.15, 0.2, 0.25, 0.3, 0.4, 0.5, 0.6, 0.8, 1.0, 1.6, 2.0] mm (rule min 0.127 mm) |
| gerbers | bottom copper: copper to board edge | PASS | closest copper 0.301 mm from the edge (rule 0.3 mm; note: a box test, exact for rectangular boards) |
| gerbers | bottom copper: thinnest drawn line | PASS | line widths used: [0.127, 0.15, 0.2, 0.3, 0.4, 0.6] mm (rule min 0.127 mm) |
| gerbers | inner copper 1 (In1.Cu): copper to board edge | PASS | closest copper 0.301 mm from the edge (rule 0.3 mm; note: a box test, exact for rectangular boards) |
| gerbers | inner copper 1 (In1.Cu): thinnest drawn line | PASS | line widths used: [0.15] mm (rule min 0.127 mm) |
| gerbers | inner copper 2 (In2.Cu): copper to board edge | PASS | closest copper 0.301 mm from the edge (rule 0.3 mm; note: a box test, exact for rectangular boards) |
| gerbers | inner copper 2 (In2.Cu): thinnest drawn line | PASS | line widths used: [0.127, 0.15, 0.25, 0.3, 0.8, 1.0] mm (rule min 0.127 mm) |
| gerbers | top paste layer matches SMD parts | PASS | 217 paste openings; 49 SMD parts on top |
| gerbers | drill files present | PASS | P1_M-E02_fan-board-NPTH.drl, P1_M-E02_fan-board-PTH.drl |
| gerbers | hole count equals the board's | PASS | 215 holes in the drill files, 215 in the board file (215 plated, 0 plain) |
| gerbers | every board hole is in the drill files at the same place, size and plating | PASS | unmatched: none |
| gerbers | drill sizes within the rules | PASS | sizes [0.3, 3.4] mm; smallest plated 0.3, smallest plain None; rules: plated >= 0.3, plain >= 0.5, all <= 6.3 |
| gerbers | every hole inside the outline | PASS | 0 outside |
| gerbers | zip for upload | PASS | P1_M-E02_fan-board_gerbers.zip: P1_M-E02_fan-board-B_Cu.gbl, P1_M-E02_fan-board-B_Mask.gbs, P1_M-E02_fan-board-B_Paste.gbp, P1_M-E02_fan-board-B_Silkscreen.gbo, P1_M-E02_fan-board-Edge_Cuts.gm1, P1_M-E02_fan-board-F_Cu.gtl, P1_M-E02_fan-board-F_Mask.gts, P1_M-E02_fan-board-F_Paste.gtp, P1_M-E02_fan-board-F_Silkscreen.gto, P1_M-E02_fan-board-In1_Cu.g1, P1_M-E02_fan-board-In2_Cu.g2, P1_M-E02_fan-board-NPTH.drl, P1_M-E02_fan-board-PTH.drl |
| bom | every assembled part has an LCSC number | PASS | 59 parts in 33 lines; missing or malformed: none |
| bom | LCSC numbers checked against jlcpcb.com/parts | WARN | 59 not marked verified: C1, C10, C11, C12, C13, C14, C15, C16, C17, C19, C2, C20, C21, C22, C23, C24, C25, C3, C4, C5, C6, C7, C8, C9, J1, J2, J3, J4, J5, L1, Q1, Q2, Q3, R1, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R2, R20, R21, R22, R3, R4, R5, R6, R7, R8, R9, U1, U2, U3, U4 (stock, price and the part behind each number must be confirmed on the website) |
| bom | parts left out of JLC assembly | WARN | C26, C27, C28, C29, C30, C31, C32, C33, C34, J6, R23, R24, R25, R26, R27, R28, R29, R30, R31, RT1, U5, U6 (JLC_Assemble = no) |
| bom | basic vs extended parts | INFO | 16 basic lines, 17 extended or unmarked (JLC charges a set-up fee per extended part type; recalled, about USD 3 each) |
| bom | BOM and board hold the same parts | PASS | only in BOM: none; only on board: none |
| bom | LCSC numbers the same in schematic and board | PASS | all equal (update the board from the schematic if not) |
| cpl | placement file and JLC BOM hold the same parts | PASS | 59 placed; only in BOM: none; only placed: none |
| cpl | every placement inside the board outline | PASS | outside: none (origin at the bottom-left corner, mm, Y up) |
| cpl | all parts on one side | PASS | bottom-side parts: ['C7', 'C8', 'C13', 'C14', 'C17', 'C21', 'Q1', 'Q2', 'Q3', 'R2', 'R3', 'R4', 'R5', 'R7', 'R8', 'R9', 'R10', 'R11', 'R12', 'R21', 'R22', 'U4'] (JLC's economic assembly places one side; recalled) |
| cpl | through-hole parts in the JLC order | PASS | none: JLC fits these only on its standard assembly service, at extra cost per joint (recalled); otherwise mark JLC_Assemble = no and solder by hand |
| cpl | parts whose footprint origin is not the pad centre | WARN | J4: origin (28.64, 11.40), pad centre (28.64, 12.00), used origin; J5: origin (40.14, 17.90), pad centre (40.14, 18.50), used origin. Check each in JLC's placement preview; correct with JLC_Offset |
| cpl | orientation to confirm in JLC's placement preview | WARN | 12 parts with a polarity or pin 1: Q1 270, Q2 180, Q3 180, U4 0, J1 270, J2 90, J3 90, J4 0, J5 0, U1 180, U2 180, U3 90. JLC's own footprints often differ from KiCad's by 90 or 180 degrees; fix with the JLC_Rotation field, never by hand in the CSV |
| step | every assembled part has a 3D model file | PASS | missing: none |
| step | STEP export without missing-model messages | PASS | 2.31 MB |
| step | STEP imports into CadQuery | PASS | 84 solids, CadQuery 2.8.0 |
| step | one solid or more per part model, plus the board | PASS | 84 solids for 81 part models + 1 board |
| step | box covers the board outline | PASS | STEP box 49.84 x 50.00 x 7.18 mm (x -0.00..49.84, y 0.00..50.00, z -1.69..5.50); board 49.84 x 50.00 mm |
| step | board body size and thickness | PASS | largest solid 49.84 x 50.00 x 0.910 mm, z 0.000..0.910; expected the dielectric, 0.910 mm (KiCad default (no stack-up in the board file)). KiCad's STEP body leaves out copper and mask: the real board is 1.0 mm nominal, so CAD fits must use the full thickness and its tolerance |
| step | board corner at the origin (same frame as the placement file) | PASS | board body from (-0.00, 0.00); expected (0, 0): exported with --drill-origin |
| step | every part's model sits at its placement position | PASS | parts with no model solid over their position: none |
| step | tallest part above the board top | INFO | 4.58 mm above the top face; 1.69 mm below the bottom face (leads, pegs) |

## Files

| File | Bytes | SHA-256 (first 16) |
|---|---|---|
| fab/P1_M-E02_fan-board.step | 2312852 | c9a3a80f1020d28a |
| fab/P1_M-E02_fan-board_bom_full.csv | 9002 | 266f6d6d2b2f55dc |
| fab/P1_M-E02_fan-board_bom_jlc.csv | 1418 | 228df43712683280 |
| fab/P1_M-E02_fan-board_cpl_jlc.csv | 1705 | 9793ef36b2a924c7 |
| fab/P1_M-E02_fan-board_gerbers.zip | 283288 | 969425a0e869033d |
| fab/plots/P1_M-E02_fan-board_board_fab.pdf | 108980 | dbb64b8aa4633d84 |
| fab/plots/P1_M-E02_fan-board_bottom.svg | 375334 | a0dde54bce0a2076 |
| fab/plots/P1_M-E02_fan-board_gerber_bottom_seen_from_top.png | 36013 | e306ddc9d5c01bd4 |
| fab/plots/P1_M-E02_fan-board_gerber_top.png | 41225 | 402f9377b94d03d7 |
| fab/plots/P1_M-E02_fan-board_schematic.pdf | 725052 | 5bdbc22fe26ace74 |
| fab/plots/P1_M-E02_fan-board_top.svg | 460632 | 4c64aba5362100f2 |
| fab/gerbers/P1_M-E02_fan-board-B_Cu.gbl | 169220 | 43f089ce03163f8d |
| fab/gerbers/P1_M-E02_fan-board-B_Mask.gbs | 137908 | 59115dd3214664eb |
| fab/gerbers/P1_M-E02_fan-board-B_Paste.gbp | 4594 | ca1e726b39024f52 |
| fab/gerbers/P1_M-E02_fan-board-B_Silkscreen.gbo | 165037 | 64759a7fc17312f9 |
| fab/gerbers/P1_M-E02_fan-board-Edge_Cuts.gm1 | 1472 | 6caf3422c19ba2a7 |
| fab/gerbers/P1_M-E02_fan-board-F_Cu.gtl | 186611 | 59c87ee34b4861ac |
| fab/gerbers/P1_M-E02_fan-board-F_Mask.gts | 10908 | 4358a893be713849 |
| fab/gerbers/P1_M-E02_fan-board-F_Paste.gtp | 9308 | 52d6a95530f043c8 |
| fab/gerbers/P1_M-E02_fan-board-F_Silkscreen.gto | 41991 | db061a38472bf43f |
| fab/gerbers/P1_M-E02_fan-board-In1_Cu.g1 | 127251 | 993861c54d9bf41f |
| fab/gerbers/P1_M-E02_fan-board-In2_Cu.g2 | 110309 | 92b5cc02b2ea65ec |
| fab/gerbers/P1_M-E02_fan-board-NPTH-drl_map.gbr | 4211 | 34c245ce0dc848cf |
| fab/gerbers/P1_M-E02_fan-board-NPTH.drl | 283 | 8b716b04b379f4a4 |
| fab/gerbers/P1_M-E02_fan-board-PTH-drl_map.gbr | 59620 | 9531cc13b5172572 |
| fab/gerbers/P1_M-E02_fan-board-PTH.drl | 3452 | 0747bd4c59167120 |
| fab/gerbers/P1_M-E02_fan-board-job.gbrjob | 3806 | 86beb58c5750e53b |
| fab/gerbers/P1_M-E02_fan-board_pos_kicad.csv | 5647 | 910cdf03a57005d3 |

## Commands run

    kicad-cli sch erc --format json --severity-all --exit-code-violations -o reports/erc.json P1_M-E02_fan-board.kicad_sch
    kicad-cli pcb drc --format json --severity-all --schematic-parity --exit-code-violations -o reports/drc.json P1_M-E02_fan-board.kicad_pcb
    kpython /home/user/panhalo/proto/pcb/tools/jlc/seed_fault.py /home/user/panhalo/proto/pcb/_canary_P1_M-E02_fan-board/P1_M-E02_fan-board.kicad_pcb power_track_0p25
    kicad-cli pcb drc --format json --severity-error -o /home/user/panhalo/proto/pcb/fan_board/reports/rules_canary_drc.json /home/user/panhalo/proto/pcb/_canary_P1_M-E02_fan-board/P1_M-E02_fan-board.kicad_pcb
    kpython /home/user/panhalo/proto/pcb/tools/jlc/board_info.py P1_M-E02_fan-board.kicad_pcb /home/user/panhalo/proto/pcb/fan_board/reports/board_info.json
    kicad-cli pcb export gerbers -o fab/gerbers/ --layers F.Cu,B.Cu,In1.Cu,In2.Cu,F.Paste,B.Paste,F.Silkscreen,B.Silkscreen,F.Mask,B.Mask,Edge.Cuts --subtract-soldermask --no-x2 --no-netlist --use-drill-file-origin --precision 6 P1_M-E02_fan-board.kicad_pcb
    kicad-cli pcb export drill -o fab/gerbers/ --format excellon --drill-origin plot --excellon-units mm --excellon-zeros-format decimal --excellon-oval-format alternate --excellon-separate-th --generate-map --map-format gerberx2 P1_M-E02_fan-board.kicad_pcb
    kpython -I -W ignore /home/user/panhalo/proto/pcb/tools/jlc/check_gerbers.py fab/gerbers reports/board_info.json /home/user/panhalo/proto/pcb/tools/jlc/jlc_rules.json 4 reports/gerber_check.json
    kicad-cli sch export bom -o fab/P1_M-E02_fan-board_bom_full.csv --fields Value,Reference,Footprint,LCSC,${QUANTITY},MPN,Manufacturer,JLC_Tier,LCSC_Status,JLC_Assemble,JLC_Rotation --labels Value,Reference,Footprint,LCSC,Qty,MPN,Manufacturer,JLC_Tier,LCSC_Status,JLC_Assemble,JLC_Rotation --group-by Value,Footprint,LCSC,JLC_Assemble --ref-range-delimiter  --exclude-dnp P1_M-E02_fan-board.kicad_sch
    kicad-cli pcb export pos -o fab/gerbers/P1_M-E02_fan-board_pos_kicad.csv --format csv --units mm --side both --use-drill-file-origin --exclude-dnp P1_M-E02_fan-board.kicad_pcb
    kicad-cli pcb export step --force --subst-models --no-dnp --drill-origin -o /home/user/panhalo/proto/pcb/fan_board/fab/P1_M-E02_fan-board.step P1_M-E02_fan-board.kicad_pcb
    python3 /home/user/panhalo/proto/pcb/tools/jlc/check_step.py /home/user/panhalo/proto/pcb/fan_board/fab/P1_M-E02_fan-board.step reports/board_info.json reports/step_check.json
    kicad-cli pcb export svg -o fab/plots/P1_M-E02_fan-board_top.svg --layers F.Cu,F.Paste,F.Silkscreen,F.Mask,Edge.Cuts --mode-single --page-size-mode 2 --exclude-drawing-sheet P1_M-E02_fan-board.kicad_pcb
    kicad-cli pcb export svg -o fab/plots/P1_M-E02_fan-board_bottom.svg --layers B.Cu,B.Silkscreen,B.Mask,Edge.Cuts --mode-single --page-size-mode 2 --mirror --exclude-drawing-sheet P1_M-E02_fan-board.kicad_pcb
    kicad-cli pcb export pdf -o fab/plots/P1_M-E02_fan-board_board_fab.pdf --layers F.Fab,F.Silkscreen,Edge.Cuts P1_M-E02_fan-board.kicad_pcb
    kicad-cli sch export pdf -o fab/plots/P1_M-E02_fan-board_schematic.pdf P1_M-E02_fan-board.kicad_sch
    k9root gerbv --export=png --dpi=400 --border=2 --background=#202020 --output=fab/plots/P1_M-E02_fan-board_gerber_top.png --foreground=#c0c0c0 fab/gerbers/P1_M-E02_fan-board-Edge_Cuts.gm1 --foreground=#ffffff fab/gerbers/P1_M-E02_fan-board-F_Silkscreen.gto --foreground=#d4a017 fab/gerbers/P1_M-E02_fan-board-F_Cu.gtl --foreground=#000000 fab/gerbers/P1_M-E02_fan-board-PTH.drl fab/gerbers/P1_M-E02_fan-board-NPTH.drl
    k9root gerbv --export=png --dpi=400 --border=2 --background=#202020 --output=fab/plots/P1_M-E02_fan-board_gerber_bottom_seen_from_top.png --foreground=#c0c0c0 fab/gerbers/P1_M-E02_fan-board-Edge_Cuts.gm1 --foreground=#ffffff fab/gerbers/P1_M-E02_fan-board-B_Silkscreen.gbo --foreground=#d4a017 fab/gerbers/P1_M-E02_fan-board-B_Cu.gbl --foreground=#000000 fab/gerbers/P1_M-E02_fan-board-PTH.drl fab/gerbers/P1_M-E02_fan-board-NPTH.drl

## Simplified build (brief 10.12), 28 Nov 2026

- Re-released after the parts change in `make_schematic.py` (JLC_Assemble = no on the parts listed in `../SIMPLIFIED_BUILD.md`). No copper changed.
- The Gerber and drill export of this run equalled the released files line for line except the export-date lines (TF.CreationDate, "Created by ... date", drill-file date). The released archive was therefore put back unchanged: `fab/P1_M-E02_fan-board_gerbers.zip` SHA-256 f21b54bad9e8567f9d3824d3fb95891879266bc02cbe82eea3fa1110da71c503 (the same as before this change). The SHA-256 of the zip in the table above is that of the re-export and is superseded by this line.
- Upload the zip, `fab/P1_M-E02_fan-board_bom_jlc.csv` and `fab/P1_M-E02_fan-board_cpl_jlc.csv` as they are now.
- The STEP still shows every footprint, placed or not (a conservative envelope for the CAD).
