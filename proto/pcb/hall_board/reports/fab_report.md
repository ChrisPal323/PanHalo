# Fabrication report: P1_M-E03_hall-board

Made by tools/jlc/jlc_fab.py on 2026-11-28T17:15:31+00:00 with KiCad 9.0.8.

**Verdict: PASS with items for a person to check.** 39 passed, 3 for a person to check, 0 failed, 2 for information.

| Group | Check | Result | Detail |
|---|---|---|---|
| rules | rules file parses | PASS | 11 rules |
| rules | rules file matches tools/jlc/jlcpcb_2layer.kicad_dru | PASS | missing: none; changed: none; project-only rules: none |
| rules | board-setup minimums not looser than jlc_rules.json | PASS | all at or above |
| schematic | ERC (errors and warnings) | PASS | 0 findings |
| board | DRC (errors and warnings) | PASS | 0 findings |
| board | DRC: every connection routed | PASS | 0 unconnected |
| board | DRC: board matches schematic | PASS | 0 differences |
| rules | rules canary: DRC applies the custom JLC rules | PASS | seeded fault (track on GND narrowed to 0.25 mm) was caught |
| board | copper layers | PASS | 2 in the board, 2 expected |
| board | drill/place origin at the outline's bottom-left corner | PASS | origin (100.0, 106.0); outline left 100.0, bottom 106.0; board 26.0 x 12.0 mm |
| board | copper pours filled | PASS | 2 pours, 0 unfilled |
| gerbers | gerber files present | PASS | missing: none; unexpected: none |
| gerbers | outline size and origin | PASS | Gerber outline 26.000 x 12.000 mm from (0.000, 0.000); board file 26.000 x 12.000 mm from (0, 0) |
| gerbers | top copper: copper to board edge | PASS | closest copper 0.300 mm from the edge (rule 0.3 mm; note: a box test, exact for rectangular boards) |
| gerbers | top copper: thinnest drawn line | PASS | line widths used: [0.2, 0.3] mm (rule min 0.15 mm) |
| gerbers | bottom copper: copper to board edge | PASS | closest copper 0.300 mm from the edge (rule 0.3 mm; note: a box test, exact for rectangular boards) |
| gerbers | bottom copper: thinnest drawn line | PASS | line widths used: [0.2] mm (rule min 0.15 mm) |
| gerbers | top paste layer matches SMD parts | PASS | 20 paste openings; 5 SMD parts on top |
| gerbers | drill files present | PASS | P1_M-E03_hall-board-NPTH.drl, P1_M-E03_hall-board-PTH.drl |
| gerbers | hole count equals the board's | PASS | 16 holes in the drill files, 16 in the board file (16 plated, 0 plain) |
| gerbers | every board hole is in the drill files at the same place, size and plating | PASS | unmatched: none |
| gerbers | drill sizes within the rules | PASS | sizes [0.3] mm; smallest plated 0.3, smallest plain None; rules: plated >= 0.3, plain >= 0.5, all <= 6.3 |
| gerbers | every hole inside the outline | PASS | 0 outside |
| gerbers | zip for upload | PASS | P1_M-E03_hall-board_gerbers.zip: P1_M-E03_hall-board-B_Cu.gbl, P1_M-E03_hall-board-B_Mask.gbs, P1_M-E03_hall-board-B_Paste.gbp, P1_M-E03_hall-board-B_Silkscreen.gbo, P1_M-E03_hall-board-Edge_Cuts.gm1, P1_M-E03_hall-board-F_Cu.gtl, P1_M-E03_hall-board-F_Mask.gts, P1_M-E03_hall-board-F_Paste.gtp, P1_M-E03_hall-board-F_Silkscreen.gto, P1_M-E03_hall-board-NPTH.drl, P1_M-E03_hall-board-PTH.drl |
| bom | every assembled part has an LCSC number | PASS | 5 parts in 5 lines; missing or malformed: none |
| bom | LCSC numbers checked against jlcpcb.com/parts | WARN | 5 not marked verified: C1, J1, J2, RT1, U1 (stock, price and the part behind each number must be confirmed on the website) |
| bom | basic vs extended parts | INFO | 1 basic lines, 4 extended or unmarked (JLC charges a set-up fee per extended part type; recalled, about USD 3 each) |
| bom | BOM and board hold the same parts | PASS | only in BOM: none; only on board: none |
| bom | LCSC numbers the same in schematic and board | PASS | all equal (update the board from the schematic if not) |
| cpl | placement file and JLC BOM hold the same parts | PASS | 5 placed; only in BOM: none; only placed: none |
| cpl | every placement inside the board outline | PASS | outside: none (origin at the bottom-left corner, mm, Y up) |
| cpl | all parts on one side | PASS | bottom-side parts: none (JLC's economic assembly places one side; recalled) |
| cpl | through-hole parts in the JLC order | PASS | none: JLC fits these only on its standard assembly service, at extra cost per joint (recalled); otherwise mark JLC_Assemble = no and solder by hand |
| cpl | parts whose footprint origin is not the pad centre | WARN | J1: origin (18.20, 9.40), pad centre (18.20, 8.80), used origin; J2: origin (16.32, 2.60), pad centre (16.32, 3.20), used origin. Check each in JLC's placement preview; correct with JLC_Offset |
| cpl | orientation to confirm in JLC's placement preview | WARN | 4 parts with a polarity or pin 1: J1 180, J2 0, RT1 270, U1 180. JLC's own footprints often differ from KiCad's by 90 or 180 degrees; fix with the JLC_Rotation field, never by hand in the CSV |
| step | every assembled part has a 3D model file | PASS | missing: none |
| step | STEP export without missing-model messages | PASS | 0.64 MB |
| step | STEP imports into CadQuery | PASS | 6 solids, CadQuery 2.8.0 |
| step | one solid or more per part model, plus the board | PASS | 6 solids for 5 part models + 1 board |
| step | box covers the board outline | PASS | STEP box 26.00 x 12.00 x 4.20 mm (x -0.00..26.00, y -0.00..12.00, z 0.00..4.20); board 26.00 x 12.00 mm |
| step | board body size and thickness | PASS | largest solid 26.00 x 12.00 x 0.710 mm, z 0.000..0.710; expected the dielectric, 0.710 mm (KiCad default (no stack-up in the board file)). KiCad's STEP body leaves out copper and mask: the real board is 0.8 mm nominal, so CAD fits must use the full thickness and its tolerance |
| step | board corner at the origin (same frame as the placement file) | PASS | board body from (-0.00, -0.00); expected (0, 0): exported with --drill-origin |
| step | every part's model sits at its placement position | PASS | parts with no model solid over their position: none |
| step | tallest part above the board top | INFO | 3.49 mm above the top face; 0.00 mm below the bottom face (leads, pegs) |

## Files

| File | Bytes | SHA-256 (first 16) |
|---|---|---|
| fab/P1_M-E03_hall-board.step | 644048 | a1f9d4596b34509b |
| fab/P1_M-E03_hall-board_bom_full.csv | 1184 | 98b72fffbf4703cf |
| fab/P1_M-E03_hall-board_bom_jlc.csv | 313 | 212ba050e9ef5566 |
| fab/P1_M-E03_hall-board_cpl_jlc.csv | 168 | e57ebaa82799702e |
| fab/P1_M-E03_hall-board_gerbers.zip | 20431 | 44a2c7431ce8744c |
| fab/plots/P1_M-E03_hall-board_board_fab.pdf | 15774 | 6769fdfddbb690d1 |
| fab/plots/P1_M-E03_hall-board_bottom.svg | 19997 | 1aa57d099f02a8b1 |
| fab/plots/P1_M-E03_hall-board_gerber_bottom_seen_from_top.png | 2859 | 9c926897f62febb5 |
| fab/plots/P1_M-E03_hall-board_gerber_top.png | 5398 | e5ae11366e47d9e7 |
| fab/plots/P1_M-E03_hall-board_schematic.pdf | 118171 | 3dfdee9d90f6ef0d |
| fab/plots/P1_M-E03_hall-board_top.svg | 55970 | 84b1eedd95ac491f |
| fab/gerbers/P1_M-E03_hall-board-B_Cu.gbl | 9247 | 9f710e802bc527b4 |
| fab/gerbers/P1_M-E03_hall-board-B_Mask.gbs | 514 | f9bb97669b145a6e |
| fab/gerbers/P1_M-E03_hall-board-B_Paste.gbp | 509 | e056fbdabaab4d58 |
| fab/gerbers/P1_M-E03_hall-board-B_Silkscreen.gbo | 8608 | 14c38f4617c1f438 |
| fab/gerbers/P1_M-E03_hall-board-Edge_Cuts.gm1 | 951 | 7e4d9411013a60fa |
| fab/gerbers/P1_M-E03_hall-board-F_Cu.gtl | 27965 | 63d1672cf8ea0fcc |
| fab/gerbers/P1_M-E03_hall-board-F_Mask.gts | 2440 | 3047f9e4f205d883 |
| fab/gerbers/P1_M-E03_hall-board-F_Paste.gtp | 2365 | 7f71a22ca9af0536 |
| fab/gerbers/P1_M-E03_hall-board-F_Silkscreen.gto | 10507 | bc535258b9abb6e1 |
| fab/gerbers/P1_M-E03_hall-board-NPTH-drl_map.gbr | 3738 | 0cd576d9593b4fd6 |
| fab/gerbers/P1_M-E03_hall-board-NPTH.drl | 283 | 85adf82909ab0891 |
| fab/gerbers/P1_M-E03_hall-board-PTH-drl_map.gbr | 17298 | 5366bcda89ca355b |
| fab/gerbers/P1_M-E03_hall-board-PTH.drl | 497 | 37a527be30ecfc66 |
| fab/gerbers/P1_M-E03_hall-board-job.gbrjob | 2800 | f29ff810b85ab63f |
| fab/gerbers/P1_M-E03_hall-board_pos_kicad.csv | 455 | 6c0080341e574ce6 |

## Commands run

    kicad-cli sch erc --format json --severity-all --exit-code-violations -o reports/erc.json P1_M-E03_hall-board.kicad_sch
    kicad-cli pcb drc --format json --severity-all --schematic-parity --exit-code-violations -o reports/drc.json P1_M-E03_hall-board.kicad_pcb
    kpython /home/user/panhalo/proto/pcb/tools/jlc/seed_fault.py /home/user/panhalo/proto/pcb/_canary_P1_M-E03_hall-board/P1_M-E03_hall-board.kicad_pcb power_track_0p25
    kicad-cli pcb drc --format json --severity-error -o /home/user/panhalo/proto/pcb/hall_board/reports/rules_canary_drc.json /home/user/panhalo/proto/pcb/_canary_P1_M-E03_hall-board/P1_M-E03_hall-board.kicad_pcb
    kpython /home/user/panhalo/proto/pcb/tools/jlc/board_info.py P1_M-E03_hall-board.kicad_pcb /home/user/panhalo/proto/pcb/hall_board/reports/board_info.json
    kicad-cli pcb export gerbers -o fab/gerbers/ --layers F.Cu,B.Cu,F.Paste,B.Paste,F.Silkscreen,B.Silkscreen,F.Mask,B.Mask,Edge.Cuts --subtract-soldermask --no-x2 --no-netlist --use-drill-file-origin --precision 6 P1_M-E03_hall-board.kicad_pcb
    kicad-cli pcb export drill -o fab/gerbers/ --format excellon --drill-origin plot --excellon-units mm --excellon-zeros-format decimal --excellon-oval-format alternate --excellon-separate-th --generate-map --map-format gerberx2 P1_M-E03_hall-board.kicad_pcb
    kpython -I -W ignore /home/user/panhalo/proto/pcb/tools/jlc/check_gerbers.py fab/gerbers reports/board_info.json /home/user/panhalo/proto/pcb/tools/jlc/jlc_rules.json 2 reports/gerber_check.json
    kicad-cli sch export bom -o fab/P1_M-E03_hall-board_bom_full.csv --fields Value,Reference,Footprint,LCSC,${QUANTITY},MPN,Manufacturer,JLC_Tier,LCSC_Status,JLC_Assemble,JLC_Rotation --labels Value,Reference,Footprint,LCSC,Qty,MPN,Manufacturer,JLC_Tier,LCSC_Status,JLC_Assemble,JLC_Rotation --group-by Value,Footprint,LCSC,JLC_Assemble --ref-range-delimiter  --exclude-dnp P1_M-E03_hall-board.kicad_sch
    kicad-cli pcb export pos -o fab/gerbers/P1_M-E03_hall-board_pos_kicad.csv --format csv --units mm --side both --use-drill-file-origin --exclude-dnp P1_M-E03_hall-board.kicad_pcb
    kicad-cli pcb export step --force --subst-models --no-dnp --drill-origin -o /home/user/panhalo/proto/pcb/hall_board/fab/P1_M-E03_hall-board.step P1_M-E03_hall-board.kicad_pcb
    python3 /home/user/panhalo/proto/pcb/tools/jlc/check_step.py /home/user/panhalo/proto/pcb/hall_board/fab/P1_M-E03_hall-board.step reports/board_info.json reports/step_check.json
    kicad-cli pcb export svg -o fab/plots/P1_M-E03_hall-board_top.svg --layers F.Cu,F.Paste,F.Silkscreen,F.Mask,Edge.Cuts --mode-single --page-size-mode 2 --exclude-drawing-sheet P1_M-E03_hall-board.kicad_pcb
    kicad-cli pcb export svg -o fab/plots/P1_M-E03_hall-board_bottom.svg --layers B.Cu,B.Silkscreen,B.Mask,Edge.Cuts --mode-single --page-size-mode 2 --mirror --exclude-drawing-sheet P1_M-E03_hall-board.kicad_pcb
    kicad-cli pcb export pdf -o fab/plots/P1_M-E03_hall-board_board_fab.pdf --layers F.Fab,F.Silkscreen,Edge.Cuts P1_M-E03_hall-board.kicad_pcb
    kicad-cli sch export pdf -o fab/plots/P1_M-E03_hall-board_schematic.pdf P1_M-E03_hall-board.kicad_sch
    k9root gerbv --export=png --dpi=400 --border=2 --background=#202020 --output=fab/plots/P1_M-E03_hall-board_gerber_top.png --foreground=#c0c0c0 fab/gerbers/P1_M-E03_hall-board-Edge_Cuts.gm1 --foreground=#ffffff fab/gerbers/P1_M-E03_hall-board-F_Silkscreen.gto --foreground=#d4a017 fab/gerbers/P1_M-E03_hall-board-F_Cu.gtl --foreground=#000000 fab/gerbers/P1_M-E03_hall-board-PTH.drl fab/gerbers/P1_M-E03_hall-board-NPTH.drl
    k9root gerbv --export=png --dpi=400 --border=2 --background=#202020 --output=fab/plots/P1_M-E03_hall-board_gerber_bottom_seen_from_top.png --foreground=#c0c0c0 fab/gerbers/P1_M-E03_hall-board-Edge_Cuts.gm1 --foreground=#ffffff fab/gerbers/P1_M-E03_hall-board-B_Silkscreen.gbo --foreground=#d4a017 fab/gerbers/P1_M-E03_hall-board-B_Cu.gbl --foreground=#000000 fab/gerbers/P1_M-E03_hall-board-PTH.drl fab/gerbers/P1_M-E03_hall-board-NPTH.drl
