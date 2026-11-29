# Fabrication report: hall_board

Made by tools/jlc/jlc_fab.py on 2026-11-27T23:20:44+00:00 with KiCad 9.0.8.

**Verdict: PASS with items for a person to check.** 40 passed, 2 for a person to check, 0 failed, 2 for information.

| Group | Check | Result | Detail |
|---|---|---|---|
| rules | rules file parses | PASS | 11 rules |
| rules | rules file matches tools/jlc/jlcpcb_2layer.kicad_dru | PASS | missing: none; changed: none; project-only rules: none |
| rules | board-setup minimums not looser than jlc_rules.json | PASS | all at or above |
| schematic | ERC (errors and warnings) | PASS | 0 findings |
| board | DRC (errors and warnings) | PASS | 0 findings |
| board | DRC: every connection routed | PASS | 0 unconnected |
| board | DRC: board matches schematic | PASS | 0 differences |
| rules | rules canary: DRC applies the custom JLC rules | PASS | seeded fault (track on /HALL_VCC narrowed to 0.25 mm) was caught |
| board | copper layers | PASS | 2 in the board, 2 expected |
| board | drill/place origin at the outline's bottom-left corner | PASS | origin (100.0, 112.0); outline left 100.0, bottom 112.0; board 24.0 x 12.0 mm |
| board | copper pours filled | PASS | 2 pours, 0 unfilled |
| gerbers | gerber files present | PASS | missing: none; unexpected: none |
| gerbers | outline size and origin | PASS | Gerber outline 24.000 x 12.000 mm from (0.000, 0.000); board file 24.000 x 12.000 mm from (0, 0) |
| gerbers | top copper: copper to board edge | PASS | closest copper 0.300 mm from the edge (rule 0.3 mm; note: a box test, exact for rectangular boards) |
| gerbers | top copper: thinnest drawn line | PASS | line widths used: [0.3] mm (rule min 0.15 mm) |
| gerbers | bottom copper: copper to board edge | PASS | closest copper 0.300 mm from the edge (rule 0.3 mm; note: a box test, exact for rectangular boards) |
| gerbers | bottom copper: thinnest drawn line | PASS | line widths used: [] mm (rule min 0.15 mm) |
| gerbers | top paste layer matches SMD parts | PASS | 12 paste openings; 3 SMD parts on top |
| gerbers | drill files present | PASS | hall_board-NPTH.drl, hall_board-PTH.drl |
| gerbers | hole count equals the board's | PASS | 6 holes in the drill files, 6 in the board file (5 plated, 1 plain) |
| gerbers | every board hole is in the drill files at the same place, size and plating | PASS | unmatched: none |
| gerbers | drill sizes within the rules | PASS | sizes [0.3, 3.2] mm; smallest plated 0.3, smallest plain 3.2; rules: plated >= 0.3, plain >= 0.5, all <= 6.3 |
| gerbers | every hole inside the outline | PASS | 0 outside |
| gerbers | zip for upload | PASS | hall_board_gerbers.zip: hall_board-B_Cu.gbl, hall_board-B_Mask.gbs, hall_board-B_Paste.gbp, hall_board-B_Silkscreen.gbo, hall_board-Edge_Cuts.gm1, hall_board-F_Cu.gtl, hall_board-F_Mask.gts, hall_board-F_Paste.gtp, hall_board-F_Silkscreen.gto, hall_board-NPTH.drl, hall_board-PTH.drl |
| bom | every assembled part has an LCSC number | PASS | 3 parts in 3 lines; missing or malformed: none |
| bom | LCSC numbers checked against jlcpcb.com/parts | WARN | 3 not marked verified: C1, J1, U1 (stock, price and the part behind each number must be confirmed on the website) |
| bom | basic vs extended parts | INFO | 1 basic lines, 2 extended or unmarked (JLC charges a set-up fee per extended part type; recalled, about USD 3 each) |
| bom | BOM and board hold the same parts | PASS | only in BOM: none; only on board: none |
| bom | LCSC numbers the same in schematic and board | PASS | all equal (update the board from the schematic if not) |
| cpl | placement file and JLC BOM hold the same parts | PASS | 3 placed; only in BOM: none; only placed: none |
| cpl | every placement inside the board outline | PASS | outside: none (origin at the bottom-left corner, mm, Y up) |
| cpl | all parts on one side | PASS | bottom-side parts: none (JLC's economic assembly places one side; recalled) |
| cpl | through-hole parts in the JLC order | PASS | none: JLC fits these only on its standard assembly service, at extra cost per joint (recalled); otherwise mark JLC_Assemble = no and solder by hand |
| cpl | parts whose footprint origin is not the pad centre | PASS | none. Check each in JLC's placement preview; correct with JLC_Offset |
| cpl | orientation to confirm in JLC's placement preview | WARN | 2 parts with a polarity or pin 1: J1 90, U1 180. JLC's own footprints often differ from KiCad's by 90 or 180 degrees; fix with the JLC_Rotation field, never by hand in the CSV |
| step | every assembled part has a 3D model file | PASS | missing: none |
| step | STEP export without missing-model messages | PASS | 0.08 MB |
| step | STEP imports into CadQuery | PASS | 4 solids, CadQuery 2.8.0 |
| step | one solid or more per part model, plus the board | PASS | 4 solids for 3 part models + 1 board |
| step | box covers the board outline | PASS | STEP box 29.30 x 12.00 x 5.59 mm (x -0.00..29.30, y -0.00..12.00, z 0.00..5.59); board 24.00 x 12.00 mm |
| step | board body size and thickness | PASS | largest solid 24.00 x 12.00 x 0.710 mm, z 0.000..0.710; expected the dielectric, 0.710 mm (KiCad default (no stack-up in the board file)). KiCad's STEP body leaves out copper and mask: the real board is 0.8 mm nominal, so CAD fits must use the full thickness and its tolerance |
| step | board corner at the origin (same frame as the placement file) | PASS | board body from (-0.00, -0.00); expected (0, 0): exported with --drill-origin |
| step | every part's model sits at its placement position | PASS | parts with no model solid over their position: none |
| step | tallest part above the board top | INFO | 4.88 mm above the top face; 0.00 mm below the bottom face (leads, pegs) |

## Files

| File | Bytes | SHA-256 (first 16) |
|---|---|---|
| fab/hall_board.step | 80128 | d9af6a19d5ffaac2 |
| fab/hall_board_bom_full.csv | 769 | d2cad24ddf53e32f |
| fab/hall_board_bom_jlc.csv | 210 | 55c2f64730dec4d1 |
| fab/hall_board_cpl_jlc.csv | 115 | 14ca843b9d1445a9 |
| fab/hall_board_gerbers.zip | 14249 | ca56cad82853a518 |
| fab/plots/hall_board_board_fab.pdf | 8646 | 38e45c2d38e899b5 |
| fab/plots/hall_board_bottom.svg | 14575 | 762479e266d048c9 |
| fab/plots/hall_board_gerber_bottom_seen_from_top.png | 2471 | de981e29a661bcab |
| fab/plots/hall_board_gerber_top.png | 3490 | 694e50ab20529c5e |
| fab/plots/hall_board_schematic.pdf | 83541 | 10824add7b2b5164 |
| fab/plots/hall_board_top.svg | 30424 | ea99e7c203eba55b |
| fab/gerbers/hall_board-B_Cu.gbl | 3560 | b7b225fcf4082ad4 |
| fab/gerbers/hall_board-B_Mask.gbs | 551 | 5f4c5187931a3b11 |
| fab/gerbers/hall_board-B_Paste.gbp | 500 | b1c2f64adf555cc7 |
| fab/gerbers/hall_board-B_Silkscreen.gbo | 9257 | 4a34d0ebc53f0884 |
| fab/gerbers/hall_board-Edge_Cuts.gm1 | 942 | d542b5cf580a8df4 |
| fab/gerbers/hall_board-F_Cu.gtl | 16413 | 641c823967703a05 |
| fab/gerbers/hall_board-F_Mask.gts | 1827 | 856564cda60951bb |
| fab/gerbers/hall_board-F_Paste.gtp | 1853 | 9efbe73722ada074 |
| fab/gerbers/hall_board-F_Silkscreen.gto | 5548 | ebdcae0bb8d2ef88 |
| fab/gerbers/hall_board-NPTH-drl_map.gbr | 18534 | e292dad7f5048723 |
| fab/gerbers/hall_board-NPTH.drl | 357 | fd5d231d94e6efd1 |
| fab/gerbers/hall_board-PTH-drl_map.gbr | 15957 | 2be66b6b9e36de23 |
| fab/gerbers/hall_board-PTH.drl | 383 | fb83543170254039 |
| fab/gerbers/hall_board-job.gbrjob | 2712 | 69821d11502bd48b |
| fab/gerbers/hall_board_pos_kicad.csv | 292 | c68287150950dafb |

## Commands run

    kicad-cli sch erc --format json --severity-all --exit-code-violations -o reports/erc.json hall_board.kicad_sch
    kicad-cli pcb drc --format json --severity-all --schematic-parity --exit-code-violations -o reports/drc.json hall_board.kicad_pcb
    kpython /home/user/panhalo/proto/pcb/tools/jlc/seed_fault.py /home/user/panhalo/proto/pcb/_canary_hall_board/hall_board.kicad_pcb power_track_0p25
    kicad-cli pcb drc --format json --severity-error -o /home/user/panhalo/proto/pcb/hall_board/reports/rules_canary_drc.json /home/user/panhalo/proto/pcb/_canary_hall_board/hall_board.kicad_pcb
    kpython /home/user/panhalo/proto/pcb/tools/jlc/board_info.py hall_board.kicad_pcb /home/user/panhalo/proto/pcb/hall_board/reports/board_info.json
    kicad-cli pcb export gerbers -o fab/gerbers/ --layers F.Cu,B.Cu,F.Paste,B.Paste,F.Silkscreen,B.Silkscreen,F.Mask,B.Mask,Edge.Cuts --subtract-soldermask --no-x2 --no-netlist --use-drill-file-origin --precision 6 hall_board.kicad_pcb
    kicad-cli pcb export drill -o fab/gerbers/ --format excellon --drill-origin plot --excellon-units mm --excellon-zeros-format decimal --excellon-oval-format alternate --excellon-separate-th --generate-map --map-format gerberx2 hall_board.kicad_pcb
    kpython -I -W ignore /home/user/panhalo/proto/pcb/tools/jlc/check_gerbers.py fab/gerbers reports/board_info.json /home/user/panhalo/proto/pcb/tools/jlc/jlc_rules.json 2 reports/gerber_check.json
    kicad-cli sch export bom -o fab/hall_board_bom_full.csv --fields Value,Reference,Footprint,LCSC,${QUANTITY},MPN,Manufacturer,JLC_Tier,LCSC_Status,JLC_Assemble,JLC_Rotation --labels Value,Reference,Footprint,LCSC,Qty,MPN,Manufacturer,JLC_Tier,LCSC_Status,JLC_Assemble,JLC_Rotation --group-by Value,Footprint,LCSC,JLC_Assemble --ref-range-delimiter  --exclude-dnp hall_board.kicad_sch
    kicad-cli pcb export pos -o fab/gerbers/hall_board_pos_kicad.csv --format csv --units mm --side both --use-drill-file-origin --exclude-dnp hall_board.kicad_pcb
    kicad-cli pcb export step --force --subst-models --no-dnp --drill-origin -o /home/user/panhalo/proto/pcb/hall_board/fab/hall_board.step hall_board.kicad_pcb
    python3 /home/user/panhalo/proto/pcb/tools/jlc/check_step.py /home/user/panhalo/proto/pcb/hall_board/fab/hall_board.step reports/board_info.json reports/step_check.json
    kicad-cli pcb export svg -o fab/plots/hall_board_top.svg --layers F.Cu,F.Paste,F.Silkscreen,F.Mask,Edge.Cuts --mode-single --page-size-mode 2 --exclude-drawing-sheet hall_board.kicad_pcb
    kicad-cli pcb export svg -o fab/plots/hall_board_bottom.svg --layers B.Cu,B.Silkscreen,B.Mask,Edge.Cuts --mode-single --page-size-mode 2 --mirror --exclude-drawing-sheet hall_board.kicad_pcb
    kicad-cli pcb export pdf -o fab/plots/hall_board_board_fab.pdf --layers F.Fab,F.Silkscreen,Edge.Cuts hall_board.kicad_pcb
    kicad-cli sch export pdf -o fab/plots/hall_board_schematic.pdf hall_board.kicad_sch
    k9root gerbv --export=png --dpi=400 --border=2 --background=#202020 --output=fab/plots/hall_board_gerber_top.png --foreground=#c0c0c0 fab/gerbers/hall_board-Edge_Cuts.gm1 --foreground=#ffffff fab/gerbers/hall_board-F_Silkscreen.gto --foreground=#d4a017 fab/gerbers/hall_board-F_Cu.gtl --foreground=#000000 fab/gerbers/hall_board-PTH.drl fab/gerbers/hall_board-NPTH.drl
    k9root gerbv --export=png --dpi=400 --border=2 --background=#202020 --output=fab/plots/hall_board_gerber_bottom_seen_from_top.png --foreground=#c0c0c0 fab/gerbers/hall_board-Edge_Cuts.gm1 --foreground=#ffffff fab/gerbers/hall_board-B_Silkscreen.gbo --foreground=#d4a017 fab/gerbers/hall_board-B_Cu.gbl --foreground=#000000 fab/gerbers/hall_board-PTH.drl fab/gerbers/hall_board-NPTH.drl
