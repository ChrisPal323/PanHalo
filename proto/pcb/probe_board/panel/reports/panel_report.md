# P1_M-E04_probe-board_panel: panel release report

{'PASS': 20, 'WARN': 1, 'FAIL': 0}

| Group | Check | Status | Detail |
|---|---|---|---|
| rules | panel rule file equals tools/jlc/jlcpcb_2layer.kicad_dru | PASS | identical |
| panel | DRC with the JLC rules (errors and warnings) | PASS | 0 findings |
| panel | DRC: every connection routed | PASS | 0 unconnected |
| panel | drill/place origin at the panel's bottom-left corner | PASS | panel 35.9997 x 51.9996 mm |
| gerbers | gerber files present | PASS | missing: none; unexpected: none |
| gerbers | outline size and origin | PASS | Gerber outline 36.000 x 52.000 mm from (0.000, 0.000); board file 36.000 x 52.000 mm from (0, 0) |
| gerbers | top copper: copper to board edge | PASS | closest copper 2.000 mm from the edge (rule 0.3 mm; note: a box test, exact for rectangular boards) |
| gerbers | top copper: thinnest drawn line | PASS | line widths used: [0.15] mm (rule min 0.15 mm) |
| gerbers | bottom copper: copper to board edge | PASS | closest copper 2.000 mm from the edge (rule 0.3 mm; note: a box test, exact for rectangular boards) |
| gerbers | bottom copper: thinnest drawn line | PASS | line widths used: [0.15] mm (rule min 0.15 mm) |
| gerbers | top paste layer matches SMD parts | PASS | 24 paste openings; 11 SMD parts on top |
| gerbers | drill files present | PASS | P1_M-E04_probe-board_panel-NPTH.drl, P1_M-E04_probe-board_panel-PTH.drl |
| gerbers | hole count equals the board's | PASS | 60 holes in the drill files, 60 in the board file (8 plated, 52 plain) |
| gerbers | every board hole is in the drill files at the same place, size and plating | PASS | unmatched: none |
| gerbers | drill sizes within the rules | PASS | sizes [0.3, 0.5, 1.152] mm; smallest plated 0.3, smallest plain 0.5; rules: plated >= 0.3, plain >= 0.5, all <= 6.3 |
| gerbers | every hole inside the outline | PASS | 0 outside |
| gerbers | zip for upload | PASS | P1_M-E04_probe-board_panel_gerbers.zip: 11 files |
| panel | mouse-bite holes 0.5 mm, centred 0.25 mm inside a board's edge | PASS | 48 holes; wrong: none |
| cpl | panel placement = the single board's, 4 times, shifted by each board's place | PASS | 8 placements, 4 boards, rotations equal |
| bom | panel BOM: the single board's part numbers | PASS | 2 lines, 8 parts: C333993 x4; C177225 x4 |
| bom | LCSC numbers checked against jlcpcb.com/parts | WARN | none verified yet (as the single board's) |

## Files to upload (SHA-256)

- `P1_M-E04_probe-board_panel_bom_jlc.csv` 83fd260d7677090f5c6084203b9337dc409bf82c20de098540838a3baa0c8eb4
- `P1_M-E04_probe-board_panel_cpl_jlc.csv` 2175f3e1b5e1582de9ead79ff2e0c75fb71b4ceffee841d5628dcdab832288fb
- `P1_M-E04_probe-board_panel_gerbers.zip` eb5749fc9b902280908de5bd531c5de674553fa66effd9711224b1c22b71d611
