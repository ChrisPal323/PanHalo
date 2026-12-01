# Release r4: the first complete check run and its 11 failed rows

1 December 2026. Job "F-checks full-run rows". Model: release r4 of `proto/cad/p1` as exported at 03:46.

## 1. The full run

`python3 checks.py` on the integrated r4 model finished at **06:01 UTC** after **6,591 s (110 min)**: **1,044 rows,
1,033 ok, 11 FAILED**, 0 open, 0 pending. Report: `cad/p1/out/checks_p1.txt` (copy `out/checks_p1_full_0412.txt`).

Passed in full: section 1 interference (73 parts, 329 pairs tested, 0 pairs over 0.02 mm3 outside the allowed list),
section 2 sweeps L5, L7, L8, L9, L14, L16, L17 and D6 with their bayonet controls, and A2; section 3 seven of nine key
paths; 4 clearances; 5 process rules; 6 flow areas; 7 heights; 8 joint and boards; 9 mass; 10 fasteners; the lower lid's
rows L1 to L6 and all of L7 but one row; the puck's P1 to P4 and P6; the packages cart (80 rows), rim (63), joint (109)
and head (97) with 0 failed; boards 243 of 246.

## 2. The 11 rows

Class: **stale** = a row written for r3 that did not know an r4 part or step; **ruled** = the r4 design, the row takes the
r4 figure with its reason; **row fault** = the row measured the wrong thing; **model** = the drawn model was wrong.

