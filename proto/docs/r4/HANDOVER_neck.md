# Hand-over: the drum top's neck after brief 10.54 items 3 and 4 (M-neck drum top)

**1 December 2026, evening.** The founder saw a lopsided "donut" under the head and a "triangle artifact" near the drum top's rim.
Both are gone from M-T01. The neck is now one plain round cylinder; the index triangle is deleted. The head does not change.

How it was checked: the module built and its parts read back from STEP (`python3 review/r4_tools.py roundtrip puck_top`: 4 parts,
0 FAILED); rows JK-1 to JK-11 in `r4_checks_joint.py` (run with `--quick`); a separate measurement with the drum, fan, head and
harness built with the new drum top; the before part (as committed at c74b8b3) saved and compared with booleans; pictures
rendered and looked at one by one. Estimates are marked (est.).

## 1. What the founder saw, and why

- **The "donut":** the collar was a 1.2 thin ring on the grip sides (+x, -x) that ran by an S-shaped blend into two deep lobes front
  and back (down to z 30.8), standing on the slimmer neck r 28.0. From the back-right it read as a lopsided ring.
  Pictures: `proto/cad/p1/review/r4_png/neck_before_founder_view.png`, `neck_before_founder_close.png`, `neck_before_left_eye.png`.
- **The "triangle":** it was a modelling fault, not an engraving. The index triangle's cutter (at 60 deg, r 54.4 to 57.0) was left
  inside the part as a second closed shell: a triangular prism 2.4 tall, standing 2.0 proud of the crown. The part read as one
  solid with two shells. A vertical line through it crossed 4 faces (z 25.03, 26.12, 26.53, 28.52); now 2 (25.03, 26.53).
  The STEP of release r4 most likely carries the same prism (not re-checked here: export.py is not mine).
  Pictures: `neck_before_triangle.png`, `neck_after_triangle.png`.

## 2. The new shape (`puck_top.py`; values in `params_r4_joint.py`, `R4["neck"]`)

