# Release r4 of the P1 model (1 December 2026)

Release r4 is the whole CadQuery model of prototype P1 (`proto/cad/p1`) after round r4: the founder's notes of 29 November
(`HANDOFF.md` section 1) as ruled in `proto/PROTO_BRIEF.md` 10.15 to 10.49. It was put together by the integration job from the
five packages (cartridge, rim, joint, head, boards) and exported. This page says what is in it, what was checked and how, and
what is still open. Numbers are from the model's files; estimates say "(est.)"; facts nobody has confirmed say UNCONFIRMED.

## 0. State of the release (last export 2 December, 03:18 UTC)

- **Added 2 December, 03:30 UTC: the founder's evening instructions (brief 10.54 to 10.58) are in the model and exported.**
  What changed in the parts: the drum top M-T01 has one plain round neck r 35.2 (the lobed collar is gone) and no engraved
  triangle; the light tray M-G06 and the window segments M-G08 are drawn for laser-sintered white nylon, the button M-G03 and
  the USB cover M-G07 for Multi Jet Fusion TPU 88A (no home prints on the product); the cap M-G02 has a counterbore for the
  cover's bead. Found by the head's sweep and corrected (10.58): the cap's pads passed the tray's baffles with 0.09 mm (baffles
  now 0.70 mm at r 36.70 to 37.40: 0.30 mm), and the button's skirt passed two transistors with 0.10 mm during the turn
  (cut-backs 12.5 degrees longer: 0.30 mm or more).
  Checks on this model, each run alone: head sweep 21 steps, 0 overlap, smallest distances 0.400 / 0.300 / 0.300 / 0.150 mm
  (board / parts / tray / switch), now measured over the whole way down; head rows `r4_checks_head.py --quick` 104 rows, 0
  failed (open-port ray test on the 0.4 grid: 0 lines to parts); joint rows `--quick` 92 rows, 0 failed (run before 10.58; the
  joint did not change after); `review/full_run_rows.py` 68 rows, 0 failed (every pair of 73 parts: 0 overlaps over 0.02 mm3);
  `checks.py --quick --no-packages` 187 rows, 0 failed. **Not run again: the complete `checks.py` (110 minutes) and the head's
  ray test on the 0.2 grid.**
  Export: 89 part files, 89 read back with 0 problems; assembly `out/P1_assembly_r4.step` 71.3 MB, read back with the XCAF
  reader: 253 parts, 0 problems, only the glass see-through; zip `out/P1_assembly_r4_step.zip` 12.7 MB (12,687,142 bytes);
  127.60 mm; 1,456 g. Every part file for a supplier holds exactly one solid and no closed hollow (the plunger plug and the
  screw cap files held 3 and 4 pieces before; the old drum top held a closed hollow in its collar).
  On the exported files (`review/export_view.py`, `out/export_view_r4.txt`): the drum top is one solid; its neck measures
  r 35.200 at 72 angles x 5 heights; the top face where the triangle was is the plain face of revolution (0.0000 mm at 221
  points); pictures from the exported upper lid: `review/r4_png/export_*.png`.
  **For the founder there is now one file: `BUILD.md` at the top of the repository** (what to buy, what to have made with a
  link to each part file and thread drawing, the assembly steps, the cost); `build/P1_custom_parts.zip` holds the files to
  upload. The numbers of sections 1 to 4 below are those of the export of 1 December and are kept as its record.


- **Added 07:40 UTC:** after the export of 03:46 two things happened. (1) The first complete run of `python3 checks.py` (110 min): 1,044 rows, 1,033 ok, 11 failed; each failed row is explained and closed in `FULL_CHECKS_r4.md` (nine stale or faulty rows, one ruled figure, one fault in the wiring model `harness.py`, corrected); the corrected rows pass from a fresh build (69 rows, 0 failed; every pair of parts: no overlap). The full run was not repeated after that. (2) The made parts' supplier changed to PCBWay (brief 10.50 to 10.52; `research/R14_pcbway.md`; `docs/r4/PCBWAY_CHECK.md`): strings only. The assembly was exported again at 07:34 (253 parts read back, 0 problems; zip 12,562,358 bytes; 1,456 g); the drawings were made again (no supplier in the title blocks; anodise note and the spreader plate's diameter as ruled in 10.51) and the order tree synced (none missing, none stale). The figures below are those of the 03:46 export; they did not change except for the zip's size and the wiring model.

