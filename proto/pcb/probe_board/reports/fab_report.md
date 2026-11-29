# Fabrication report: P1_M-E04_probe-board

Made by tools/jlc/jlc_fab.py on 2026-11-28T17:15:41+00:00 with KiCad 9.0.8.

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
| rules | rules canary: DRC applies the custom JLC rules | PASS | seeded fault (free 0.25 mm GND track added (GND net created in the copy: the board has none)) was caught |
| board | copper layers | PASS | 2 in the board, 2 expected |
| board | drill/place origin at the outline's bottom-left corner | PASS | origin (100.0, 104.0); outline left 100.0, bottom 104.0; board 22.0 x 8.0 mm |
| board | copper pours filled | PASS | 0 pours, 0 unfilled |
| gerbers | gerber files present | PASS | missing: none; unexpected: none |
| gerbers | outline size and origin | PASS | Gerber outline 22.000 x 8.000 mm from (0.000, 0.000); board file 22.000 x 8.000 mm from (0, 0) |
| gerbers | top copper: copper to board edge | PASS | closest copper 0.350 mm from the edge (rule 0.3 mm; note: a box test, exact for rectangular boards) |
| gerbers | top copper: thinnest drawn line | PASS | line widths used: [0.15] mm (rule min 0.15 mm) |
| gerbers | bottom copper: copper to board edge | PASS | closest copper 2.100 mm from the edge (rule 0.3 mm; note: a box test, exact for rectangular boards) |
| gerbers | bottom copper: thinnest drawn line | PASS | line widths used: [0.15] mm (rule min 0.15 mm) |
| gerbers | top paste layer matches SMD parts | PASS | 6 paste openings; 2 SMD parts on top |
| gerbers | drill files present | PASS | P1_M-E04_probe-board-NPTH.drl, P1_M-E04_probe-board-PTH.drl |
| gerbers | hole count equals the board's | PASS | 2 holes in the drill files, 2 in the board file (2 plated, 0 plain) |
| gerbers | every board hole is in the drill files at the same place, size and plating | PASS | unmatched: none |
| gerbers | drill sizes within the rules | PASS | sizes [0.3] mm; smallest plated 0.3, smallest plain None; rules: plated >= 0.3, plain >= 0.5, all <= 6.3 |
| gerbers | every hole inside the outline | PASS | 0 outside |
| gerbers | zip for upload | PASS | P1_M-E04_probe-board_gerbers.zip: P1_M-E04_probe-board-B_Cu.gbl, P1_M-E04_probe-board-B_Mask.gbs, P1_M-E04_probe-board-B_Paste.gbp, P1_M-E04_probe-board-B_Silkscreen.gbo, P1_M-E04_probe-board-Edge_Cuts.gm1, P1_M-E04_probe-board-F_Cu.gtl, P1_M-E04_probe-board-F_Mask.gts, P1_M-E04_probe-board-F_Paste.gtp, P1_M-E04_probe-board-F_Silkscreen.gto, P1_M-E04_probe-board-NPTH.drl, P1_M-E04_probe-board-PTH.drl |
| bom | every assembled part has an LCSC number | PASS | 2 parts in 2 lines; missing or malformed: none |
| bom | LCSC numbers checked against jlcpcb.com/parts | WARN | 2 not marked verified: J1, RT1 (stock, price and the part behind each number must be confirmed on the website) |
| bom | basic vs extended parts | INFO | 0 basic lines, 2 extended or unmarked (JLC charges a set-up fee per extended part type; recalled, about USD 3 each) |
| bom | BOM and board hold the same parts | PASS | only in BOM: none; only on board: none |
| bom | LCSC numbers the same in schematic and board | PASS | all equal (update the board from the schematic if not) |
| cpl | placement file and JLC BOM hold the same parts | PASS | 2 placed; only in BOM: none; only placed: none |
| cpl | every placement inside the board outline | PASS | outside: none (origin at the bottom-left corner, mm, Y up) |
| cpl | all parts on one side | PASS | bottom-side parts: none (JLC's economic assembly places one side; recalled) |
| cpl | through-hole parts in the JLC order | PASS | none: JLC fits these only on its standard assembly service, at extra cost per joint (recalled); otherwise mark JLC_Assemble = no and solder by hand |
| cpl | parts whose footprint origin is not the pad centre | WARN | J1: origin (19.40, 4.00), pad centre (18.80, 4.00), used origin. Check each in JLC's placement preview; correct with JLC_Offset |
| cpl | orientation to confirm in JLC's placement preview | WARN | 2 parts with a polarity or pin 1: J1 90, RT1 0. JLC's own footprints often differ from KiCad's by 90 or 180 degrees; fix with the JLC_Rotation field, never by hand in the CSV |
| step | every assembled part has a 3D model file | PASS | missing: none |
| step | STEP export without missing-model messages | PASS | 0.24 MB |
| step | STEP imports into CadQuery | PASS | 3 solids, CadQuery 2.8.0 |
| step | one solid or more per part model, plus the board | PASS | 3 solids for 2 part models + 1 board |
| step | box covers the board outline | PASS | STEP box 22.00 x 8.00 x 4.20 mm (x 0.00..22.00, y -0.00..8.00, z 0.00..4.20); board 22.00 x 8.00 mm |
| step | board body size and thickness | PASS | largest solid 22.00 x 8.00 x 0.710 mm, z 0.000..0.710; expected the dielectric, 0.710 mm (KiCad default (no stack-up in the board file)). KiCad's STEP body leaves out copper and mask: the real board is 0.8 mm nominal, so CAD fits must use the full thickness and its tolerance |
| step | board corner at the origin (same frame as the placement file) | PASS | board body from (0.00, -0.00); expected (0, 0): exported with --drill-origin |
| step | every part's model sits at its placement position | PASS | parts with no model solid over their position: none |
| step | tallest part above the board top | INFO | 3.49 mm above the top face; 0.00 mm below the bottom face (leads, pegs) |

## Files

| File | Bytes | SHA-256 (first 16) |
|---|---|---|
| fab/P1_M-E04_probe-board.step | 244216 | 66adb048f53dcad5 |
| fab/P1_M-E04_probe-board_bom_full.csv | 536 | 64dbb86abc5832df |
| fab/P1_M-E04_probe-board_bom_jlc.csv | 142 | 77fd104812398281 |
| fab/P1_M-E04_probe-board_cpl_jlc.csv | 90 | 8a12fe166d33764f |
| fab/P1_M-E04_probe-board_gerbers.zip | 8495 | f99d53645ccce145 |
| fab/plots/P1_M-E04_probe-board_board_fab.pdf | 8097 | 44b3852b6b2e5e97 |
| fab/plots/P1_M-E04_probe-board_bottom.svg | 10033 | 06ecfba1798eb658 |
| fab/plots/P1_M-E04_probe-board_gerber_bottom_seen_from_top.png | 1642 | 756f9784fdd00499 |
| fab/plots/P1_M-E04_probe-board_gerber_top.png | 2010 | 65bd805069c798a2 |
| fab/plots/P1_M-E04_probe-board_schematic.pdf | 60367 | 4a414663231e97e3 |
| fab/plots/P1_M-E04_probe-board_top.svg | 11761 | b0cb6cdf72e5c025 |
| fab/gerbers/P1_M-E04_probe-board-B_Cu.gbl | 827 | 6653f7c4c320dfd4 |
| fab/gerbers/P1_M-E04_probe-board-B_Mask.gbs | 515 | 1f66a2960f5fa6e1 |
| fab/gerbers/P1_M-E04_probe-board-B_Paste.gbp | 510 | 74b6cb81ee189619 |
| fab/gerbers/P1_M-E04_probe-board-B_Silkscreen.gbo | 7677 | 79b61e14255c7691 |
| fab/gerbers/P1_M-E04_probe-board-Edge_Cuts.gm1 | 1250 | 3ec80adad1a91b4d |
| fab/gerbers/P1_M-E04_probe-board-F_Cu.gtl | 2491 | d729702fc4262f6b |
| fab/gerbers/P1_M-E04_probe-board-F_Mask.gts | 1592 | f92b2d304329843c |
| fab/gerbers/P1_M-E04_probe-board-F_Paste.gtp | 1514 | 52353c51b9880d97 |
| fab/gerbers/P1_M-E04_probe-board-F_Silkscreen.gto | 2800 | a06e9aa8756320da |
| fab/gerbers/P1_M-E04_probe-board-NPTH-drl_map.gbr | 4011 | d451a85aef8c9dd7 |
| fab/gerbers/P1_M-E04_probe-board-NPTH.drl | 283 | 7a08a4682597d8a7 |
| fab/gerbers/P1_M-E04_probe-board-PTH-drl_map.gbr | 15797 | b4f57659083c1ee0 |
| fab/gerbers/P1_M-E04_probe-board-PTH.drl | 353 | e074d7253ec96f16 |
| fab/gerbers/P1_M-E04_probe-board-job.gbrjob | 2753 | be8494740777df04 |
| fab/gerbers/P1_M-E04_probe-board_pos_kicad.csv | 193 | 626a6f66f477f448 |

## Commands run

    kicad-cli sch erc --format json --severity-all --exit-code-violations -o reports/erc.json P1_M-E04_probe-board.kicad_sch
    kicad-cli pcb drc --format json --severity-all --schematic-parity --exit-code-violations -o reports/drc.json P1_M-E04_probe-board.kicad_pcb
    kpython /home/user/panhalo/proto/pcb/tools/jlc/seed_fault.py /home/user/panhalo/proto/pcb/_canary_P1_M-E04_probe-board/P1_M-E04_probe-board.kicad_pcb power_track_0p25
    kicad-cli pcb drc --format json --severity-error -o /home/user/panhalo/proto/pcb/probe_board/reports/rules_canary_drc.json /home/user/panhalo/proto/pcb/_canary_P1_M-E04_probe-board/P1_M-E04_probe-board.kicad_pcb
    kpython /home/user/panhalo/proto/pcb/tools/jlc/board_info.py P1_M-E04_probe-board.kicad_pcb /home/user/panhalo/proto/pcb/probe_board/reports/board_info.json
    kicad-cli pcb export gerbers -o fab/gerbers/ --layers F.Cu,B.Cu,F.Paste,B.Paste,F.Silkscreen,B.Silkscreen,F.Mask,B.Mask,Edge.Cuts --subtract-soldermask --no-x2 --no-netlist --use-drill-file-origin --precision 6 P1_M-E04_probe-board.kicad_pcb
    kicad-cli pcb export drill -o fab/gerbers/ --format excellon --drill-origin plot --excellon-units mm --excellon-zeros-format decimal --excellon-oval-format alternate --excellon-separate-th --generate-map --map-format gerberx2 P1_M-E04_probe-board.kicad_pcb
    kpython -I -W ignore /home/user/panhalo/proto/pcb/tools/jlc/check_gerbers.py fab/gerbers reports/board_info.json /home/user/panhalo/proto/pcb/tools/jlc/jlc_rules.json 2 reports/gerber_check.json
    kicad-cli sch export bom -o fab/P1_M-E04_probe-board_bom_full.csv --fields Value,Reference,Footprint,LCSC,${QUANTITY},MPN,Manufacturer,JLC_Tier,LCSC_Status,JLC_Assemble,JLC_Rotation --labels Value,Reference,Footprint,LCSC,Qty,MPN,Manufacturer,JLC_Tier,LCSC_Status,JLC_Assemble,JLC_Rotation --group-by Value,Footprint,LCSC,JLC_Assemble --ref-range-delimiter  --exclude-dnp P1_M-E04_probe-board.kicad_sch
    kicad-cli pcb export pos -o fab/gerbers/P1_M-E04_probe-board_pos_kicad.csv --format csv --units mm --side both --use-drill-file-origin --exclude-dnp P1_M-E04_probe-board.kicad_pcb
    kicad-cli pcb export step --force --subst-models --no-dnp --drill-origin -o /home/user/panhalo/proto/pcb/probe_board/fab/P1_M-E04_probe-board.step P1_M-E04_probe-board.kicad_pcb
    python3 /home/user/panhalo/proto/pcb/tools/jlc/check_step.py /home/user/panhalo/proto/pcb/probe_board/fab/P1_M-E04_probe-board.step reports/board_info.json reports/step_check.json
    kicad-cli pcb export svg -o fab/plots/P1_M-E04_probe-board_top.svg --layers F.Cu,F.Paste,F.Silkscreen,F.Mask,Edge.Cuts --mode-single --page-size-mode 2 --exclude-drawing-sheet P1_M-E04_probe-board.kicad_pcb
    kicad-cli pcb export svg -o fab/plots/P1_M-E04_probe-board_bottom.svg --layers B.Cu,B.Silkscreen,B.Mask,Edge.Cuts --mode-single --page-size-mode 2 --mirror --exclude-drawing-sheet P1_M-E04_probe-board.kicad_pcb
    kicad-cli pcb export pdf -o fab/plots/P1_M-E04_probe-board_board_fab.pdf --layers F.Fab,F.Silkscreen,Edge.Cuts P1_M-E04_probe-board.kicad_pcb
    kicad-cli sch export pdf -o fab/plots/P1_M-E04_probe-board_schematic.pdf P1_M-E04_probe-board.kicad_sch
    k9root gerbv --export=png --dpi=400 --border=2 --background=#202020 --output=fab/plots/P1_M-E04_probe-board_gerber_top.png --foreground=#c0c0c0 fab/gerbers/P1_M-E04_probe-board-Edge_Cuts.gm1 --foreground=#ffffff fab/gerbers/P1_M-E04_probe-board-F_Silkscreen.gto --foreground=#d4a017 fab/gerbers/P1_M-E04_probe-board-F_Cu.gtl --foreground=#000000 fab/gerbers/P1_M-E04_probe-board-PTH.drl fab/gerbers/P1_M-E04_probe-board-NPTH.drl
    k9root gerbv --export=png --dpi=400 --border=2 --background=#202020 --output=fab/plots/P1_M-E04_probe-board_gerber_bottom_seen_from_top.png --foreground=#c0c0c0 fab/gerbers/P1_M-E04_probe-board-Edge_Cuts.gm1 --foreground=#ffffff fab/gerbers/P1_M-E04_probe-board-B_Silkscreen.gbo --foreground=#d4a017 fab/gerbers/P1_M-E04_probe-board-B_Cu.gbl --foreground=#000000 fab/gerbers/P1_M-E04_probe-board-PTH.drl fab/gerbers/P1_M-E04_probe-board-NPTH.drl
