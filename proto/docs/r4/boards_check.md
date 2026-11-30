# Independent check: work package "circuit boards in the model" (round r4)

30 November 2026. Checker: V-boards (did not design or model this package). Yardsticks: the founder's notes ("the PCB is
not color accurate"; "for PCBs make sure all the models are generated and if they dont have a model look at the drawing
and make it"), brief 10.15 and 10.20 (no separate definition exists for this package), the outline notes in
`proto/pcb/for_cad/`, the KiCad board files and the placement files. Evidence: the built solids, the exported and re-read
STEP files, my own scripts and pictures in `proto/docs/r4/check/boards/`. The modeller's hand-over and check rows were
re-run and tested, not trusted.

My scripts (run from `proto/cad/p1`; results in the `.txt` / `.json` beside each):

| Script | What it measures |
|---|---|
| `v_boards_measure.py` | placement against the CPL file and against the released STEP boxes (all six faces), turn, sizes against my own package table, keep-outs, overlap of every sub-part with every neighbour (mated pairs included), smallest clearances, the r4 board STEPs read back |
| `v_boards_pins.py`, `v_boards_pins3.py` | pad positions read from the KiCad board files (`*.kicad_pcb`) against the drawn leads: lead direction, the lone lead of 3-lead parts, the diode's band |
| `v_boards_mated.py` | where exactly plugs and wire ends meet the drawn sockets and terminals |
| `v_boards_topspace.py` | free height over the head board: clearance of every top-face part of 1.0 mm or more, and of the LEDs, to the parts above |
| `v_boards_pictures.py` | pictures `png/vb_*.png` (all opened and looked at) |

## 1. Founder's notes and rulings: met or not

| Note / ruling | Verdict | Evidence |
|---|---|---|
| Founder: "the PCB is not color accurate" | **partly** | Mask, part bodies and the fan board's gold ring are right (`png/vb_head_top_iso.png`, `vb_fan_under_iso.png`). The white print is not drawn, and no exposed gold pad is drawn on the head board (finding 1). |
| Founder: "all the models are generated; if no model, make it from the drawing" | **met, with turn errors** | 121 + 59 placed parts each have a body; the 4 placeholder boxes of the released fan-board STEP are replaced by drawn packages. But 11 transistors are drawn turned 180 degrees and one chip 90 degrees (finding 3, `png/vb_head_Q5_Q7_pads.png`, `vb_fan_U3_pads.png`). |
| 10.20.1 head board black mask, fan board green | met | read back from the STEP: head mask 0.07 0.07 0.08, fan mask 0.09 0.40 0.19 |
| 10.20.1 white print | **not met** | not drawn (declared in the hand-over). The boards carry 531 + 112 (head) and 244 + 155 (fan) print items (top + bottom, counted in the KiCad files). |
| 10.20.1 gold (ENIG) pads | **partly** | fan board: bare ring r 4.0 to 14.5 and 3 hole pads both faces drawn gold. Not drawn: the pads of unplaced footprints and test points, which stay bare gold on the real boards: head board 38 footprints with 74 pads (19 test points, BZ1, J1, U6, U7 ...), fan board 49 footprints with 92 pads (U5, U6, J6, test points ...). The hand-over's "the head board's pads are under its parts" is not true for these. |
| 10.20.1 part colours (black chips, white / tan connectors, metal shells, white / amber / red LED lenses, grey inductors, brown capacitors, black resistors) | met | every one of the 182 named components has a colour in the read-back file (0 without colour); LED lenses 12 white, 3 amber, 3 red as in the BOM (BRD-32 re-run) |
| 10.20.2 a body for every placed part, at datasheet size | met (sizes); **partly** (turn) | count: 121 / 59 = placement files = SIMPLIFIED_BUILD 2(a). Sizes: within 0.05 of my own package table for every package; heights are nominal, not maximum (finding 7). Turn: finding 3. |
| 10.20.2 unplaced parts not shown | met | none of the 38 + 49 unplaced footprints of the KiCad files is drawn (BRD-02 re-run; own count from the board files) |
| 10.20.3 outlines, holes, heights, positions unchanged; fab files untouched | met | board bodies z 50.900-51.900 and 30.600-31.600; outline 74.60 x 74.60 and 49.84 x 50.00; drawn centres within 0.000 (fan) and 0.30 (head, chips) of the CPL; `git log --since 2026-11-29` on `proto/pcb/head_board`, `fan_board` and the released STEPs: no commit |
| 10.15 height 127.6 nominal | met | `python3 params.py`: nominal 127.60; boards add nothing to the stack (SW1 top 53.400 against 53.395 in r3; the button rests on it at 0.000). Worst case 133.226 is the open P-14 of the head (132.50 with the design glass), not a board matter. |
| 10.15 every exported STEP re-imported, every solid valid | met | round trip `boards`: 3 parts, 0 FAILED (M-E02 257 solids, BP-54 6, M-E01 456; volumes 4068.83, 333.55, 6083.55 mm3 both ways). `P1_M-E01_head-board_r4.step` 8.33 MB, 456 / 456 valid, 122 named parts, 0 duplicate names; `P1_M-E02_fan-board_r4.step` 4.84 MB, 257 / 257 valid, 60 parts. |

