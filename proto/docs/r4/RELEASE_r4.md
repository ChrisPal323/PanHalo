# Release r4 of the P1 model (1 December 2026)

Release r4 is the whole CadQuery model of prototype P1 (`proto/cad/p1`) after round r4: the founder's notes of 29 November
(`HANDOFF.md` section 1) as ruled in `proto/PROTO_BRIEF.md` 10.15 to 10.44. It was put together by the integration job from the
five packages (cartridge, rim, joint, head, boards) and exported. This page says what is in it, what was checked and how, and
what is still open. Numbers are from the model's files; estimates say "(est.)"; facts nobody has confirmed say UNCONFIRMED.

## 0. State of the packages when the release was made

- Rim, boards, cartridge (`F-cart ... FINISHED` 00:11), joint (`F-joint ... FINISHED` 00:13, then the lead's two changes of brief
  10.42 at 00:17: drum-top skin 1.8, low-head column screws 92855A309 with black caps M-F05): **finished and in this release.**
- **Head: not finished.** The integration waited 30 minutes (23:58 to 00:28) for the head's "FINISHED" line, as the lead's notes
  say, and then went on. The release holds the head as it was in the working tree at 00:44 (after the corrections' quick run "84
  rows 0 FAILED"). **Not in this release:** the head's follow-up of brief 10.44 (four crush lands behind the cap's pads, the even
  ring of grip ribs, the plate over the crowded strip) and anything the head job changed after 00:44 (its commit "F-head 9",
  112 pads, came in at about 00:48). **When the head is finished, run `python3 export.py` and `python3 checks.py` again**
  (about 5 and 60 minutes); every other number on this page stays as it is unless the head changes it.

## 1. The numbers of the release

| What | Value | How it was found |
|---|---|---|
| Parts in the assembly | **73** records (32 made, 41 bought), plus 16 variants and tools (spares, home-print tools, the open USB cover) | `assembly.py` build; `out/parts.json` |
| Part STEP files | **89** in `out/step/` (one per part, variant and tool) | `python3 export.py` |
| Part STEPs read back | **89 of 89 ok**: every solid valid (BRepCheck), volume as the model's within 0.2 % | `out/P1_parts_r4_readback.txt` |
| Assembly STEP | `out/P1_assembly_r4.step`, 69.3 MB (not in git); halves `P1_lower_lid_r4.step` 24.0 MB, `P1_upper_lid_r4.step` 44.6 MB (not in git) | `export.py` |
| Assembly read back as text | 259 product names, 258 instances, all named, none indexed; 38 colours; **one** see-through style (the glass) | `export.verify_assembly_step` |
| Assembly read back with the XCAF reader (what CAD viewers use) | **253 parts, 253 ok**: name = instance, colour as written (0.005), group, volume as the model's (0.1 %); see-through: only "M-D01 glass dome" | `out/P1_assembly_r4_readback.txt` |
| Zip | `out/P1_assembly_r4_step.zip` **12.4 MB** (under 50 MB), opened and tested (`zipfile.testzip`: ok; holds the 69.3 MB file) | `export.zip_step`; test by script |
| Head top above the seat plane | **127.60 mm** nominal (model: cap top z 54.60; the highest point of any part) | `checks.py` 7 |
| Worst case, design glass 3.0-3.2 | **132.80 mm** (limit 133.0): lower lid +3.5, hub +0.1, lower drum +0.3, drum top +0.3, head base +0.3, board +0.1, tray pads +0.3, cap plate +0.3 | `checks.py` 7, table of R4_head 2 |
| Worst case, most unfavourable glass | **133.53 mm** (stated, as 10.15 asks; 10.31 item 6: the design glass counts) | the same |
| Mass, whole lid | **1,455 g with 3.0 mm glass** (lower lid 1,212 g, upper lid 205 g, boards and wiring 28 g, 10 g not drawn, est.); **1,626 g with 4.0 mm glass**. r3 as released: 1,440 g / 1,611 g | `out/masses.json` (CAD volume x density, bought parts at their stated mass) |
| Fasteners | 8 McMaster numbers, 13 sets; `out/fasteners_r4.csv` (made by `python3 part_list.py` from the model) | see section 4 |

## 2. Check rows

- `python3 checks.py --quick --no-packages` (00:33 to 00:38, every row but interference, sweeps, the two halves' own checks and the
  packages' rows): **185 rows, 171 ok, 14 FAILED**. Of the 14: six declared walls of the head's printed parts under the process
  rule and three part masses outside 15 % are each accepted by a ruling (now written in the row: brief 10.31 items 1, 8, 9; 10.38
  item 2; 10.40 items 2, 4, 6; and the r4 redesigns of the drum and the head); the pack's 0.26 mm to the head's new black skirt
  is accepted by 10.40 item 11 (the row's limit is 0.25 at the end stops and the skirt). **Left FAILED on purpose (findings for
  the lead, `INTEGRATION_findings.md`):** the head cap's declared wall 0.55 mm (lips at the bolt's slot, no ruling found: I-6),
  the fastener-source row and the McMaster row (I-2: clamp screws and fan-board screws), the BP-number row (I-1).
- `python3 checks.py` (the full run, with interference of every pair, the sweeps, the key paths, the two halves' checks and every
  package's own `r4_checks_<package>.run()` in its full form), started 00:39 in the background: **see section 2.1** (its output
  is `proto/cad/p1/out/checks_p1.txt` and `.json`).

### 2.1 Full run

(written when the run ends)