- Every package is finished and closed (rim, boards, cartridge 10.41, joint 10.42, head 10.46). The final independent check
  (`FINAL_CHECK.md`: 3 MAJOR, 11 MINOR) was ruled (brief 10.48, 10.49) and corrected (`FINAL_CORRECTIONS.md`): the drum's foot edge
  1.0 mm (F3), the thin places (F6), the grip ribs 0.40 x 0.80 (F7), names and colours (F8, F12) and the documents. The clamp nut's
  lock screw gets a dot of black silicone at step L12 (F1, 10.49 item 2); the plungers seen from below the inlet are accepted (F2,
  10.48 item 9).
- **The export of record is F-final's of 03:43 to 03:46** (section 1). The full `python3 checks.py` on this export is the lead's
  (section 2).

## 1. The numbers of the release (export of 03:43 to 03:46, after the final corrections)

| What | Value | How it was found |
|---|---|---|
| Parts in the assembly | **73** records (32 made, 41 bought), plus 16 variants and tools (spares, home-print tools, the open USB cover) | `assembly.py` build; `out/parts.json` |
| Part STEP files | **89** in `out/step/` (one per part, variant and tool) | `python3 export.py` |
| Part STEPs read back | **89 of 89 ok, 0 problems**: every solid valid (BRepCheck), volume as the model's within 0.2 % | `out/P1_parts_r4_readback.txt` |
| Assembly STEP | `out/P1_assembly_r4.step`, **70.3 MB** (not in git); halves `P1_lower_lid_r4.step` 24.0 MB, `P1_upper_lid_r4.step` 45.6 MB (not in git) | `export.py` |
| Assembly read back as text | 259 product names, 258 instances, all named, none indexed; 37 colours; **one** see-through style (the glass) | `export.verify_assembly_step` (names 72 characters at most) |
| Assembly read back with the XCAF reader (what CAD viewers use) | **253 parts, 253 ok, 0 problems**: name = instance, colour as written (0.005), group, volume as the model's (0.1 %); see-through: only "M-D01 glass dome" | `out/P1_assembly_r4_readback.txt` |
| Zip | `out/P1_assembly_r4_step.zip` **12.6 MB** (12,562,161 bytes; under 50 MB), tested (`zipfile.testzip`: ok; holds the 70.3 MB file) | `export.zip_step`; test by script |
| Head top above the seat plane | **127.60 mm** nominal (model: cap top z 54.60; the highest point of any part; the grip ribs are on the side) | `checks.py` 7 |
| Worst case, design glass 3.0-3.2 | **132.80 mm** (limit 133.0): lower lid +3.5, hub +0.1, lower drum +0.3, drum top +0.3, head base +0.3, board +0.1, tray pads +0.3, cap plate +0.3 | `checks.py` 7, table of R4_head 2 |
| Worst case, most unfavourable glass | **133.53 mm** (stated, as 10.15 asks; 10.31 item 6: the design glass counts) | the same |
| Mass, whole lid | **1,456 g with 3.0 mm glass**; **1,627 g with 4.0 mm glass**. r3 as released: 1,440 g / 1,611 g | `out/masses.json` (CAD volume x density, bought parts at their stated mass) |
| Fasteners | **9 McMaster numbers**, 13 sets, 4 sets without a number (the ruled exceptions); `out/fasteners_r4.csv` (made by `python3 part_list.py` from the model; each row names the guide's step) | see section 4 |
| Order tree | 44 order sheets; `review/sync_order_tree.py`: none missing, none stale | `order.py`, `sync_order_tree.py` |

## 2. Check rows

On the model of this export (no part's geometry changed after these runs; only names, colours and check rows):

- `python3 checks.py --quick --no-packages` (03:33 to 03:38): **185 rows, 185 ok, 0 FAILED** (the accepted thin walls and masses
  carry their rulings in the rows).
- The packages' own rows: `r4_checks_joint.py --quick` **82 rows, 0 FAILED** (03:40; J15e foot wall, J15f under-skirt throat
  17.68 cm2 at its ruled limit, brief 10.49 item 1); `r4_checks_head.py --follow-up` **90 rows, 0 FAILED** (03:17; the sweep
  HEAD-M04/M05 and the port's ray test LP-16 / HEAD-F3 are not in this mode); `r4_checks_cart.py` **80 rows, 0 FAILED** (02:59).
- **Not yet run on this export: the full `python3 checks.py`** (interference of every pair, the sweeps, the key paths, the two
  halves' checks and every package's rows in their full form, among them the head's turning-on sweep and the open-port ray test
  that brief 10.46 item 2 asks for). The lead runs it (about 70 minutes); its result is `proto/cad/p1/out/checks_p1.txt`.

### 2.1 How "no fastener visible" was tested: lines over a window, and points

The final check (`FINAL_CHECK.md` section 3) tested hidden fasteners two ways. **By points:** 40 points on each of 101 fastener
solids, 160 directions each (and a fine sweep of low directions): a line from a point that meets no other part means the point is
seen. **By lines from the viewer:** for a part, parallel lines from outside aimed at a small window round it (0.5 mm grid), from
views every 10 degrees of azimuth at several elevations. The point test **misses narrow windows**: it reported the three plungers
hidden, while the lines from the viewer found them from 4 to 10 degrees below the inlet's level (F2, accepted by 10.48 item 9). By
lines from the viewer were tested: the lock screw (F1), the three plungers, a column sleeve, a column screw, a column insert, a
motor screw and a fan-board screw, and the open USB port (95,850 lines). Every other fastener was tested by points only. Neither
test was re-run on this export: no fastener and no part round a fastener moved in the corrections (the drum's foot gained 0.5 mm of
material on the inside of its bottom edge, which can only block lines, not open new ones).

## 3. Parts against r3

Found by `review/integ_r4/find_changes.py` (each model part against the r3 assembly as read back at its release, by name, number of
solids and volume within 0.01 %) and by the packages' hand-over notes; the result is in `revision.py` (R4_CHANGED, R4_NEW,
R4_DELETED) and `review/integ_r4/changes.json`. A changed or new part's files end in `_r4`; an unchanged part keeps `_r3` or `_r2`.

- **Changed (22):** rim seat ring M-D02, top ring M-D05, rim screws BP-17 (92125A128 from below), pan silicone S1 (same solid; now
  bought opaque red, two sheets: kept as changed so that the order follows), hub M-H01, gasket G1 (black, to r 53.7), cap M-C01
  (lead-in, neck 0.82), basket M-K01 (hook band), pleat pack BP-05 (dia 134, glass-free), lower drum M-FW01, column sleeves M-S01
  (flanged), column screws BP-16 (92855A309), drum top M-T01, head base M-G01, head cap M-G02, USB cover M-G07, spreader plate M-G05,
  head silicone ring BP-57, collar screws BP-16 (into inserts), fan-board screws BP-16 (McMaster 92095A177 with washers, brief 10.45 item 2), fan board M-E02, head board M-E01 (true colours, white mask); and the
  tools M-X01, M-X02c, M-X06a.
- **New (18 in the lid; tools and variants M-X08, M-X09, M-X10, the open USB cover):** cartridge frame M-C10, top grid M-C11, lip G11, honeycomb carbon BP-06, cloth discs BP-06,
  pilot sleeve M-F02, ball plungers BP-72, plunger plugs M-F04, screw caps M-F05, column inserts BP-70, collar inserts BP-70, latch
  bolt M-G09, button M-G03 (TPU insert), light tray M-G06, window segments M-G08, sponge disc BP-56, post inserts BP-71, tray screws
  BP-59; tools M-X08, M-X09, M-X10 and the open USB cover variant.
- **Deleted (15, files removed from `out/step/`):** filter frame M-C04, frame band G7, carbon wrap G8, carbon plug BP-06, coring jig
  M-X04a and M-X04b, printed inlet sleeve M-F02 and its seal ring BP-42, column nuts and collar nuts BP-18, button cap M-G03, light
  arcs M-G06, cap screws BP-59, post nuts BP-59, aerogel disc BP-56.
- Unchanged (34): glass, S2, S3, nut M-H02 and its gaskets, nozzle ring and pads, cord S5, mesh, guard M-F01, hat, motor and its
  screws, hub cup, clamp ring and its screws, wheel, thermal pad, pack, floor spacers, the harness.

## 4. Fasteners (`out/fasteners_r4.csv`)

| McMaster | What | One lid uses | Packs to buy (25 % spare) |
|---|---|---|---|
| 92125A128 | M3 x 8 flat head, 18-8 (rim, from below) | 12 | 1 of 100 |
| 92855A309 | M3 x 8 low socket head, 18-8 (drum columns, under the caps M-F05) | 4 | 1 of 50 |
| 91292A112 | M3 x 8 socket head, 18-8 (head base to the collar) | 4 | 1 of 100 |
| 92095A177 | M3 x 5 button head, 18-8 (fan board to the hat, guide step U8; brief 10.45 item 2) | 3 | 1 of 100 |
| 93475A210 | M3 washer, 18-8 (under the collar screws and the fan-board screws) | 7 | 1 of 100 |
| 94459A130 | M3 brass heat-set insert, 4.0 hole (columns 4, collar 4; practice block 4 more) | 8 + 4 | 1 of 50 |
| 94459A120 | M2 brass heat-set insert, 3.3 hole (head base posts; practice block 4 more) | 4 + 4 | 1 of 50 (pack size UNCONFIRMED) |
| 92125A052 | M2 x 6 flat head, 18-8 (light tray and board to the posts) | 4 | 1 of 100 |
| 85015A46 | ball-nose spring plunger M4 (twist-lock detent and down-stop) | 3 | pack size UNCONFIRMED; data UNCONFIRMED (10.33) |

Without a McMaster number (the ruled exceptions, brief 10.23 item 4 and 10.45 item 2): the nut's dog-point set screw (ISO 4028
M3 x 6 A2), the motor's base and bell-face screws (M2 x 4, M2 x 3) and the wheel's clamp-ring screws (M2 x 4): their STEP names
carry size and standard ("BP-59 motor screws M2 x 4 countersunk ISO 10642 A2, not McMaster (4)"). Every McMaster set's name in the
STEP carries its number. `out/fasteners_r4.csv` names the guide's step for each set ("guide step U8 (model B4)").