## 2. Findings

**1. BLOCKER (breaks the letter of brief 10.20 item 1; the lead may instead amend the ruling): no white print, no exposed gold pads on the head board, none on the fan board's unplaced footprints.**
Evidence: `png/vb_head_top_iso.png` (plain black board), `vb_fan_under_iso.png` (no pads but the ring and hole pads);
counts above from the KiCad files. Bare pads of unplaced footprints are a visible feature of the real boards (head:
74 gold pads, e.g. the buzzer, the PH socket J1 and the accelerometer U6; fan: 92, e.g. the converters U5 / U6).
Fix (est. 1 to 2 h): (a) exposed pads: read each pad of the unplaced footprints and test points (position, size, shape,
side) from the `.kicad_pcb` files (my `v_boards_pins_lib.footprints()` already reads positions; add `(size w h)`) and
inlay them 0.035 deep in gold the way `fan_board_gold()` does (no change of the outside); (b) print: inlay the released
silkscreen gerbers (`fab/gerbers/*Silkscreen*`) 0.015 deep in white (a gerber-to-polygon reader, e.g. a pip package, then
one fused face per side), or, on a machine with KiCad 9, take the board body from
`kicad-cli pcb export step --include-silkscreen --include-soldermask --include-pads` and keep the drawn parts. If the
lead rules the print not worth the file size, write that ruling into the brief (10.20 item 1 amended); the pads are
cheap and should be drawn either way.

**2. MAJOR: the head board's height rows test against the wrong limit, and L1 touches the head cap.**
`r4_checks_boards.py` LIMIT_TOP E1 = 2.7 mm is the height of the cap's TOP SURFACE above the board (z 54.6), not the free
height under the cap (r3: the cap's top plate underside at z 53.1, i.e. 1.2 mm above the board). So the 121 BRD-H-E1
rows would pass a part that cuts through the cap. Measured on the solids (`v_boards_topspace.txt`, r3 head parts):
L1 (1008 inductor, 1.20 tall, at x -10.5, y 22.7) has **0.000 mm** to the cap M-G02 (contact); Q1, Q10, Q13, U3 (1.00)
0.200; Q8 0.265; the 18 LEDs (1.10, height UNCONFIRMED) 0.100 to the light arcs M-G06. The outline note's contract
("nothing over 1.1 mm except SW1") is broken by L1 itself (1.20 in the released STEP and in the model). BRD-50 counts
overlaps only, so contact at 0.000 passes.
Fix: (a) give the head definition / head model a table of the top face's heights (SW1 1.50 at the centre; L1 1.20;
LEDs 1.10 allowance; Q1, Q2, U3, eight SC-70 1.00 nominal, 1.10 max), so the r4 cap's underside clears every one by
0.3 mm or more (est.: underside at z 53.5 over L1, or a 0.4 deep local pocket); (b) in `r4_checks_boards.py` replace the
fixed 2.7 by a clearance row: smallest distance of each top-face part to the head parts above, 0.2 mm or more, measured
with `BRepExtrema_DistShapeShape` (as in my script), and make BRD-50 report the smallest clearance as well as overlaps.