## 3. Parts against r3

Found by `review/integ_r4/find_changes.py` (each model part against the r3 assembly as read back at its release, by name, number of
solids and volume within 0.01 %) and by the packages' hand-over notes; the result is in `revision.py` (R4_CHANGED, R4_NEW,
R4_DELETED) and `review/integ_r4/changes.json`. A changed or new part's files end in `_r4`; an unchanged part keeps `_r3` or `_r2`.

- **Changed (21):** rim seat ring M-D02, top ring M-D05, rim screws BP-17 (92125A128 from below), pan silicone S1 (same solid; now
  bought opaque red, two sheets: kept as changed so that the order follows), hub M-H01, gasket G1 (black, to r 53.7), cap M-C01
  (lead-in, neck 0.82), basket M-K01 (hook band), pleat pack BP-05 (dia 134, glass-free), lower drum M-FW01, column sleeves M-S01
  (flanged), column screws BP-16 (92855A309), drum top M-T01, head base M-G01, head cap M-G02, USB cover M-G07, spreader plate M-G05,
  head silicone ring BP-57, collar screws BP-16 (into inserts), fan board M-E02, head board M-E01 (true colours, white mask); and the
  tools M-X01, M-X02c, M-X06a.
- **New (18 in the lid; tools and variants M-X08, M-X09, M-X10, the open USB cover):** cartridge frame M-C10, top grid M-C11, lip G11, honeycomb carbon BP-06, cloth discs BP-06,
  pilot sleeve M-F02, ball plungers BP-72, plunger plugs M-F04, screw caps M-F05, column inserts BP-70, collar inserts BP-70, latch
  bolt M-G09, button M-G03 (TPU insert), light tray M-G06, window segments M-G08, sponge disc BP-56, post inserts BP-71, tray screws
  BP-59; tools M-X08, M-X09, M-X10 and the open USB cover variant.
- **Deleted (15, files removed from `out/step/`):** filter frame M-C04, frame band G7, carbon wrap G8, carbon plug BP-06, coring jig
  M-X04a and M-X04b, printed inlet sleeve M-F02 and its seal ring BP-42, column nuts and collar nuts BP-18, button cap M-G03, light
  arcs M-G06, cap screws BP-59, post nuts BP-59, aerogel disc BP-56.
- Unchanged (35): glass, S2, S3, nut M-H02 and its gaskets, nozzle ring and pads, cord S5, mesh, guard M-F01, hat, motor and its
  screws, hub cup, clamp ring and its screws, wheel, fan-board screws, thermal pad, pack, floor spacers, the harness.

## 4. Fasteners (`out/fasteners_r4.csv`)

| McMaster | What | One lid uses | Packs to buy (25 % spare) |
|---|---|---|---|
| 92125A128 | M3 x 8 flat head, 18-8 (rim, from below) | 12 | 1 of 100 |
| 92855A309 | M3 x 8 low socket head, 18-8 (drum columns, under the caps M-F05) | 4 | 1 of 50 |
| 91292A112 | M3 x 8 socket head, 18-8 (head base to the collar) | 4 | 1 of 100 |
| 93475A210 | M3 washer, 18-8 (under the collar screws) | 4 | 1 of 100 |
| 94459A130 | M3 brass heat-set insert, 4.0 hole (columns 4, collar 4; practice block 4 more) | 8 + 4 | 1 of 50 |
| 94459A120 | M2 brass heat-set insert, 3.3 hole (head base posts; practice block 4 more) | 4 + 4 | 1 of 50 (pack size UNCONFIRMED) |
| 92125A052 | M2 x 6 flat head, 18-8 (light tray and board to the posts) | 4 | 1 of 100 |
| 85015A46 | ball-nose spring plunger M4 (twist-lock detent and down-stop) | 3 | pack size UNCONFIRMED; data UNCONFIRMED (10.33) |

Without a McMaster number: the nut's dog-point set screw (ISO 4028, 10.23 item 4), the motor's base and bell-face screws (M2 x 4,
M2 x 3, 10.23 item 4), and, **not covered by a ruling**, the clamp-ring screws (M2 x 4 countersunk) and the fan-board screws
(M3 x 5 button with washers): finding I-2. Every set's name in the STEP carries its McMaster number.

## 5. Pictures (`proto/cad/p1/renders/`, `python3 renders_simple.py`; each opened and looked at)

(list and what each shows: written when the pictures are done)

## 6. Open items

1. **Head not finished** (section 0): re-export and re-check when the head's follow-up (brief 10.44) is in.
2. Findings for the lead in `INTEGRATION_findings.md`: I-1 BP numbers shared by different screws; I-2 two screw sets from
   `fits.M3/M2` without McMaster numbers; I-3 `params.height_budget()` still r3; I-4 drawings and order sheets carry r3 names until
   `lid_drawings.py`, `puck_drawings.py` and `order.py` are run (order-package job); I-5 bellmouth 0.95; I-6 head cap lips 0.55.
3. RIM-35 / RIM-36 (purchase list line 12 and the assembly guide) wait for the documents step (LEAD_NOTES_release item 4).
4. The ball plunger's data (force, travel, length) and the M2 insert's pack size are UNCONFIRMED; every McMaster number was read in
   search results, not on the shop's page (brief 10.23).
5. The board single-part STEPs in `out/step/` are written with their colours (one named child per placed part); the coloured
   board files of the order package (`proto/pcb/for_cad/*_r4.step`) are the boards package's.
6. Nothing of r4 has been built: every check here is a model check.
