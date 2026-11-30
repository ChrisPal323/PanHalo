# Hand-over: work package "circuit boards in the model" (M-boards model, round r4)

30 November 2026. Brief 10.20. No separate definition and no first-round review exist for this package.

## What changed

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

## Files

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

## Checks (python3 r4_checks_boards.py): 204 rows, 0 FAILED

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

## Pictures (looked at)

`boards_before_head_top`, `boards_before_head_under`, `boards_before_fan_top` (r3, one colour, unplaced parts shown);
`boards_after_head_top`, `_top_close`, `_under`, `_usb_close`, `boards_after_fan_top`, `_under` (r4); `boards_head_cap_removed`
(the head with cap and USB cover hidden, as the founder would see it). The fan board underside shows small dark dots inside r 4.0:
vias of the released board solid (correct).

## Where the model differs from the brief and why

1. White print (silkscreen) is not drawn: text on the mask would add thousands of faces for little; the mask, pads and parts are true.
2. Gold pads are drawn only where they show: the fan board's bare ring and hole pads. The head board's pads are under its parts.
3. Bodies are simple package boxes with leads / terminations, not the makers' detailed models; sizes from standard package
   drawings (several "recalled": UNCONFIRMED, listed in the table). Colours UNCONFIRMED: fuse body, NTC body, WAGO buttons.

## Changes needed in shared files (for the integration engineer)

- `review/r4_tools.py`: `items()` and `section_items()` should use `renders_simple.part_items(p)` so that the boards show their colours in
  every package's pictures (today they show one colour per part there). For a section, intersect each piece.
- `part_style.py`: the rows of M-E01 and M-E02 remain the parts' summary colours (used only where a part has no subs); no change needed.
- `revision.py`: M-E01 and M-E02 changed in r4 (true-colour models, unplaced parts removed).
- `checks.py`: no row changes on purpose. The r3 STEP lump is no longer used, so the pairs "M-E02 / BP-54 fan-board plugs"
  (headers reaching past the mouth line) may now be clear; keep the allowance until the full check run shows it.
- `export.py` single-part STEPs (`out/step/`) of M-E01 / M-E02 are written without colours as before; the coloured board files are
  `proto/pcb/for_cad/*_r4.step`. If the order package should carry those instead, copy them at integration.

## Not done

- The full `checks.py` run and the whole-assembly export with the boards as sub-assemblies (only `export.py --only puck` was run, see STATUS).
