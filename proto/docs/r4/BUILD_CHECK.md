# BUILD.md check (V-doc check of BUILD.md), 2 December

BUILD.md was read as the founder will use it, top to bottom, and compared with its sources. Corrections were made in
`build/assembly_steps.md` and `build/make_build_md.py` only; BUILD.md was then written by the script (run twice: same
bytes; zip md5 18be7bc5... on both runs). No CAD build was run; `proto/cad/p1` was not touched.

## Counts

- Links: 116 (68 file links, 48 web links). File links missing on disk: 0. Web links: 48, each equal to `exact_url`
  of its line in `proto/order/purchase_list.csv`; price equal to `usd_line_est` on every line (own script).
- Parts to buy: 43 lines, USD 809 (est.). Optional: 5 (1b, 8, 18b, 30, 31). Left out: 29 (black TPU filament).
  809 + 20 (29) + 19 (30) + 5 (8) = 853 = the list's own total. Section 4 shows 809: equal.
- Custom parts: 32 rows (13 machined, 14 printed, 2 sheet, 2 boards, 1 glass dome) + 14 jig rows = 46 = the 34 parts
  and 10 tools of `order.py` + the 2 boards. Each part number once; none missing.
- Zip `build/P1_custom_parts.zip`: opens, test passes, 67 files: 29 STEP + 2 DXF + 7 drawings in `1_xometry`,
  14 STEP + 7 DXF in `2_jigs`, 6 board files, 2 glass-dome files. Every STEP file starts with ISO-10303-21.
  Names carry the part number of the table (e.g. `P1_M-X02a_press-female_r2.step` for "Pleating press, bottom comb
  (M-X02a)"), so a person matches them by the part number.
- Assembly: 91 steps. Every "#" reference (44 lines) is in the parts table; every bought line is used by a step except
  the options. Every custom part and jig is named by a step; every part a step names is in a table.

## What was compared, and how

- Process, material, finish of all 46 rows against `proto/research/R15_xometry_parts.csv` and brief 10.50 to 10.56:
  rings 6061-T651; other aluminium 6061-T6, anodise Type II, no bead blast; stainless 304; filter frame and grid MJF
  PA 12 grey, not dyed; tray and segments SLS PA 2200 natural white; button and cover MJF TPU black; no nylon painted;
  head cap and base MJF (not SLS). All agree.
- Quantities against brief 10.55 item 3: spares named only for the nine small parts listed there; frames and grids 4.
- Drawings: `build/threads/machined_parts.csv` gives 5 threaded parts + 2 size-only pages; all 7 linked in their rows.
  M-H02 and M-T02 looked at as pictures (pdftoppm, 60 dpi): one view, plain leader arrows, the thread callouts and one
  title line "Everything else as the STEP file". As simple as the founder asked.
- Steps 1 to 91 against `proto/guide/ASSEMBLY.md` and `proto/guide/FILTER_CARTRIDGE.md`, and rulings 10.42, 10.49,
  10.54, 10.56: low-head column screws (#5b) and caps (step 64-65), black dot on the lock screw (28), black silicone
  under the plugs (63), no home prints, no triangle (78), pinhole and 1.3 mm key (90): present and in order.

## Findings

| # | Class | Finding | Done |
|---|---|---|---|
| 1 | BLOCKER | BUILD.md was older than its steps text: step 75 still said "press the segments in; no glue" against 10.56 item 2 | script re-run; step 75 now says two dots of clear silicone (commit 03cc9ff) |
| 2 | MAJOR | "J1" meant both Template A and the fan board's MOTOR socket J1 (also J2 to J5) | jig rows now "Jig 1" to "Jig 14", steps say "jig 6"; board sockets say "socket J1" |
| 3 | MAJOR | Practice step put one of the three ball plungers into the practice block and never took it out: only 2 left for the lid | step 6: turn it out again, it is one of the three |
| 4 | MAJOR | Step 72 "with its foam spacers": no foam is bought or named | now "if loose, pack strips of the 0.8 mm sponge (#24)" (lead to confirm) |
| 5 | MAJOR | Board rows said "a circuit-board house", but the parts list uses JLCPCB part numbers | rows, heading and cost line name JLCPCB |
| 6 | MINOR | Things the steps use were in no list: lamp, white plate, cooking oil, nine 5 g coins, incense stick, oven gloves, 5 V USB-C charger | added to the house list |
| 7 | MINOR | Optional four-pack motor (#1b) and M2 washers (#8) had no step: the guide's three checks were missing | note under step 51; it needs M2 x 5 screws, not on the list |
| 8 | MINOR | Xometry asks about threads and tight tolerances; the how-to said only "attach the PDF" | how-to step 2: answer yes to threads (if shown) and tight tolerances |
| 9 | MINOR | Step 78: nothing said what to do if the lid stays high | "if it stays high, turn it slowly clockwise until it drops" |
| 10 | MINOR | Foil strips of step 75 had no line number | "(#23)" added |

Not found: no cell over 12 words; no "UNCONFIRMED", brief number, row name or link to another guide in BUILD.md.

## Left for the lead

1. The STEP files are being exported again by another engineer (button M-G03 after 10.56 item 1). The zip holds the
   files on disk at 02 Dec, this run. Run `python3 build/make_build_md.py` again after that export and commit BUILD.md
   and the zip.
2. Finding 4: confirm the battery packing material (sponge #24, or other).
3. Finding 7: add an M2 x 5 line for the four-pack motor, or drop lines 1b and 8 from BUILD.md.
4. Step 78 "about two finger-widths" (lead's wording of 10.55) against "three finger widths, about 30 degrees" in
   `R4_joint.md` 13.3: which is right?
5. Jigs 8, 9, 10 and 14 are ordered "dyed black" (R15); grey would do and may cost less.
6. Honeycomb carbon: 4 discs bought, 4 cartridges made (3 + heat test): no spare. The heat-test cartridge could take
   the stop-gap pad instead.
7. Boards: the PCBWay option (10.52 item 4) is not offered in BUILD.md; JLCPCB only, as the linked files are.