**3. MINOR (true model, hidden in the lid): 11 transistors turned 180 degrees, fan-board U3 turned 90 degrees.**
KiCad pad positions against the drawn leads (`v_boards_pins3.txt`, `v_boards_pins.txt`): the lone lead of every
3-lead part is on the wrong side (error 180 degrees): head board Q4, Q5, Q6, Q7, Q8, Q10, Q12, Q13 (SC-70); fan board Q1,
Q2, Q3 (SOT-23). Fan board U3 (TPS2596, HSOIC-8): pads in two rows along y (pad field 3.81 x 5.56), leads drawn along
x (box 6.00 x 4.90; the released placeholder box 4.90 x 6.00 was right). Pictures `png/vb_head_Q5_Q7_pads.png`,
`vb_fan_U3_pads.png` (red pins = KiCad pad centres). Cause: `board_models.gull()` puts the leads along local y with the
lone lead at +y, KiCad has them along x with pin 3 at +x; the quarter-turn guess from the released body's aspect
(lines 371-376) cannot tell +90 from -90 and is skipped for placeholder parts. The transform KiCad -> CAD itself is
right (E1 J5 pin 1 at 10.44, -31.42 and fan J4 pin 1 at 0.67, -11.20, exactly as the outline notes).
Fix: build `gull()` with the leads along local x and the lone lead at +x (or turn the piece list by -90 degrees before
placing), drop the aspect guess for gull-wing parts, re-run `v_boards_pins3.py` (error 0 for all 11) and
`v_boards_pins.py` (no flag).

**4. MINOR: USB-C J4 drawn 0.30 mm wider each side than its shell at the board face.**
The four "legs" of `usb4105()` stand at x 4.17 to 4.77 (shell half-width 4.47): drawn width 9.54 against the 8.94
shell (released box 8.94). The real shell stakes go down into the board inside the shell's outline (exact positions from
the GCT drawing: UNCONFIRMED here). It matters because brief 10.19 item 4 asks for a shroud 0.2 mm or less from the
shell: the head modeller must design to the shell, not to these legs. Fix: legs inside the shell (x +-4.0 to +-4.4) or as
pins into the board; re-run BRD-20 with all six box faces (my `d_faces_xy` gives 0.435 now).

**5. MINOR: mated plugs and wire ends do not meet the drawn sockets and terminals; the check hides it.**
`r4_checks_boards.py` excludes whole part pairs (MATED). Per sub-part (`v_boards_mated.txt`):
- head J5 (vertical PicoBlade) drawn 4.70 tall (released box) against 4.40 in the outline note: the r3 plug (BP-54
  head cable) sits 0.25 mm inside the socket's solid face outside the drawn cavity (overlap 3.93 mm3, z 46.20 to 46.45,
  the plug's whole 3.7 x 11.4 section; the drawn cavity is 2.8 x 9.4);
- head J3 (WAGO): the two supply-wire ends enter 0.66 mm into the housing beside the entry holes (overlap 0.35 and 0.55
  mm3; wire centres 0.28 and 0.49 mm off the holes in y, 0.55 mm low in z);
- head J2 pack wires and fan J3 wire link stop at the entry face (0.000 mm, not inside); fan J4 / J5 plugs stop at the
  mouth face; the motor leads end 0.30 mm from the fan board's body and nowhere near J1's entries.
Fix: socket cavity to the plug's section; wire ends on the entry-hole axes, pushed in by the WAGO strip length
(about 5 mm, UNCONFIRMED); in the check, allow overlap only inside the cavity / entry holes. (The harness and plug parts
belong to the puck owner; tell the integration engineer.)

**6. MINOR: weak or dead check code.** BRD-12 passes any board with more than 3 faces; BRD-21 assigns the LED's
reference height after the difference is computed (lines 94-97: no effect); BRD-20 compares centres only (a 90 degree
turn of a nearly square part passes; U3 passed). Fix: compare all six box faces; compare the board's face area with the
released board face; delete the dead lines.

**7. MINOR: heights are nominal where a clearance needs the maximum.** SC-70 drawn 1.00 (JEDEC max 1.10); VQFN-16 U2
0.80 (TI RGT max 1.0, est.); SOT-23-8 U4 1.15 (TI DCN max 1.45; underside of the fan board, limit 3.4: no effect);
LEDs 1.10 allowance (datasheet UNCONFIRMED). Fix: keep the drawn bodies, but give the head definition the maximum
heights (finding 2) and mark nominal/maximum in `R4_board_models.md`.

**8. MAJOR for the integration step (not a fault of the model): the board files the founder opens must be the coloured
ones.** `export.py` writes the single-part files `out/step/P1_M-E01_*`, `P1_M-E02_*` without colours (hand-over). The
assembly path is right: I read the modeller's (uncommitted) `out/P1_upper_lid_r3.step`: the boards are groups "M-E01
head board" / "M-E02 fan board" with 186 coloured leaves (black mask, green mask, tan, white, amber, red, metal). Fix:
at integration, export M-E01 / M-E02 single files with `part_node` (or copy `proto/pcb/for_cad/*_r4.step`) into the
order package and `out/step/`; read back and count colours.

