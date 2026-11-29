# P1_M-E03_hall-board_panel: panel release report

{'PASS': 20, 'WARN': 1, 'FAIL': 0}

| Group | Check | Status | Detail |
|---|---|---|---|
| rules | panel rule file equals tools/jlc/jlcpcb_2layer.kicad_dru | PASS | identical |
| panel | DRC with the JLC rules (errors and warnings) | PASS | 0 findings |
| panel | DRC: every connection routed | PASS | 0 unconnected |
| panel | drill/place origin at the panel's bottom-left corner | PASS | panel 39.9997 x 53.9996 mm |
| gerbers | gerber files present | PASS | missing: none; unexpected: none |
| gerbers | outline size and origin | PASS | Gerber outline 40.000 x 54.000 mm from (0.000, 0.000); board file 40.000 x 54.000 mm from (0, 0) |
| gerbers | top copper: copper to board edge | PASS | closest copper 2.000 mm from the edge (rule 0.3 mm; note: a box test, exact for rectangular boards) |
| gerbers | top copper: thinnest drawn line | PASS | line widths used: [0.2, 0.3] mm (rule min 0.15 mm) |
| gerbers | bottom copper: copper to board edge | PASS | closest copper 2.000 mm from the edge (rule 0.3 mm; note: a box test, exact for rectangular boards) |
| gerbers | bottom copper: thinnest drawn line | PASS | line widths used: [0.2] mm (rule min 0.15 mm) |
| gerbers | top paste layer matches SMD parts | PASS | 60 paste openings; 18 SMD parts on top |
| gerbers | drill files present | PASS | P1_M-E03_hall-board_panel-NPTH.drl, P1_M-E03_hall-board_panel-PTH.drl |
| gerbers | hole count equals the board's | PASS | 88 holes in the drill files, 88 in the board file (48 plated, 40 plain) |
| gerbers | every board hole is in the drill files at the same place, size and plating | PASS | unmatched: none |
| gerbers | drill sizes within the rules | PASS | sizes [0.3, 0.5, 1.152] mm; smallest plated 0.3, smallest plain 0.5; rules: plated >= 0.3, plain >= 0.5, all <= 6.3 |
| gerbers | every hole inside the outline | PASS | 0 outside |
| gerbers | zip for upload | PASS | P1_M-E03_hall-board_panel_gerbers.zip: 11 files |
| panel | mouse-bite holes 0.5 mm, centred 0.25 mm inside a board's edge | PASS | 36 holes; wrong: none |
| cpl | panel placement = the single board's, 3 times, shifted by each board's place | PASS | 15 placements, 3 boards, rotations equal |
| bom | panel BOM: the single board's part numbers | PASS | 5 lines, 15 parts: C1525 x3; C333993 x3; C392176 x3; C177225 x3; C5220594 x3 |
| bom | LCSC numbers checked against jlcpcb.com/parts | WARN | none verified yet (as the single board's) |

## Files to upload (SHA-256)

- `P1_M-E03_hall-board_panel_bom_jlc.csv` c901b4e64942c63830f820046605baec78cf75d2ed154b7af767efe186a3d49e
- `P1_M-E03_hall-board_panel_cpl_jlc.csv` 6555cabbb985b5f82b7db39590c02ff20e4e2814be8877e0e526b7946995b7d6
- `P1_M-E03_hall-board_panel_gerbers.zip` 0b81e18e75c0f518fcbcc78f2a1fda31d0ce32a6930d69015a0c301988688957