### 4.1 Walls under the process rule that are accepted (brief 10.45 item 5, 10.48 item 3)

The cap M-C01's roof 0.60 (10.41); the head cap's pocket skins 0.80 and band lips 0.55 (10.31, 10.45); the bellmouth's 0.95 place;
the screw caps M-F05 (a 1.0 mm disc, 0.65 under the knife-tip groove); the USB cover's lower edge 0.44 (soft TPU). Every other
wall meets its rule; the final check's thin places of M-G08, M-G06, M-G09, M-C10 and the sliver of M-G01 were corrected
(`FINAL_CORRECTIONS.md`, F6).

## 5. Pictures (`proto/cad/p1/renders/`, `python3 renders_simple.py`; each opened and looked at; those marked re-made were made again at 03:50 to 04:07 on the final model, the others are from the integration and show parts that did not change)

| Picture | What it shows; what I saw |
|---|---|
| `P1_lid.png` | (Re-made.) The whole lid from above the cook's side: black head with the three white chamfer segments and the ring of grip ribs, black drum, the cartridge cap and hub through the glass, closed rim band. No screw head seen. |
| `P1_section.png` | (Re-made.) Axis section: rim with its two rings and the red pan silicone, glass, hub, cartridge (cream pleats, black carbon, grey frame), basket, drum, fan, head with the pack (blue-grey) and the white board. Nothing overlaps that should not. |
| `P1_lower_exploded.png`, `P1_upper_exploded.png` | (The upper one re-made.) Every part of each half pulled apart along the axis, in its colour: brass inserts in the drum top and the head base, white head board with gold pads, green fan board. The upper picture's title runs off the right edge (cosmetic). |
| `P1_close_head_top.png`, `_head_top_lit.png` | (Re-made 03:50 to 04:07 on the final model.) Head from above: black cap, button in its dish, three white segments (right, left, front), the back over the USB port dark; the even ring of raised grip ribs all round the cap's side (0.40 x 0.80); lit: the three segments drawn glowing. A small dark mark at about 60 degrees (back right) is the drum top's engraved index triangle, seen past the head. |
| `P1_close_head_left_pinhole.png` | (Re-made.) The cook's left side: the ring of raised ribs with the plain field round the dia 2.0 pinhole (black on black, faint in the picture; the guide's version draws the cap grey), the lit band above, the foot's shadow line below. |
| `P1_close_usb_open_1..5_*.png` | (Re-made.) The open USB-C port from straight on, from 60 and 120 degrees at 15 degrees up, from 35 degrees above and from 20 degrees below: only the socket's metal mouth and black plastic (cap, shroud, open cover) show; no board, part or pack. |
| `P1_close_inlet_el00 / el20 / el45.png` | (Re-made after the foot edge of F3.) The fresh-air inlet from glass level, 20 and 45 degrees: the drum's black foot over the glass, one even dark band. Under the glass at the left of the glass-level view: the clamp nut's lump with the bright end of its lock screw (F1: covered by a dot of black silicone at step L12, not drawn in the model). |
| `P1_close_hub_lock_upper_off.png`, `_lower_lid_from_above.png` | The lower lid alone: the hub's three lock blocks (one wider) on its outer ring, black, the black gasket G1. **Seen:** the blocks read as square blocks standing on the hub's ring; whether they "read as part of the hub, not as tabs" (LEAD_NOTES_release item 7) is a judgment of looks for the lead and the founder. |
| `P1_close_rim_from_above / _low_angle / _from_below.png` | Rim: top ring's face unbroken; from the side one closed band with a fine V-line (one breather slot of the outer wall shows in it as a short dark dash: by design, 10.34 item 6); from below the opaque red pan silicone covers the twelve screw heads. No screw seen. |
| `P1_close_seam_at_column.png` | Looking into the exhaust seam at the column at 310 degrees: only the black nylon column stub and the seam's faces. |
| `P1_close_cartridge_in_place / _lifted_out.png` | From below with the basket off: the grey frame, cream pleats with the two pitch beads, the finger tabs; lifted 70 mm out, cup first. |
| `P1_close_boards_cap_off / _tray_off.png`, `_fan_board.png` | Head cap off (re-made): white light tray with its floor sheet, pads and four tray screws on the white head board; the sheet's windows round the parts, joined where a web would be under 0.8 mm (F6). Tray off and fan board: as at integration (unchanged parts). |
| `P1_close_lid_from_below.png` | (Re-made.) The whole lid from below: red pan silicone, glass, basket; no bright screw head (the column screws' caps M-F05; JC-F12 rows of the joint measure the rays). |

## 6. Open items

1. **The full `python3 checks.py` on this export** (the lead's; section 2), with the head's turning-on sweep and the open-port ray
   test (brief 10.46 item 2), and the joint's sweep.
2. Findings in `INTEGRATION_findings.md`: ruled in brief 10.45 and in this export (I-2: the fan-board screws are McMaster 92095A177
   with washers in the model, the STEP and the purchase list; I-4 and I-7 done: order sheets regenerated, re-exported).
3. Known limits the founder is told in START_HERE: the clamp nut's lock screw needs its dot of black silicone at step L12 (F1,
   10.49 item 2); the plungers' steel ends can be glimpsed from a few degrees below the inlet (F2, 10.48 item 9); the lit chamfer
   about 1.5 to 2.5 to 1 on the sides and 3 to 1 at the front (est.); the button's wobble is tested with a home print at gate L.
4. The ball plunger's data (force, travel, length) and the M2 insert's pack size are UNCONFIRMED; every McMaster number and every
   shop link was read in search results, not on the shop's page (brief 10.23).
5. The board single-part STEPs in `out/step/` are written with their colours (one named child per placed part); the coloured
   board files of the order package (`proto/pcb/for_cad/*_r4.step`) are the boards package's.
6. Nothing of r4 has been built: every check here is a model check.