**9. MINOR, UNCONFIRMED: secondary colours are sub-shape colours.** Each component carries its main colour; a second
colour (LED lens, terminations, the gold ring) is a coloured sub-shape. OCCT reads them back; whether the founder's
viewer shows them is not checked here. Fix: the founder opens `P1_M-E01_head-board_r4.step` once and looks for amber and
red LED lenses and the fan board's gold ring; if his viewer shows one colour per component, make every coloured piece its
own child.

## 3. Verified as correct (numbers)

- Package checks re-run: `python3 r4_checks_boards.py` 204 rows, 0 FAILED (58 s), same values as the hand-over.
- STEP round trip (own run): 3 parts, 0 FAILED; body count and volume as the model's (above).
- r4 board STEPs read back with the XCAF reader: every solid valid (456, 257), 122 and 60 named parts, no part without
  a colour, no duplicate names, volumes equal to the model's (6083.55, 4068.83 mm3).
- Placement: every drawn body centre against the placement file: fan board 0.000 worst; head board 0.30 or less for
  every part but J5 (0.50: a connector, whose body centre is not the footprint origin; it matches the released box to
  0.00). Against the released STEP boxes, all six faces: 0.30 or less except head J4 (0.435, finding 4) and fan U3
  (0.55, finding 3). Heights above the face: drawn = released within 0.09 for every part (the 0.085 is the released
  file's own face offset).
- The four placeholder boxes of the released fan board (J1, U1, U2, U3) are replaced by drawn packages; U1 (5 x 7 VQFN)
  and U2 (3.5 x 4.5) match their KiCad pad fields in turn.
- Polarity of the one diode: D20's band is on pad 1, the cathode (band at x -11.15, pad 1 at -11.30).
- Connector entries against the outline notes: head J2 wires from +x, J3 from -x (pole 1 at y 24.15 / 28.15), fan J1
  entries -y, J2 / J3 +y; PicoBlade mouths -y; head J5 opens downward. ESP32 module: bare antenna end at x -10.9 to -5.3
  (note: -10.9 to -5.5), can toward the head's floor.
- Keep-outs: fan underside parts all on r 15.5 to 24.3 (BRD-H-E2-ring) and none in the two cable bands; head underside
  over the pack only RT2 and TH1 (0.35; pack 0.49 away).
- No overlap of any board with any non-mated neighbour (puck_head, puck_fan, puck_top, harness, r3 state). Smallest
  clearances: fan board to drum top 1.00, to head base 0.90 (J1), to motor screws 0.35; head board to cap screws 0.20,
  to the closed USB cover 0.03 (J4: the cover's stopper almost touches the socket; head package to keep it in mind).
- Through the USB port with the cover out (r3 head): only the silver shell and black plastic show
  (`png/vb_head_usb_open_angle.png`, `vb_head_usb_open_front.png`); the black mask helps.
- Whole-board z ranges: head 46.20 to 53.40 (r3 45.31 to 53.40, the unplaced J1 gone), fan 29.00 to 36.10 (as r3).
- Masses: fixed 14.0 and 11.1 g kept; my estimate from the drawn volumes (board 4315 / 1845 mm3 of FR-4 at 1.85 g/cm3,
  parts 1769 / 2223 mm3 at 1.6 to 2.5 g/cm3) is 10.8 to 12.4 g and 7.0 to 9.0 g (est.), so the budget is on the safe side.
- Released fabrication files and released STEPs untouched since 29 November (git log).
- Strength, process rules, assembly order: the boards are bought assembled and carry no service load in this package;
  their fixing (posts, screws, inserts) belongs to the head and fan packages. Nothing to recompute here.

Pictures looked at (`proto/docs/r4/check/boards/png/`): `vb_head_top_iso`, `vb_head_top_low`, `vb_head_under_iso`,
`vb_fan_top_iso`, `vb_fan_under_iso`, `vb_head_Q5_Q7_pads`, `vb_fan_U3_pads`, `vb_fan_Q2_pads`,
`vb_head_section_y0`, `vb_head_section_y22p7`, `vb_head_usb_open_front`, `vb_head_usb_open_angle`. No stray bodies, no
slivers, no unplaced part shown; the fan board's dark dots inside r 4.0 are via holes of the released board solid.

## 4. Verdict

**Done after the listed corrections.** The models exist for every placed part, are valid, at their places and in true
body colours, and the STEPs read back clean. Before the package is called done: finding 1 (print and exposed pads, or
the lead's written amendment of 10.20 item 1), finding 2 (the height rows and the heights table handed to the head
definition: L1 touches the r3 cap today), finding 3 (turns), and the check fixes of findings 5 and 6. Finding 8 is for
the integration engineer.