| Item | Value |
|---|---|
| Visible neck | ONE cylinder r 35.2 from the crown up to z 37.0, the same all round |
| Top edge | R0.4 (as before); top face z 37.0 (as before) |
| Foot round | ONE R3.5 into the r3 crown, exactly tangent to both; reaches r 38.66 (under the head's foot r 40). R3.5 fits, so R3.5 was chosen |
| Inner tube | r 26.0 to 28.0 (bore r 26.0 unchanged: the wires' way) |
| Outer wall | r 33.0 to 35.2 (2.2) |
| Trench | r 28.0 to 33.0 (5.0 wide), **open at the top**, floor z 27.6 (9.4 deep), R1.0 floor corners |
| Floor over the inside surface | 27.6 - 25.56 = **2.04** |
| Insert blocks | 4 solid round blocks r 4.2 about each insert axis (+-16.0, +-26.5), z 30.8 to 37.0, joining both walls |
| Round each insert hole (dia 4.0 x 5.0 from z 37.0) | 2.2 or more all round (z 32.0 to 36.5); 1.84 at the very top under the R0.4 (as before) |
| Under each hole | 1.20 (z 30.8 to 32.0); the trench runs on under the block (a tunnel 5.0 x 3.2) |
| Inside corners | R0.5 where a block meets the walls and on the block's lower edge (one fillet call, it worked); R1.0 at the floor |
| Crown outside the neck | the r3 crown again (the raised patch of 10.42 item 1 is removed) |
| Index triangle | deleted (`index_mark` removed from the parameters, `index_cutter()` removed) |
| LOCK and its arrow | unchanged (same cutter, same crown) |

**Why open at the top, not a closed ring with windows:** the head's base M-G01 is flat at z 37.0 inside r 35.6, so it covers the
trench and still bears all round on the inner tube's top, the outer wall's top and the four blocks. Nothing needed the closed
form. An open trench lets the powder out without help; a closed ring would leave a cavity reached only by small windows.

**Thickest section:** about 3.4 (est., inscribed circle where the outer wall meets the floor and the foot round). The old lobe
was solid from z 30.8 down to the skin round the slim neck.

## 3. Measured on the solids

| What | Value | Row |
|---|---|---|
| Outside radius at 36 angles x z 31.0 / 33.5 / 36.0 | 35.200 everywhere, spread 0.000 | JK-1 |
| Faces of the neck's outside between z 28 and 37 | cylinder 35.20, torus 0.40, torus 3.50 (nothing else) | JK-2 |
| Inner tube; outer wall; floor over z 25.56 (between blocks, least of 4) | 2.00; 2.20; 2.04 | JK-3 |
| Nylon in a layer z 36.90-36.95 over the trench between blocks | 0.0 mm3 (open) | JK-4 |
| Air within 2.2 of each insert hole; nylon under each hole | 0.000 mm3; 1.20 | JK-5 |
| Valid; solids; shells | True; 1; 1 (before: 2 shells) | JK-6 |
| Inside region (z < 26.0, and the bore r < 25.99) against the part as committed | 0.000 / 0.000 mm3 both ways | JK-7 |
| Triangle's place against the r3 crown; faces crossed per line | 0.0000; 2 each | JK-8 |
| Crown outside the neck against r3; skin at r 39 / 40 / 42 / 45 | 0.000; 1.21 / 1.20 / 1.50 / 1.50 | JK-9 |
| Finger room, the head's foot underside (z 36.50, on the base solid) to the drum top at r 38 / r 40 | 9.66 / 9.74 | JK-10 |
| Foot round reaches | r 38.66 (limit 40) | JK-11 |
| Fan wheel to drum top: overall; over the skin r 27-45 (J25a) | 1.400; 1.460 (before: 1.400; 1.460) | measured, see 5 |
| Head's base M-G01 on the top face z 37.0 | 814 mm2; contact on the inner tube's top and on the outer wall's top at 72 of 72 angles (5 deg steps) | measured |
| Steel spacers M-S02 to the inserts' faces | 0.030 (as before) | measured |
| Mass M-T01 | 29.26 g (28,970 mm3); before 29.21 g (main shell 28,922 mm3; the part read 29.20 g because the stray prism counted as a void) | measured |

**Everything else unchanged** (item 5: columns, column inserts, seam roof, crush ribs, pilasters, key, LOCK): the part outside the
neck zone (r 27.99 to 41.0, z 26.0 to 38.0) and the triangle's spot compared with the before part's main shell in twelve 30 deg
sectors: 0.0000 mm3 both ways in eleven; in the LOCK's sector (270-300 deg) the 30 deg boolean failed, and in 2 deg pieces the
only difference is 0.0008 mm3 at 276-278 deg, r 41-50 (the arrow; boolean noise, under the 0.02 tolerance).

**Overlaps** (drum, top, fan, head and harness built together, 44 parts): M-T01 against every other part: 0 except the designed
pairs, unchanged from before: column inserts 68.289 mm3, collar inserts 68.289 mm3 (knurl in the hole), hat 0.425 mm3 (crush
ribs). Collar screws, spacers, washers: 0.000. Harness: head cable 0.000 (0.896 away), supply wires 0.000 (2.194), pack wires
0.000 (7.600), J3 wire link 0.000 (11.601).

## 4. Estimates (est.)

**Skin bending, 50 N sideways at the head's top (z 54.6).** Model: the strip model of `joint_check.md`
(`docs/r4/check/joint/vj_measure.py`, `strip_model`), with the neck's foot at a = 35.2 and the root at z 26.77:
M = 50 x (54.6 - 26.77) = 1,391 N mm; line moment at the root m0 = M / (pi a) / (1 + rat), rat = (12a^2/L^3 + 6a/L^2) / (6a/L^2 + 4/L);
along the strip m(x) = m0 (1 - rat x / a); stress 6 m / t^2. The thin place is the end of the foot round (r 38.7, x = 3.5), where
the skin over the r3 relief is 1.20 (measured 1.21 at r 39, 1.20 at r 40; the row uses the thinner):

| Strips held at | L | m0 at r 35.2 | m at r 38.7 | Stress there (t 1.20) |
|---|---|---|---|---|
| r 43 | 7.8 | 1.29 N mm/mm | 0.17 | 0.7 MPa |
| r 51 | 15.8 | 2.42 | 1.41 | 5.9 MPa |
| r 61 | 25.8 | 3.59 | 2.70 | **11.3 MPa** |

Limit 12 MPa. Inside the foot round the section is thicker (e.g. r 37.2: 1.54, 7.8 MPa); beyond r 40.8 the skin is 1.50.
Before 10.54 (foot at r 28, skin raised to 1.80): 6.5 to 12.0 MPa by the same model. The margin at the worst holding is thin,
as before (R4_joint R7).

**Lift, 49.4 N through the neck** (R4_joint 3.1: lower lid 1.40 kg, **shock factor 3 already included**; 45 N on the feet):
- Each insert 12.3 N (24.7 N if two carry it): knurl shear on pi x 4.0 x 4.3 = 54 mm2: 0.23 MPa (0.46).
- Block to the two walls: chords 5.97 + 7.34 over 6.2 of height = 82 mm2: 0.15 MPa (0.30) shear.
- Outer wall in tension, all of it: 49.4 / 471 mm2 = 0.10 MPa; inner tube 49.4 / 339 mm2 = 0.15 MPa.
- Skin at the foot round's end, strips held at r 43 / 51 / 61 (line load 0.223 N/mm, m = qL/2 - q x): 0.4 / 4.1 / 8.7 MPa.
- If the 49.4 N is multiplied by 3 again, every figure is three times larger: walls and blocks still under 1.5 MPa, the skin 26 MPa
  at the worst holding (over 12). I read R4_joint's 45 N as already including the factor 3.

**50 N sideways, the neck itself:** 1,350 N mm at the trench floor; outer wall alone Z 7,794 mm3: 0.17 MPa; both tubes 0.11 MPa.

## 5. What was not run

- `r4_checks_joint.py --quick` run after the last change: 92 rows, 0 FAILED (`out/r4_checks_joint.txt`). The full run (sweep, keying,
  neighbours, J23/J25a): not run (10 min). J25a was measured in my own run instead
  (1.400 / 1.460, the same as before).
- `checks.py`, `export.py`, `renders_simple.py`, `order.py` (the order sheets are not regenerated; only the row text changed).
- The head in the working tree was being changed by another engineer during this job: the overlap run at 22:39 used the working
  tree's `puck_head.py`; the pictures used the committed `puck_head.py` (HEAD after 3797529) because the working copy built too
  slowly. The head's base floor, spacers, washers and screws are the same in both.

## 6. For the lead

1. Accept the open trench (the brief's first form). The base M-G01 covers it; the contact ring is shown in `neck_section_contact.png`
   and `neck_after_contact_above.png`.
2. Skin stress 11.3 MPa (est.) at the worst holding, limit 12, at the thin band r 38.7 to 40.8 (skin 1.20 over the r3 relief):
   accept, or ask for the top raised about 0.3 from the foot round to r 41 (out to nothing by r 43; outside only, the wheel and the
   inside unchanged; finger room about 9.4, est.). Brief 10.54 says the raised patch is no longer needed, so I did not add one.
3. `checks.py` still carries the r3/10.14 note for M-T01 ("the collar's four bosses became two lobes ..."), and `puck_checks.py`
   P6 measures the finger room on the grip sides against the 10.28 / 10.36 limits: both are other owners' files. The release STEP
   needs `export.py` re-run (the stray triangle prism leaves with it).
4. BUILD.md (another job): the assembly text should say where to set the upper lid down now that the triangle is gone (10.54 item 4).

## 7. Files

`proto/cad/p1/puck_top.py`, `params_r4_joint.py` (`R4["neck"]`; `neck_foot` raise keys and `index_mark` removed), `r4_checks_joint.py`
(rows JK-1 to JK-11 replace JC-F2; `line_z`, `neck_strip_moments`), `review/neck_ref/M-T01_inside_before_10.54.brep` (the reference for
JK-7), `order.py` (row text), `PARTS_PUCK.md` (M-T01 section), pictures `review/r4_png/neck_*.png`.

Pictures (each looked at), in `proto/cad/p1/review/r4_png/`: the founder's view, drum top alone, before / after
(`neck_before_founder_view.png`, `neck_after_founder_view.png`) and close-up (`neck_before_founder_close.png`, `neck_after_founder_close.png`);
the same view with the head on (`neck_before_with_head.png`, `neck_after_with_head.png`); the neck from the left at eye level
(`neck_before_left_eye.png`, `neck_after_left_eye.png`); sections through an insert and between the inserts (`neck_section_insert.png`,
`neck_section_between.png`, drum top drawn mid grey); the base's contact (`neck_section_contact.png`, `neck_after_contact_above.png`,
orange); from above with the head off (`neck_after_above.png`); the triangle's place (`neck_before_triangle.png`, `neck_after_triangle.png`).