| # | Row (full run value) | Cause found on the solids | Class | What was changed | Re-run |
|---|---|---|---|---|---|
| 1 | Sweep C1, head base off the neck collar: 28.033 mm3 | Only pair: `BP-16:collar-screws` (tagged with the head) in `BP-70:collar-inserts` (drum top), z 33.86-37.00 at 0.5 mm lift (23.39 at 1.0, 4.83 at 3.0). The r4 collar screws are fitted with the head base and are out at this step | stale | `checks.py` SWEEPS: moving set "with:head" less the collar screws ("not:" refs in `shapes_of`); control added: the same lift with the screws in must collide | 0.000 mm3; control 28.033 mm3 (> 0) |
| 2 | Sweep D5, lower drum off the drum top: 34.159 mm3 | Only pair: `BP-16:column-screws` (tagged with the drum) in `BP-70:column-inserts`, z 17.00-20.80. Sleeves M-S01 and caps M-F05 give 0 (they come away with the drum, brief 10.37 item 1) | stale | moving set less the column screws and the caps (out first, brief 10.42 item 2); control: screws in must collide | 0.000 mm3; control 34.159 mm3 |
| 3 | Key to the motor screws from above: 2.212 mm3 (M-G03) | The key path (25 mm up from z 30.25) meets the button M-G03 at z 53.65-54.25, 2.212 mm3 at each of the 4 screws. The screws go in at A2; the button is fitted at C5 with tag "head-cap", which the r3 "absent" list did not know | stale | KEYS: "with:head-cap" added to the parts not yet fitted | 0.000 mm3 |
| 4 | Key to the column screws from below: 8.605 mm3 (M-F05) | The black cap M-F05 (z 10.2-11.2) in each pocket, 8.605 mm3 at each of the 4 screws. The caps go in after the screws (brief 10.42 item 2) | stale | KEYS: M-F05 added to the parts not yet fitted; control `KEY_CONTROLS`: with the caps in, the key must be blocked | 0.000 mm3; control 8.605 mm3 |
| 5 | L7: outer wall's land share 0.914 against 0.962 | Along one 30 deg period at 0.01 under the hard stop: the land runs from r 150.99 over the pockets, r 150.70 over the stop web, and **r 151.29 over each bay** (8.06 mm at r 151.35 plus two run-outs of about 0.5 deg). The bays' top edges are broken 0.5 x 45 (R4_rim rev B 2 and 3.1: "0.4 mm on the outer wall (elsewhere 0.7)"; RIM-27 0.405). Slots take 0.038, bays 0.048. HANDOVER_rim 7 had kept this row "still valid" | ruled | `lid_checks.py`: requirement = the r4 figure 0.914 +-0.004 with the reason; new info row: the clamp at the largest tension (12 x 1,059 N, 0.6 N m greased) on the hard-stop faces | 0.914 ok; hard stop 1,620 mm2 (gland wall 818, outer wall 670, webs 132): 7.8 MPa mean, 19.0 MPa if the outer land alone carried it (est.; limit 92 MPa; 47 MPa beside a boss, R4_rim 3.1, est.) |
| 6 | P5: USB-C opening 13.20 x 10.90 against 12.35 x 6.50 + 0.5 a side | The row probed at x 0 in the wall at r 39.2: down through the strap notch (z 43.10; the stadium's edge is z 45.60) and up into the opening's run-out into the chamfer (no wall up to the probe's limit 54.0; the stadium's top is z 52.90). It also held r3's 13.4 x 7.5 | row fault | `puck_checks.py` `usb_rows()`: width at z 49.25 and height at x +-2.6 (outside the 4.4 wide notch) in the wall at r 39.3 (between the anchor recess, r 38.5-39.0, and the run-out, from r 39.5), against R4_head_light_port B1 13.2 x 7.3 | 13.20 x 7.30 mm (= 13.2 x 7.3) |
| 7 | the same at "MJF's -0.3 a side": 0.13, 1.90 against 0.2 | "-0.3 a side" takes 0.6 off each dimension. The process rule (`fits.PROCESS["MJF"]`) is +-0.3 on a dimension up to 100 mm (hole_tol 0.3 on a hole's size), i.e. **0.15 a side** for a centred opening: the definition's "0.25 with the print's tolerance" reads it the same way | row fault | clearance a side to the plug body (12.35 x 6.5, recalled: UNCONFIRMED): nominal and at -0.3 on the dimension; requirement > 0 at the worst, 0.40 to 0.425 nominal (lead's ruling; LP-11 0.40) | nominal 0.425 / 0.400; worst 0.275 / 0.250 mm (r3's reading would give 0.125 / 0.100) |
| 8 | opening centre against socket J4: 0.00 / -0.70 | z centre of 43.10 and 54.0 = 48.55, from row 6's probe | row fault | centre of the measured stadium | 0.00 / 0.00 mm |
| 9 | BRD-50-E1: 1 overlap | `M-G08:window-segments` **98.392 mm3 = the volume of one segment**. The board's shape is a nested compound (122 compounds, 530 solids); board-first `intersect` returns that segment whole. Segment-first, and solid by solid, it is 0.000; the bare board is 0.50 mm from the segments. Not a contact, not an overlap: a boolean fault in the row | row fault | `r4_checks_boards.py`: the compound boolean in both orders, and any volume confirmed solid by solid; the note names a disagreement | 0 overlaps (note: "compound boolean 98.392 / 0.000, solid by solid 0.000") |
| 10 | BRD-52-E1: contacts BP-71, M-G01 against "M-G01, M-G03" | The board rests on the post tops (M-G01) and on the M2 inserts BP-71 set flush with them (HANDOVER_head 3, 5); the tray M-G06 lies on it (0.030 mm); the r4 button stands 0.150 over SW1 (HEAD-M05) | stale | RESTS_ON E1 = M-G01, BP-71, M-G06 (M-G03 out) | BP-71, M-G01: ok |
| 11 | BRD-51-E1: 2 overlaps (owner harness.py) | J5 x BP-54 **0.570 mm3**: the mated plug's box (x 6.59-10.29, centre 8.44) stood 0.2 in the socket's -x wall at z 46.20-46.45; the socket's cavity is x 6.79-10.59 (centre 8.69). J3 x BP-55 **0.351 + 0.546 mm3**: the two supply wires reach the terminal's face (x 6.1) obliquely, so their square-cut ends (dia 1.7) stood 0.62 / 0.66 mm inside J3's body | model (wire models) | `harness.py`, wire and plug models only: each supply wire's drawn end stops where its end disc is 0.02 short of the face (cut back 1.425 mm "+", 1.785 mm "-" along the last run; the length estimate still counts to the entry); the J5 plug and the cable's end moved +0.25 mm in x to the cavity's centre (0.05 clear a side). No board or head part changed | 0 overlaps |

No row showed a real collision of the assembly order. No part geometry outside `harness.py` was changed.

## 3. Re-runs made (all on one build: `review/full_run_rows.py`)

- Groups sweeps, keys, land, usb, boards, cables on one in-memory build (harness parts rebuilt from the edited
  `harness.py`): 44 rows, 0 FAILED. Boards and section 1 interference again after the last change: 31 rows, 0 FAILED;
  **section 1, every pair (73 parts, 329 pairs): 0 pairs over 0.02 mm3**; the two allowed harness/board pairs of the full
  run (0.570 and 0.897 mm3) no longer overlap.
- P3 cable rows after the harness change: unchanged but one: head cable spare **18.772 mm** (was 18.956; the J5 end
  moved 0.25), against ">= 20; explained" (the row's existing explanation: the head board lifted 60 mm instead of 62).
- `python3 review/full_run_rows.py` from a fresh build, all seven groups: 69 rows, 0 FAILED (section 5).
- `python3 review/r4_tools.py roundtrip harness`: 4 parts, **0 FAILED**.
- `python3 checks.py --quick --no-packages`: **185 rows, 0 FAILED** (only supplier-neutral strings changed against 03:38).
- `lid_drawings.py`, `puck_drawings.py`: 22 drawings made again; no PDF names a supplier (pdftotext); title blocks read
  "CNC milling, two set-ups", "sheet metal laser cut". Pages looked at: M-D02 seat ring, M-G05 spreader plate.
- `review/sync_order_tree.py`: **none missing, none stale** (31 order copies refreshed).

## 4. Not re-run, and what the lead must do

- **The full `checks.py` was not run again** (110 min). Not re-run: the other sweeps and key paths, lid_checks L1 to L6,
  puck_checks P1, P2, P4, P6, and the five packages' own complete runs (`r4_checks_boards.py` was run only for BRD-50,
  51, 52; BRD-01 to 42 and BRD-60 not; `r4_checks_head.py` HEAD-OV1, which includes the harness, not re-run; the
  section 1 run above found no harness overlap with any part).
- **`harness.py` changed: the assembly STEP must be exported again** (`export.py`; the lead does it). BP-54 and BP-55
  are bought parts with fixed masses: masses, parts list and order files do not change.
- For the lead's notice (not rows of this job): the drawings made at 07:10 (M-D02 note 4 and the other anodised parts) still
  say "Coating 8 to 15 um" (brief 10.51 L-3 asks "8 to 12 um wanted; standard film accepted"; an uncommitted change of
  `fits.py` and the two drawing scripts, not by this job, was in the working tree at 07:30); drawing M-G05 says "dia 72.4" without the "+0 / -0.2" of 10.51 L-5
  (the order remark has it). `checks.py` section 1 takes pairs in the parts' order, which happened to give the right 0.000
  for M-G08 / M-E01; a nested compound can give a whole solid in the other order.

## 5. Fresh run of `review/full_run_rows.py` (all seven groups, model built from the files at 07:15)

**69 rows, 0 FAILED, 788 s with the build** (`out/checks_p1_full_run_rows.txt` / `.json`): C1 0.000 (control 28.033),
D5 0.000 (control 34.159), motor-screw key 0.000, column-screw key 0.000 (control 8.605), land 0.914 (clamp 7.8 / 19.0
MPa, est.), plug opening 13.20 x 7.30, a side 0.275 / 0.250 at the worst print, centre 0.00 / 0.00, BRD-50/51/52 ok for
both boards, section 1 every pair 0 over 0.02 mm3, P3 cables ok (head cable 18.772, explained).
