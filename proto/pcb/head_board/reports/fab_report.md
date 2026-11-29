# Fabrication report: P1_M-E01_head-board

Made by tools/jlc/jlc_fab.py on 2026-11-28T18:04:26+00:00 with KiCad 9.0.8.

**Verdict: PASS with items for a person to check.** 44 passed, 4 for a person to check, 0 failed, 2 for information.

| Group | Check | Result | Detail |
|---|---|---|---|
| rules | rules file parses | PASS | 11 rules |
| rules | rules file matches tools/jlc/jlcpcb_4layer.kicad_dru | PASS | missing: none; changed: none; project-only rules: none |
| rules | board-setup minimums not looser than jlc_rules.json | PASS | all at or above |
| schematic | ERC (errors and warnings) | PASS | 0 findings |
| board | DRC (errors and warnings) | PASS | 0 findings |
| board | DRC: every connection routed | PASS | 0 unconnected |
| board | DRC: board matches schematic | PASS | 0 differences |
| rules | rules canary: DRC applies the custom JLC rules | PASS | seeded fault (track on /VBAT narrowed to 0.25 mm) was caught |
| board | copper layers | PASS | 4 in the board, 4 expected |
| board | drill/place origin at the outline's bottom-left corner | PASS | origin (12.7, 87.3); outline left 12.700000000000001, bottom 87.3; board 74.6 x 74.6 mm |
| board | copper pours filled | PASS | 6 pours, 0 unfilled |
| gerbers | gerber files present | PASS | missing: none; unexpected: none |
| gerbers | outline size and origin | PASS | Gerber outline 74.600 x 74.600 mm from (0.000, 0.000); board file 74.600 x 74.600 mm from (0, 0) |
| gerbers | top copper: copper to board edge | PASS | closest copper 0.305 mm from the edge (rule 0.3 mm; note: a box test, exact for rectangular boards) |
| gerbers | top copper: thinnest drawn line | PASS | line widths used: [0.15, 0.2, 0.3, 0.4, 0.5, 0.8, 0.9, 1.0, 1.2, 1.5, 1.55, 1.6, 1.8, 3.2] mm (rule min 0.127 mm) |
| gerbers | bottom copper: copper to board edge | PASS | closest copper 0.305 mm from the edge (rule 0.3 mm; note: a box test, exact for rectangular boards) |
| gerbers | bottom copper: thinnest drawn line | PASS | line widths used: [0.15, 0.2, 0.25, 0.3, 0.8, 0.9, 1.0, 1.2, 1.5, 1.6, 3.0, 4.0] mm (rule min 0.127 mm) |
| gerbers | inner copper 1 (In1.Cu): copper to board edge | PASS | closest copper 0.305 mm from the edge (rule 0.3 mm; note: a box test, exact for rectangular boards) |
| gerbers | inner copper 1 (In1.Cu): thinnest drawn line | PASS | line widths used: [] mm (rule min 0.127 mm) |
| gerbers | inner copper 2 (In2.Cu): copper to board edge | PASS | closest copper 0.305 mm from the edge (rule 0.3 mm; note: a box test, exact for rectangular boards) |
| gerbers | inner copper 2 (In2.Cu): thinnest drawn line | PASS | line widths used: [0.127, 0.15, 0.2, 0.3] mm (rule min 0.127 mm) |
| gerbers | top paste layer matches SMD parts | PASS | 355 paste openings; 127 SMD parts on top |
| gerbers | drill files present | PASS | P1_M-E01_head-board-NPTH.drl, P1_M-E01_head-board-PTH.drl |
| gerbers | hole count equals the board's | PASS | 320 holes in the drill files, 320 in the board file (314 plated, 6 plain) |
| gerbers | every board hole is in the drill files at the same place, size and plating | PASS | unmatched: none |
| gerbers | drill sizes within the rules | PASS | sizes [0.3, 0.4, 0.6, 0.65, 2.4] mm; smallest plated 0.3, smallest plain 0.65; rules: plated >= 0.3, plain >= 0.5, all <= 6.3 |
| gerbers | every hole inside the outline | PASS | 0 outside |
| gerbers | slot width | PASS | 4 slots, narrowest 0.6 mm (JLC plated slot minimum 0.5 mm, recalled) |
| gerbers | zip for upload | PASS | P1_M-E01_head-board_gerbers.zip: P1_M-E01_head-board-B_Cu.gbl, P1_M-E01_head-board-B_Mask.gbs, P1_M-E01_head-board-B_Paste.gbp, P1_M-E01_head-board-B_Silkscreen.gbo, P1_M-E01_head-board-Edge_Cuts.gm1, P1_M-E01_head-board-F_Cu.gtl, P1_M-E01_head-board-F_Mask.gts, P1_M-E01_head-board-F_Paste.gtp, P1_M-E01_head-board-F_Silkscreen.gto, P1_M-E01_head-board-In1_Cu.g1, P1_M-E01_head-board-In2_Cu.g2, P1_M-E01_head-board-NPTH.drl, P1_M-E01_head-board-PTH.drl |
| bom | every assembled part has an LCSC number | PASS | 121 parts in 41 lines; missing or malformed: none |
| bom | LCSC numbers checked against jlcpcb.com/parts | WARN | 121 not marked verified: C1, C10, C11, C12, C13, C14, C15, C16, C18, C20, C21, C22, C23, C24, C3, C4, C6, C7, C8, C9, D1, D10, D11, D12, D13, D14, D15, D16, D17, D18, D2, D20, D3, D4, D5, D6, D7, D8, D9, F2, J2, J3, J4, J5, L1, Q1, Q10, Q12, Q13, Q2, Q4, Q5, Q6, Q7, Q8, R1, R10, R101, R102, R103, R104, R105, R106, R107, R108, R109, R11, R110, R111, R112, R113, R114, R115, R116, R117, R118, R12, R15, R16, R17, R18, R19, R2, R20, R21, R22, R23, R25, R26, R27, R28, R3, R30, R31, R32, R33, R34, R35, R37, R38, R39, R4, R40, R41, R43, R44, R45, R46, R5, R6, R7, R8, R9, RT2, SW1, TH1, U1, U2, U3, U4, U5 (stock, price and the part behind each number must be confirmed on the website) |
| bom | parts left out of JLC assembly | WARN | BZ1, C17, C25, C26, C27, C28, D21, F1, J1, Q9, R29, R47, R48, R49, R50, RT1, U6, U7 (JLC_Assemble = no) |
| bom | basic vs extended parts | INFO | 24 basic lines, 17 extended or unmarked (JLC charges a set-up fee per extended part type; recalled, about USD 3 each) |
| bom | BOM and board hold the same parts | PASS | only in BOM: none; only on board: none |
| bom | LCSC numbers the same in schematic and board | PASS | all equal (update the board from the schematic if not) |
| cpl | placement file and JLC BOM hold the same parts | PASS | 121 placed; only in BOM: none; only placed: none |
| cpl | every placement inside the board outline | PASS | outside: none (origin at the bottom-left corner, mm, Y up) |
| cpl | all parts on one side | PASS | bottom-side parts: ['D20', 'J2', 'J3', 'J4', 'J5', 'RT2', 'TH1', 'U1', 'U5'] (JLC's economic assembly places one side; recalled) |
| cpl | through-hole parts in the JLC order | PASS | none: JLC fits these only on its standard assembly service, at extra cost per joint (recalled); otherwise mark JLC_Assemble = no and solder by hand |
| cpl | parts whose footprint origin is not the pad centre | WARN | J4: origin (37.30, 71.57), pad centre (37.30, 70.43), used origin; J5: origin (46.49, 9.00), pad centre (45.94, 9.00), used origin; U1: origin (34.70, 8.80), pad centre (37.40, 8.80), used origin. Check each in JLC's placement preview; correct with JLC_Offset |
| cpl | orientation to confirm in JLC's placement preview | WARN | 42 parts with a polarity or pin 1: D20 0, J2 0, J3 180, J4 0, J5 90, RT2 270, TH1 270, U1 270, U5 270, D1 60, D2 72, D3 84, D4 96, D5 108, D6 120, D7 240, D8 252, D9 264, D10 276, D11 288, D12 300, D13 330, D14 159, D15 354, D16 186, D17 18, D18 30, F2 0, Q1 90, Q2 270, Q4 0, Q5 90, Q6 90, Q7 90, Q8 90, Q10 0, Q12 0, Q13 0, SW1 0, U2 0, U3 90, U4 0. JLC's own footprints often differ from KiCad's by 90 or 180 degrees; fix with the JLC_Rotation field, never by hand in the CSV |
| step | every assembled part has a 3D model file | PASS | missing: none |
| step | STEP export without missing-model messages | PASS | 8.00 MB |
| step | STEP imports into CadQuery | PASS | 538 solids, CadQuery 2.8.0 |
| step | one solid or more per part model, plus the board | PASS | 538 solids for 139 part models + 1 board |
| step | box covers the board outline | PASS | STEP box 74.60 x 75.25 x 8.08 mm (x 0.00..74.60, y 0.00..75.25, z -5.59..2.50); board 74.60 x 74.60 mm |
| step | board body size and thickness | PASS | largest solid 74.60 x 74.60 x 0.910 mm, z 0.000..0.910; expected the dielectric, 0.910 mm (KiCad default (no stack-up in the board file)). KiCad's STEP body leaves out copper and mask: the real board is 1.0 mm nominal, so CAD fits must use the full thickness and its tolerance |
| step | board corner at the origin (same frame as the placement file) | PASS | board body from (0.00, 0.00); expected (0, 0): exported with --drill-origin |
| step | every part's model sits at its placement position | PASS | parts with no model solid over their position: none |
| step | tallest part above the board top | INFO | 1.58 mm above the top face; 5.59 mm below the bottom face (leads, pegs) |

## Files

| File | Bytes | SHA-256 (first 16) |
|---|---|---|
| fab/P1_M-E01_head-board.step | 7998737 | 21ace1c5590ac142 |
| fab/P1_M-E01_head-board_bom_full.csv | 11671 | ffc4f5db89ed18ea |
| fab/P1_M-E01_head-board_bom_jlc.csv | 2030 | a59a344e4ce813bc |
| fab/P1_M-E01_head-board_cpl_jlc.csv | 3394 | cb0e3cf231363695 |
| fab/P1_M-E01_head-board_gerbers.zip | 375276 | 0165ad5191ed48d8 |
| fab/plots/P1_M-E01_head-board_board_fab.pdf | 190805 | 5f0997e01f3a7097 |
| fab/plots/P1_M-E01_head-board_bottom.svg | 391358 | 5efdda2375b908dd |
| fab/plots/P1_M-E01_head-board_gerber_bottom_seen_from_top.png | 60868 | 05d28dd0d9ee21c2 |
| fab/plots/P1_M-E01_head-board_gerber_top.png | 80926 | 9750d4a2f191a649 |
| fab/plots/P1_M-E01_head-board_schematic.pdf | 892259 | 09fc6f200b230afe |
| fab/plots/P1_M-E01_head-board_top.svg | 814979 | cab6f17d939abd3f |
| fab/gerbers/P1_M-E01_head-board-B_Cu.gbl | 276604 | d9507f901903e64d |
| fab/gerbers/P1_M-E01_head-board-B_Mask.gbs | 5785 | f78e16ad4d86a8ff |
| fab/gerbers/P1_M-E01_head-board-B_Paste.gbp | 5459 | cc4931f7f2149390 |
| fab/gerbers/P1_M-E01_head-board-B_Silkscreen.gbo | 51766 | 5f70e2f6692295b4 |
| fab/gerbers/P1_M-E01_head-board-Edge_Cuts.gm1 | 4540 | 8af42630d392e7dc |
| fab/gerbers/P1_M-E01_head-board-F_Cu.gtl | 377669 | 09773cc14e0f2175 |
| fab/gerbers/P1_M-E01_head-board-F_Mask.gts | 16734 | 41cd00d89efd6fbc |
| fab/gerbers/P1_M-E01_head-board-F_Paste.gtp | 16024 | fb5ae37cf481ce13 |
| fab/gerbers/P1_M-E01_head-board-F_Silkscreen.gto | 68116 | 855a58ccc42440b5 |
| fab/gerbers/P1_M-E01_head-board-In1_Cu.g1 | 262001 | b915d402b90626c7 |
| fab/gerbers/P1_M-E01_head-board-In2_Cu.g2 | 194114 | ea4c3a1f6f7a26f1 |
| fab/gerbers/P1_M-E01_head-board-NPTH-drl_map.gbr | 39367 | 643020f4ae4f888d |
| fab/gerbers/P1_M-E01_head-board-NPTH.drl | 483 | fbead95e67033431 |
| fab/gerbers/P1_M-E01_head-board-PTH-drl_map.gbr | 73989 | 31a4a8f2fc367f24 |
| fab/gerbers/P1_M-E01_head-board-PTH.drl | 4974 | e2ada5ad2d6665cf |
| fab/gerbers/P1_M-E01_head-board-job.gbrjob | 3814 | c17629b57d93f143 |
| fab/gerbers/P1_M-E01_head-board_pos_kicad.csv | 9570 | 1526ca46b28ec9d8 |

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

## Simplified build (brief 10.12), 28 Nov 2026

- Re-released after the parts change in `make_schematic.py` (JLC_Assemble = no on the parts listed in `../SIMPLIFIED_BUILD.md`). No copper changed.
- The Gerber and drill export of this run equalled the released files line for line except the export-date lines (TF.CreationDate, "Created by ... date", drill-file date). The released archive was therefore put back unchanged: `fab/P1_M-E01_head-board_gerbers.zip` SHA-256 1d2fc4404a447e411e13f20c738eac41bf6ac69d2aa3ba2dfaf06abb3a23594e (the same as before this change). The SHA-256 of the zip in the table above is that of the re-export and is superseded by this line.
- Upload the zip, `fab/P1_M-E01_head-board_bom_jlc.csv` and `fab/P1_M-E01_head-board_cpl_jlc.csv` as they are now.
- The STEP still shows every footprint, placed or not (a conservative envelope for the CAD).
