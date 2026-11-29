# Fabrication report: flow_test

Made by tools/jlc/jlc_fab.py on 2026-11-24T01:00:24+00:00 with KiCad 9.0.8.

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
| rules | rules canary: DRC applies the custom JLC rules | PASS | seeded fault (track on GND narrowed to 0.25 mm) was caught |
| board | copper layers | PASS | 4 in the board, 4 expected |
| board | drill/place origin at the outline's bottom-left corner | PASS | origin (100.0, 130.0); outline left 100.0, bottom 130.0; board 46.0 x 30.0 mm |
| board | copper pours filled | PASS | 4 pours, 0 unfilled |
| gerbers | gerber files present | PASS | missing: none; unexpected: none |
| gerbers | outline size and origin | PASS | Gerber outline 46.000 x 30.000 mm from (0.000, 0.000); board file 46.000 x 30.000 mm from (0, 0) |
| gerbers | top copper: copper to board edge | PASS | closest copper 0.300 mm from the edge (rule 0.3 mm; note: a box test, exact for rectangular boards) |
| gerbers | top copper: thinnest drawn line | PASS | line widths used: [0.15, 0.2, 0.375, 0.5] mm (rule min 0.127 mm) |
| gerbers | bottom copper: copper to board edge | PASS | closest copper 0.300 mm from the edge (rule 0.3 mm; note: a box test, exact for rectangular boards) |
| gerbers | bottom copper: thinnest drawn line | PASS | line widths used: [] mm (rule min 0.127 mm) |
| gerbers | inner copper 1 (In1.Cu): copper to board edge | PASS | closest copper 0.300 mm from the edge (rule 0.3 mm; note: a box test, exact for rectangular boards) |
| gerbers | inner copper 1 (In1.Cu): thinnest drawn line | PASS | line widths used: [0.2, 0.5] mm (rule min 0.127 mm) |
| gerbers | inner copper 2 (In2.Cu): copper to board edge | PASS | closest copper 0.300 mm from the edge (rule 0.3 mm; note: a box test, exact for rectangular boards) |
| gerbers | inner copper 2 (In2.Cu): thinnest drawn line | PASS | line widths used: [0.2, 0.5] mm (rule min 0.127 mm) |
| gerbers | top paste layer matches SMD parts | PASS | 40 paste openings; 10 SMD parts on top |
| gerbers | drill files present | PASS | flow_test-NPTH.drl, flow_test-PTH.drl |
| gerbers | hole count equals the board's | PASS | 21 holes in the drill files, 21 in the board file (17 plated, 4 plain) |
| gerbers | every board hole is in the drill files at the same place, size and plating | PASS | unmatched: none |
| gerbers | drill sizes within the rules | PASS | sizes [0.3, 0.4, 0.6, 0.65, 0.95, 2.2] mm; smallest plated 0.3, smallest plain 0.65; rules: plated >= 0.3, plain >= 0.5, all <= 6.3 |
| gerbers | every hole inside the outline | PASS | 0 outside |
| gerbers | slot width | PASS | 4 slots, narrowest 0.6 mm (JLC plated slot minimum 0.5 mm, recalled) |
| gerbers | zip for upload | PASS | flow_test_gerbers.zip: flow_test-B_Cu.gbl, flow_test-B_Mask.gbs, flow_test-B_Paste.gbp, flow_test-B_Silkscreen.gbo, flow_test-Edge_Cuts.gm1, flow_test-F_Cu.gtl, flow_test-F_Mask.gts, flow_test-F_Paste.gtp, flow_test-F_Silkscreen.gto, flow_test-In1_Cu.g1, flow_test-In2_Cu.g2, flow_test-NPTH.drl, flow_test-PTH.drl |
| bom | every assembled part has an LCSC number | PASS | 11 parts in 10 lines; missing or malformed: none |
| bom | LCSC numbers checked against jlcpcb.com/parts | WARN | 11 not marked verified: C1, C2, D1, J1, J2, J3, R1, R2, R3, SW1, U1 (stock, price and the part behind each number must be confirmed on the website) |
| bom | basic vs extended parts | INFO | 7 basic lines, 3 extended or unmarked (JLC charges a set-up fee per extended part type; recalled, about USD 3 each) |
| bom | BOM and board hold the same parts | PASS | only in BOM: none; only on board: none |
| bom | LCSC numbers the same in schematic and board | PASS | all equal (update the board from the schematic if not) |
| cpl | placement file and JLC BOM hold the same parts | PASS | 11 placed; only in BOM: none; only placed: none |
| cpl | every placement inside the board outline | PASS | outside: none (origin at the bottom-left corner, mm, Y up) |
| cpl | all parts on one side | PASS | bottom-side parts: none (JLC's economic assembly places one side; recalled) |
| cpl | through-hole parts in the JLC order | WARN | J2: JLC fits these only on its standard assembly service, at extra cost per joint (recalled); otherwise mark JLC_Assemble = no and solder by hand |
| cpl | parts whose footprint origin is not the pad centre | WARN | J1: origin (3.65, 15.00), pad centre (5.11, 15.00), used origin; J2: origin (10.00, 4.50), pad centre (13.75, 4.50), used pad centre. Check each in JLC's placement preview; correct with JLC_Offset |
| cpl | orientation to confirm in JLC's placement preview | WARN | 6 parts with a polarity or pin 1: D1 180, J1 270, J2 0, J3 0, SW1 0, U1 0. JLC's own footprints often differ from KiCad's by 90 or 180 degrees; fix with the JLC_Rotation field, never by hand in the CSV |
| step | every assembled part has a 3D model file | PASS | missing: none |
| step | STEP export without missing-model messages | PASS | 0.77 MB |
| step | STEP imports into CadQuery | PASS | 13 solids, CadQuery 2.8.0 |
| step | one solid or more per part model, plus the board | PASS | 13 solids for 11 part models + 1 board |
| step | box covers the board outline | PASS | STEP box 46.00 x 30.00 x 10.40 mm (x -0.00..46.00, y -0.00..30.00, z -1.81..8.60); board 46.00 x 30.00 mm |
| step | board body size and thickness | PASS | largest solid 46.00 x 30.00 x 1.510 mm, z 0.000..1.510; expected the dielectric, 1.510 mm (KiCad default (no stack-up in the board file)). KiCad's STEP body leaves out copper and mask: the real board is 1.6 mm nominal, so CAD fits must use the full thickness and its tolerance |
| step | board corner at the origin (same frame as the placement file) | PASS | board body from (-0.00, -0.00); expected (0, 0): exported with --drill-origin |
| step | every part's model sits at its placement position | PASS | parts with no model solid over their position: none |
| step | tallest part above the board top | INFO | 7.09 mm above the top face; 1.81 mm below the bottom face (leads, pegs) |

## Files

| File | Bytes | SHA-256 (first 16) |
|---|---|---|
| fab/flow_test.step | 766714 | c6955b418a4980c1 |
| fab/flow_test_bom_full.csv | 1971 | a05453acaed86305 |
| fab/flow_test_bom_jlc.csv | 509 | 60b571d9ab5a40c2 |
| fab/flow_test_cpl_jlc.csv | 331 | dbd8bad7d6774120 |
| fab/flow_test_gerbers.zip | 48725 | d90224e7a6cfc2b6 |
| fab/plots/flow_test_board_fab.pdf | 29347 | 207803ff80e6856d |
| fab/plots/flow_test_bottom.svg | 30627 | 8582a8b0fe9659cd |
| fab/plots/flow_test_gerber_bottom_seen_from_top.png | 6340 | c0928eba49a54965 |
| fab/plots/flow_test_gerber_top.png | 11633 | 822150f2694b1d1f |
| fab/plots/flow_test_schematic.pdf | 106359 | b8324f28b1151372 |
| fab/plots/flow_test_top.svg | 106798 | f0d0ccf63b0e63c9 |
| fab/gerbers/flow_test-B_Cu.gbl | 23789 | 4c7a534b3f01a792 |
| fab/gerbers/flow_test-B_Mask.gbs | 1586 | 5f23acc4df4ac92c |
| fab/gerbers/flow_test-B_Paste.gbp | 499 | e66ebe5132fceb7c |
| fab/gerbers/flow_test-B_Silkscreen.gbo | 8680 | 686d4a1ee2f0dd58 |
| fab/gerbers/flow_test-Edge_Cuts.gm1 | 941 | 9d59066fe26f95ce |
| fab/gerbers/flow_test-F_Cu.gtl | 56282 | b30bb07127bb859a |
| fab/gerbers/flow_test-F_Mask.gts | 3495 | 1fc18cb3eb3f7b69 |
| fab/gerbers/flow_test-F_Paste.gtp | 2948 | 674236eea2af7a3f |
| fab/gerbers/flow_test-F_Silkscreen.gto | 24535 | 6568a6832a394d1d |
| fab/gerbers/flow_test-In1_Cu.g1 | 22037 | af75217781361773 |
| fab/gerbers/flow_test-In2_Cu.g2 | 24654 | 7f80c9a5668e34d8 |
| fab/gerbers/flow_test-NPTH-drl_map.gbr | 37816 | 73fadfa514b9be2b |
| fab/gerbers/flow_test-NPTH.drl | 456 | 6c21a43832ae063d |
| fab/gerbers/flow_test-PTH-drl_map.gbr | 55603 | 67923335ec617c6e |
| fab/gerbers/flow_test-PTH.drl | 786 | 9ba5a8b190ab3469 |
| fab/gerbers/flow_test-job.gbrjob | 3694 | 4b8560d8511dc45d |
| fab/gerbers/flow_test_pos_kicad.csv | 874 | 0145e275aeb474b1 |

## Commands run

    kicad-cli sch erc --format json --severity-all --exit-code-violations -o reports/erc.json flow_test.kicad_sch
    kicad-cli pcb drc --format json --severity-all --schematic-parity --exit-code-violations -o reports/drc.json flow_test.kicad_pcb
    kpython /home/user/panhalo/proto/pcb/tools/jlc/seed_fault.py /home/user/panhalo/proto/pcb/_canary_flow_test/flow_test.kicad_pcb power_track_0p25
    kicad-cli pcb drc --format json --severity-error -o /home/user/panhalo/proto/pcb/_flow_test_4layer/reports/rules_canary_drc.json /home/user/panhalo/proto/pcb/_canary_flow_test/flow_test.kicad_pcb
    kpython /home/user/panhalo/proto/pcb/tools/jlc/board_info.py flow_test.kicad_pcb /home/user/panhalo/proto/pcb/_flow_test_4layer/reports/board_info.json
    kicad-cli pcb export gerbers -o fab/gerbers/ --layers F.Cu,B.Cu,In1.Cu,In2.Cu,F.Paste,B.Paste,F.Silkscreen,B.Silkscreen,F.Mask,B.Mask,Edge.Cuts --subtract-soldermask --no-x2 --no-netlist --use-drill-file-origin --precision 6 flow_test.kicad_pcb
    kicad-cli pcb export drill -o fab/gerbers/ --format excellon --drill-origin plot --excellon-units mm --excellon-zeros-format decimal --excellon-oval-format alternate --excellon-separate-th --generate-map --map-format gerberx2 flow_test.kicad_pcb
    kpython -I -W ignore /home/user/panhalo/proto/pcb/tools/jlc/check_gerbers.py fab/gerbers reports/board_info.json /home/user/panhalo/proto/pcb/tools/jlc/jlc_rules.json 4 reports/gerber_check.json
    kicad-cli sch export bom -o fab/flow_test_bom_full.csv --fields Value,Reference,Footprint,LCSC,${QUANTITY},MPN,Manufacturer,JLC_Tier,LCSC_Status,JLC_Assemble,JLC_Rotation --labels Value,Reference,Footprint,LCSC,Qty,MPN,Manufacturer,JLC_Tier,LCSC_Status,JLC_Assemble,JLC_Rotation --group-by Value,Footprint,LCSC,JLC_Assemble --ref-range-delimiter  --exclude-dnp flow_test.kicad_sch
    kicad-cli pcb export pos -o fab/gerbers/flow_test_pos_kicad.csv --format csv --units mm --side both --use-drill-file-origin --exclude-dnp flow_test.kicad_pcb
    kicad-cli pcb export step --force --subst-models --no-dnp --drill-origin -o /home/user/panhalo/proto/pcb/_flow_test_4layer/fab/flow_test.step flow_test.kicad_pcb
    python3 /home/user/panhalo/proto/pcb/tools/jlc/check_step.py /home/user/panhalo/proto/pcb/_flow_test_4layer/fab/flow_test.step reports/board_info.json reports/step_check.json
    kicad-cli pcb export svg -o fab/plots/flow_test_top.svg --layers F.Cu,F.Paste,F.Silkscreen,F.Mask,Edge.Cuts --mode-single --page-size-mode 2 --exclude-drawing-sheet flow_test.kicad_pcb
    kicad-cli pcb export svg -o fab/plots/flow_test_bottom.svg --layers B.Cu,B.Silkscreen,B.Mask,Edge.Cuts --mode-single --page-size-mode 2 --mirror --exclude-drawing-sheet flow_test.kicad_pcb
    kicad-cli pcb export pdf -o fab/plots/flow_test_board_fab.pdf --layers F.Fab,F.Silkscreen,Edge.Cuts flow_test.kicad_pcb
    kicad-cli sch export pdf -o fab/plots/flow_test_schematic.pdf flow_test.kicad_sch
    k9root gerbv --export=png --dpi=400 --border=2 --background=#202020 --output=fab/plots/flow_test_gerber_top.png --foreground=#c0c0c0 fab/gerbers/flow_test-Edge_Cuts.gm1 --foreground=#ffffff fab/gerbers/flow_test-F_Silkscreen.gto --foreground=#d4a017 fab/gerbers/flow_test-F_Cu.gtl --foreground=#000000 fab/gerbers/flow_test-PTH.drl fab/gerbers/flow_test-NPTH.drl
    k9root gerbv --export=png --dpi=400 --border=2 --background=#202020 --output=fab/plots/flow_test_gerber_bottom_seen_from_top.png --foreground=#c0c0c0 fab/gerbers/flow_test-Edge_Cuts.gm1 --foreground=#ffffff fab/gerbers/flow_test-B_Silkscreen.gbo --foreground=#d4a017 fab/gerbers/flow_test-B_Cu.gbl --foreground=#000000 fab/gerbers/flow_test-PTH.drl fab/gerbers/flow_test-NPTH.drl
