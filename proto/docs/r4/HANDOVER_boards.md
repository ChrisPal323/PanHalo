# Hand-over: work package "circuit boards in the model" (M-boards model, round r4)

30 November 2026. Brief 10.20. No separate definition and no first-round review exist for this package.

## Corrections after the independent check (`boards_check.md`), 30 November, F-boards

| # | Finding (severity) | What was done | Evidence |
|---|---|---|---|
| 1 | No white print, no exposed gold pads (BLOCKER) | **Gold: done.** `board_artwork.py` reads the released solder-mask gerbers (a small RS-274X reader; needs shapely only to regenerate) and writes the openings in the CAD frame to `proto/pcb/for_cad/*_r4_artwork.json`. Every opening that holds no pad of a placed part is inlaid 0.035 deep in gold: head board 62 top + 20 underside openings (74 gold solids; 8 are rings round holes), fan board 48 + 39 (plus the ring and hole pads as before; 94 gold solids). One boolean per board: build time +4 s. **Print: not drawn, lead to rule** (amend 10.20 item 1). Measured: the print as solids (505 + 308 polygons, 9600 + 6300 vertices) made the head board's STEP alone 145 MB and took 90 s of booleans per build. Its polygons are kept in the artwork files for a later decision. | BRD-31 (every opening: centre on gold or a ring round a hole, 0 lost), BRD-34 (all 486 / 312 KiCad pads fall on an opening: the frame is right), `boards_fix1_*.png` |
| 2 | Height rows against the wrong limit; L1 touches the cap (MAJOR) | The fixed 2.7 mm rows are gone. BRD-H-E1 now tests the outline note's contract (1.10 at the parts' **largest** heights; SW1 1.50 and L1 1.20 are the stated exceptions). New rows BRD-60: clearance of every top-face part 0.9 tall or more and every LED, at its largest height, to the head parts above (BRepExtrema), 0.2 or more. BRD-52: contacts only with the parts the board rests on. The heights table for the head is in INTERFACES.md "Round r4: circuit boards" and PARTS_PUCK.md. | Against the r3 head: **22 BRD-60 rows fail (OPEN, head package)**: L1 0.000 to the cap; Q10, Q13 0.10, Q1 0.15, Q8 0.165; the 18 LEDs 0.10 to the light arcs. `boards_fix2_L1_section.png` |
| 3 | 11 transistors turned 180 degrees, fan U3 90 degrees (MINOR) | The turn of every drawn part is now chosen from the four quarter turns of the placement rotation by where its leads land on the footprint's pads in the released KiCad board file (`board_artwork.kicad_footprints`); the guess from the released body's aspect is gone. | The checker's `v_boards_pins3.py`: error 0 for all 11; BRD-22 (worst mean lead-to-pad miss 0.31 fan U3, 0.27 head D20), BRD-23 (lone lead on pad 3's side, 0 wrong of 8 + 3). `v_boards_pins.py` now flags E2 Q1-Q3 "LEADS TURNED 90": a false flag, its test compares pad spans of 1.90 and 1.88 mm (0.02 apart) for SOT-23; the lone-lead test is the decisive one. `boards_fix3_*.png` |
| 4 | USB-C drawn 0.30 wider each side (MINOR) | Shell stakes moved inside the shell's plan outline (x 4.0 to 4.4 each side, 0.3 high; the shell's rounded lower corner clears them by 0.2). Stake positions UNCONFIRMED (GCT drawing not read here). | BRD-24: box x -4.47..4.47, y 30.60..37.95 = outline note (0.00); `boards_fix4_usb_J4.png` |
| 5 | Mated plugs and wire ends; the check hid them (MINOR) | Vertical PicoBlade J5: plug cavity centred, 3.8 x 11.5 (plug section + 0.05 a side), 3.0 deep. The check now tests mated pairs per sub-part (BRD-51) instead of excluding them. | **OPEN (harness, puck package): BRD-51-E1 fails**: the r3 head-cable plug sits 0.20 off centre in x (0.57 mm3 into J5's wall) and the J3 supply-wire ends miss the entries (0.35 + 0.55 mm3). Fan board: 0. `boards_fix5_J5_section.png` |
| 6 | Weak or dead check code (MINOR) | BRD-12 compares the drawn underside area (gold filled back in) with the released board face (equal to 0.00 mm2); BRD-20 compares the four side faces of every box (worst 0.05), not centres; BRD-21 dead lines deleted. | rows BRD-12, -20, -21 |
| 7 | Nominal heights where clearances need the maximum (MINOR) | `board_models.H_MAX` (package drawing maxima; estimates marked) used by BRD-H and BRD-60; table column "Max" in `R4_board_models.md`. | rows BRD-H-*, BRD-60 |
| 8 | Single-part board STEPs without colours (MAJOR, integration) | `export.py` now writes a part with sub-shapes (the boards) as its coloured sub-assembly, one named child per placed part, the same node as in the assembly STEP. | not run on the whole puck here (it rewrites other packages' uncommitted out/ files); the same writer made the r4 board STEPs below, read back clean |
| 9 | Secondary colours are sub-shape colours (MINOR, UNCONFIRMED) | Not changed. The founder opens `P1_M-E01_head-board_r4.step` once and looks for amber and red LED lenses and gold pads; if the viewer shows one colour per part, each coloured piece becomes its own child (export.part_node). | - |

**Final numbers (30 Nov, 18:40 UTC).** `python3 r4_checks_boards.py`: 246 rows, 221 ok, **25 FAILED, all interface rows against the
r3 neighbours** (22 BRD-60 head clearances, BRD-52-E1 = the L1 contact, BRD-51-E1 = harness plug and wires); every row of the
boards' own geometry passes (`--quick`: 209 rows, 0 FAILED). STEP round trip `boards`: 3 parts, 0 FAILED (M-E01 530 solids,
6031.69 mm3; M-E02 344 solids, 4068.83 mm3; BP-54 6). r4 board STEPs: head 13.18 MB, 530 / 530 solids valid, 122 named parts,
17 colours; fan 9.52 MB, 344 / 344 valid, 60 parts, 10 colours; 0 problems in the read-back (names, colours, volumes). Masses
fixed 14.0 / 11.1 g. Board z ranges unchanged: head 46.20 to 53.40, fan 29.00 to 36.10; `python3 params.py`: height nominal
127.60 (the boards add nothing). Head board volume -51.9 mm3: the J5 plug cavity (larger) and the USB stakes (smaller).

**For the lead to rule:** (a) amend brief 10.20 item 1: white print not drawn (file size), gold drawn where it shows;
(b) the head package must design the cap / light ring / button over the heights table (L1 1.20 at x -10.5, y 22.7 is in contact
with the r3 cap today); (c) the harness owner centres the J5 plug and puts the J3 wire ends on the entry axes.

New or changed files: `proto/cad/p1/board_artwork.py` (new), `board_models.py`, `r4_checks_boards.py`, `export.py`,
`review/boards_pictures.py` (`python3 review/boards_pictures.py fixes`), `proto/pcb/for_cad/*_r4_artwork.json` (new),
`*_r4.step` (rewritten), `R4_board_models.md` (regenerated: `python3 board_models.py table`), PARTS_PUCK.md, INTERFACES.md.
Boards are bought assembled from JLCPCB: no order-sheet row or drawing changes (order.py points to `proto/pcb/`).

## The model as first delivered (M-boards, before the check)
### What changed

| Part | r3 | r4 |
|---|---|---|
| M-E01 head board | the released STEP as one lump, one colour; the unplaced parts (buzzer BZ1, PH socket J1, accelerometer U6, U7, D21, F1, Q9, RT1 and 10 passives) shown | the board body (released outline extruded to the real 1.0 mm, z 50.9 to 51.9) and its **121 placed parts**, each drawn in CadQuery in true colours and named, e.g. `E1-U1 ESP32-C3-MINI-1-H4X`; unplaced parts not shown |
| M-E02 fan board | the same, one lump, one colour; J6, U5, U6, RT1 and 18 passives shown | board body (z 30.6 to 31.6, green mask) with the bare ENIG ring underneath (r 4.0 to 14.5) and the 3 hole pads on both faces (dia 6.2), and its **59 placed parts** in true colours |
| BP-54 fan-board plugs | unchanged | unchanged |

No part is new or deleted. Masses stay fixed: 14.0 g and 11.1 g. Outlines, holes, positions and heights do not change (brief 10.20 item 3).
Whole-board z ranges: head 46.20 to 53.40 (r3 45.31 to 53.40: the lower end was the unplaced J1), fan 29.00 to 36.10 (as r3).

What the released STEPs had (read with the XCAF reader): every placed part has a body at its place, except four placeholder
boxes on the fan board (J1 WAGO 2060-453, U1 MCF8316A, U2 TPS61088, U3 TPS2596, all named `*_envelope`). The colours were the
board program's defaults (grey passives, green board). All bodies are now drawn from the package sizes in
`proto/docs/r4/R4_board_models.md` (one row per part: package, body size, height, colours, source, state in the released STEP).
The released bodies are only used as a check: drawn centre within 0.22 mm in plan of the released body
(rows BRD-20/21; largest height difference +0.24 mm on the head board, -0.10 mm on the fan board). The LEDs are drawn 1.1 mm tall (R8 item 6: datasheet height UNCONFIRMED, allow 1.1; params `led` says 0.8).

### Files

- `proto/cad/p1/board_models.py` (new): package bodies, colours, reading the CPL / BOM / released STEP, `write_r4_steps()`.
  `python3 board_models.py` lists the parts; `python3 board_models.py step` writes and reads back the two r4 board STEPs.
- `proto/cad/p1/boards.py`: `head_board()` and `fan_board()` build their Part from board_models (Part.subs); `fan_board_gold()`.
  The r3 envelope functions stay (used only if a released STEP is missing).
- `proto/cad/p1/lib.py`: `Part.subs` (optional list of dict(name, shape, colour, pieces=[(solid, rgba)])).
- `proto/cad/p1/export.py`: a part with subs is written as a sub-assembly (`part_node()`): one child per placed part, its main
  colour on the child, other colours as coloured sub-shapes; the XCAF read-back compares each child's name, colour, volume and group.
- `proto/cad/p1/renders_simple.py`: `part_items(p)` / `parts_items(parts)` draw the pieces in their colours (used by main and closeups).
- `proto/pcb/for_cad/P1_M-E01_head-board_r4.step` (8.3 MB, 456 solids) and `P1_M-E02_fan-board_r4.step` (4.8 MB, 257 solids),
  in the lid's CAD frame. Released board files, KiCad files and fabrication outputs are untouched.
- `proto/cad/p1/r4_checks_boards.py` (new), `proto/cad/p1/review/boards_pictures.py` (new), pictures `review/r4_png/boards_*.png`.
- `proto/docs/r4/R4_board_models.md` (the table).

### Checks (python3 r4_checks_boards.py): 204 rows, 0 FAILED

- BRD-01/02/03: 121 and 59 parts drawn = placement files; 0 unplaced parts shown (18 and 22 left out); 0 placed parts without a body.
- BRD-10/11/12: board bodies at z 50.900 to 51.900 and 30.600 to 31.600; outline 74.60 x 74.60 and 49.84 x 50.00; holes, slots, notches kept.
- BRD-H-*: every part's height against its face limit: head top face 2.7 (tallest SW1 1.50), fan top face 4.5 (WAGO 4.50, L1 2.80),
  fan underside 3.4 (C17/C21 1.60) and all underside parts on r 15.5 to 24.3; head underside over the pack (|y| < 21.9): RT2, TH1 0.35 (limit 0.45).
- BRD-20/21: drawn vs released bodies: centre offset 0.22 / 0.00 mm, height difference +0.24 / -0.10 mm (limit 0.5 / 0.35).
- BRD-30..33: masks black / green; 7 gold pieces on the fan board; LED lenses 12 white, 3 amber, 3 red as in the BOM; no part left grey.
- BRD-40..42: every solid valid (456 and 257); masses 14.0 / 11.1 g; z ranges inside r3.
- BRD-50: 0 overlaps with puck_head, puck_fan, puck_top, harness as they stood at 18:40 UTC (mated plugs and wire ends excluded as in checks.py).
- STEP round trip `python3 review/r4_tools.py roundtrip boards`: 3 parts, 0 FAILED. r4 board STEPs read back: every solid valid,
  122 and 60 named parts, each colour and volume as written, all 16 and 10 colours present in the file.

### Pictures (looked at)

`boards_before_head_top`, `boards_before_head_under`, `boards_before_fan_top` (r3, one colour, unplaced parts shown);
`boards_after_head_top`, `_top_close`, `_under`, `_usb_close`, `boards_after_fan_top`, `_under` (r4); `boards_head_cap_removed`
(the head with cap and USB cover hidden, as the founder would see it). The fan board underside shows small dark dots inside r 4.0:
vias of the released board solid (correct).

### Where the model differs from the brief and why

1. White print (silkscreen) is not drawn: text on the mask would add thousands of faces for little; the mask, pads and parts are true.
2. Gold pads are drawn only where they show: the fan board's bare ring and hole pads. The head board's pads are under its parts.
3. Bodies are simple package boxes with leads / terminations, not the makers' detailed models; sizes from standard package
   drawings (several "recalled": UNCONFIRMED, listed in the table). Colours UNCONFIRMED: fuse body, NTC body, WAGO buttons.

### Changes needed in shared files (for the integration engineer)

- `review/r4_tools.py`: `items()` and `section_items()` should use `renders_simple.part_items(p)` so that the boards show their colours in
  every package's pictures (today they show one colour per part there). For a section, intersect each piece.
- `part_style.py`: the rows of M-E01 and M-E02 remain the parts' summary colours (used only where a part has no subs); no change needed.
- `revision.py`: M-E01 and M-E02 changed in r4 (true-colour models, unplaced parts removed).
- `checks.py`: no row changes on purpose. The r3 STEP lump is no longer used, so the pairs "M-E02 / BP-54 fan-board plugs"
  (headers reaching past the mouth line) may now be clear; keep the allowance until the full check run shows it.
- `export.py` single-part STEPs (`out/step/`) of M-E01 / M-E02 are written without colours as before; the coloured board files are
  `proto/pcb/for_cad/*_r4.step`. If the order package should carry those instead, copy them at integration.

### Not done

- The full `checks.py` run and the whole-assembly export with the boards as sub-assemblies (only `export.py --only puck` was run, see STATUS).
