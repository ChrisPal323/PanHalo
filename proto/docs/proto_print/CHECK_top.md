# Independent check of package "top" (P-top check, 2 December 2026)

Checked: `proto/cad/p1/fdm/pkg_top.py`, `HANDOVER_top.md`, `fdm/out/top_report.txt`, `fdm/out/top_parts.json`, the STL files
`M-T02_hat.stl`, `M-FW02_fan-wheel.stl`, `M-T01_drum-top.stl`, the solids in `fdm/out/brep/`, the pictures. My scripts and logs:
`proto/cad/p1/fdm/out/check_top/` (`fits.py` + `fits_a/b/c.log`, `supports.py` + `supports.log`, `gap0.py` + `gap0.log`,
`printcheck.json/.log`, `pics.py` + pictures in `png/`, `rerun.log`). The designer's report before my run is kept as
`check_top/top_report_designer.txt`. No model file was changed.

**Verdict: do not print the drum top and the wheel yet; the hat can be printed.** Two of three parts still fail the printcheck (the
designer says so), the package's own command does not finish in its time limit, and the drum top holds the bed on 125 mm2 only.
Fits, clearances, master faces and strength are right where I measured them.

**Rulings 53 to 55 (14:45) came in while I checked** (read before my commit): the wheel becomes two pieces with no support (53),
the solid stair is accepted (54), the drum top gets ears on its column ends (55). So C-top-6 and the wheel half of C-top-1 concern
files that will be replaced; C-top-3 is ruled (my measured 125.4 mm2 is the baseline for "600 or more"); C-top-7 (c) is ruled.
C-top-4 (centring) still applies to the two-piece wheel: the cup and its screws do not change with ruling 53.

## Findings

| id | sev. | part | what | evidence | proposed correction |
|---|---|---|---|---|---|
| C-top-1 | BLOCKER | M-FW02, M-T01 | The package is not at 0 FAILED (definition 6.1). Wheel: 3 ledges 0.67 (limit 0.6) at the edges of the cup's vent holes, ON the bell seat, the face the motor's bell sits on (functional). Drum top: 14 ledges 1.05 to 1.20 on the skin's hidden underside, nine at r 51.4 (print z 8.0; at 13.7, 76.3, 103.8, 140.5, 171.7 deg and their mirrors), five at the 0.30 relief step r 40.8 to 41.2 (z 8.2); and the slicer draws one bridge line with 17.2 mm of air (limit 15, ruling 19) at z 8.2, r 53.8. Physically the drum top's ones are small droops on a hidden face; the wheel's are on its seat. | `check_top/printcheck.log` / `.json` (same STL as the designer's: same numbers); designer's `top_report_designer.txt` for the slicer line. | Wheel: a whole ring fin 0.3 outside each of the six vents (the designer's own plan). Drum top: a ring fin 0.3 outside the relief step (r 41.1) and an extra row of teeth along the r 51.4 contour; break the 1.5 corridors between the teeth near r 53.8 (my reading of the 17.2 line, est.). Run the package to 0 FAILED. |
| C-top-2 | MAJOR | package | The definition's command does not finish: `timeout 1500 python3 fdm/pkg_top.py` was killed at 1500 s (exit 124) with no report, no `top_parts.json`, no check rows. Building the three parts alone took 18 min (14:36 to 14:54, machine shared). The files it wrote are identical to the designer's (md5). | `check_top/rerun.log`, `md5_before.txt`; report files still dated 14:27 / 14:29. | Ruling 38: two commands, both stated in the hand-over: `--nochecks` (files, printcheck, slicer) and `--checksonly`. Note `--checksonly` rebuilds all three parts first (`main` calls every maker): load the BREPs instead. |
| C-top-3 | MAJOR | M-T01 | Bed hold: the part's own first layer is **125.4 mm2** (four column-end rings, about 31 mm2 each), not "4 x 42" (est.) as the hand-over says. A 123 mm, 20 mm tall part of 32 cm3 stands for its first 8 mm on four rings dia 8.4 at r 51.2; then the skin rests loose (0.2 gap) on 12 web sectors. A column knocked by the nozzle, or edge lift by warping, spoils a 516 min print. | `supports.log` "part on the bed 125.4 mm2"; picture `png/M-T01_drum-top_part_below.png`. | Lead to rule. My proposal: a designed one-layer disc dia 18 round each column end (four "ears", fused to the column, 0.3 clear of the web), cut off with a knife after printing; the joint face inside dia 8.4 is untouched. Or print with glue stick and watch the first 8 mm (hand-over says so; it is a risk, not a fix). |
| C-top-4 | MAJOR | M-FW02 | Nothing centres the wheel on the motor. The r4 H7 bore is gone (bore dia 2.1, free round the 1.5 stub); the two M2 x 3 heads (dia 4.0) sit on the edge of dia 3.6 countersinks (0.4 proud, as r4) in dia 2.2 holes: radial play about +-0.1, and PLA edges under the heads crush unevenly. 15 g (est.) off centre 0.1 = 1.5 g mm against r4's target 0.2 g mm: about 1 N rotating at 8000 rpm (est.), plus FDM and support marks. The text has no balance or run-out step. Between the bore and the countersinks a sliver 0.05 to 0.35 wide is left (z 14.0 to 14.3): it will not print as drawn (no function). | `fits_b.log`: floor along +x at z 13.7 / 14.0 / 14.3: material from 4.20 / 1.05-1.10 and 3.90 / 1.05-1.40 and 3.60; countersink r 1.8 at the face; cup screw heads z 13.20. | Countersinks dia 4.4 (as the hat's motor screws, r4 C-5), so the heads centre on the cone; assembly line: "spin the wheel by hand and watch its rim against a fixed pointer: if it wobbles more than about 0.3 mm, loosen both screws, shift, tighten". Lead to rule whether a balance check is wanted. |
| C-top-5 | MINOR | M-T01 / fan board | The raised pilasters (z 28.6 to 30.3, new) stand 0.20 in plan from the fan board's underside parts envelope (r 24.0, z 28.75 to 30.5) at 34, 163 and 348.5 deg; class to a bought part is 0.30. The board's holes are dia 3.4 for M3: moved 0.2 towards a pilaster the distance is 0.000. In r4 the zone was soft sponge 0.4 away. | `fits_a.log`: board envelope to pilaster 0.200; shifted 0.1: 0.100; shifted 0.2: 0.000 (three of four pilasters; 209.4 has no parts beside it). | Raised part of the pilasters (above z 28.6) with its inner face at r 24.5: 0.5 to the envelope; the board's rim (r 25.0) still lands on 0.5 of pilaster. |
| C-top-6 | MINOR | M-FW02 support | The eleven bay webs come out whole only along the blades: a straight pull 40 deg off radial (backward, along the exit angle) is free over 15.5 mm; every straight line from -40 to +35 deg is blocked. The remove text says "out of the rim ... may come out in two or three bits" and gives no direction. Otherwise sound: foot 163 mm2 on the plate with 0.2 gap, 38 to 41 mm2 of teeth at 0.2 under the shroud, plan clearance 0.289 or more, one piece each. | `supports.log` pieces 1 to 11. | Remove text: "grip each web at the rim with flat pliers and pull it out along the blades (the way the air leaves), not straight out". |
| C-top-7 | MINOR | M-T01 support | (a) Under the crown at r 48 to 52 the teeth's tops at print z 8.0 lie only 0.10 to 0.15 under the skin (about 11 mm2 per sector, 135 mm2 in all): less than one empty layer (ruling 21); whether the slicer lays the skin's layer on them depends on its rounding at mid-layer 8.1 (est.). (b) Least plan clearance support to part 0.275 to 0.278 in every sector at z 2.9 to 3.9 (rule 0.30; possibly facets of the round columns, not traced). (c) The solid stair under the 30 deg seam roof (open point 2 of the hand-over) touches only at 0.2 treads; it is outside the "fins" rule: lead to rule. Each sector piece pulls straight down out of the part (0 mm2 blocked) and carries 223 to 231 mm2 at 0.2: well under 1,000. | `gap0.log`; `supports.log` pieces 0 to 11. | (a) Take the web's top one more layer down where the skin's underside is within 0.15 of a tooth (stair_env rounding). (b) Keep cylinders round the columns at head r + 0.35. (c) Ruling. |
| C-top-8 | MINOR | hand-over, rows | Wrong or untestable numbers: hat "bed contact 1808 mm2" and wheel "4687 mm2" include the support feet (parts alone: 1413 and 4400 mm2); drum top "4 x 42 mm2 (est.)" is 125.4 measured; T-F08 FAILED is a broken probe (post top is 30.50: I measured it beside the hole); T-S05's wall is computed from parameters, not measured (rows that cannot fail, ruling 30). "Interfaces I changed: none", but the neck top (the head's master face) has new 0.5 x 45 lead-ins on its four insert holes: dia 5.1 at the face instead of r4's 4.0 (2.38 mm3 less material per hole in the band z 36 to 37, boolean against r4). The rule asks for the lead-in; it must still be listed. | `supports.log`, `fits_a.log` (post), `fits_b.log` MASTER rows. | Correct the hand-over; T-F08 probe at r 22.8; list the lead-ins under "Interfaces I changed" with a line for the head package (the insert flush, 0.2 of air round its rim). |
| C-top-9 | MINOR | assembly text | (a) Line 6 (inserts) must be line 1. (b) Line 4 presses the hat's crush ribs (0.15 nominal, up to 0.45 with both parts 0.15 unfavourable) with motor and wheel already on: the push goes through the PLA wheel and the motor's bearings, and the wheel (dia 80) hides the hat's flange. Hat first (push on its own flange), then the motor from below with its four screws from the neck side (the boss top is open through the neck bore dia 52 until the board goes on), then the wheel. (c) The motor screws (1.95 of PLA under the heads) and the cup screws (0.8 of PLA in the recess) clamp PLA onto metal: ruling 15's next-day check is missing. (d) BUILD 50's "shaft into the bore" no longer holds (the bore is free). | `HANDOVER_top.md` Assembly 1 to 7; my push-in path row: 0 overlap outside the ribs. | Reorder and add the two sentences; see C-top-4 for the run-out check. |
| C-top-10 | MINOR | process | The designer's last commit 9a9e0d0 contains another package's files (`fdm/pkg_cart.py`, `fdm/out/png/M-K01_basket.png`): LEAD_NOTES 3 (own files only). | `git show --stat 9a9e0d0`. | The lead checks that the cart engineer's work in that commit is what the cart engineer meant to commit. |

Count: 1 BLOCKER, 3 MAJOR, 6 MINOR.

## What I verified and found right (my own code on `fdm/out/brep/` and the STL files)
- **Reproduction**: the package builds the same three STL and BREP files (md5 identical). Parts list complete; M-FW03 and M-FW05
  absorbed into M-FW02 with a stated reason; BP-42 pads left out as definition 4 allows.
- **Hat in the drum top**: opening r 26.21 between ribs, all round in 3 deg steps at z 25.7 / 26.3 / 26.9; flange r 25.90: 0.31 a
  side. Three ribs, 0.0946 mm3 each into the flange (0.2839 in all; nothing else overlaps). Key 3.0 in notch 3.8: 0.40 a side; key tip
  to notch floor 0.50. Push-in path from 3.0 below to home in 0.1 steps: 0 overlap outside the ribs; hat shifted 0.15 in 12
  directions: 0. Flange top z 27.00 against all four pilaster undersides z 27.00 (hard stop); pilaster tops z 30.30, board underside
  30.50; posts top z 30.50, holes dia 2.70, wall 1.90; posts to pilasters 1.75.
- **Motor and screws**: motor (bell dia 26.6, stub 4.2 worst) 0 overlap with hat and wheel; pocket 0.50 a side; cup bore 0.70 a side;
  seat z 14.79 / 14.80; motor screws and cup screws 0 overlap. Fan-board M3 x 5: through board 1.0 and washer 0.5, 3.5 engaged in the
  dia 2.7 post, tip z 27.0 over a through hole (no bottoming), wall 1.90 (ruling 7 needs 1.35). Lower drum's M3 x 8: insert 4.3 long
  z 17.0 to 21.3, tip 21.3, hole floor 22.8 (my probe), tip room dia 3.4 to 23.5. Head base M3 x 8: tip z 33.3 (head hand-over),
  neck hole floor 31.2 (my probe), solid block below it down to the skin (z 25.56).
- **Inserts**: column holes r 2.05 (dia 4.1) at z 20 and 22.7, lead-in r 2.50 at z 17.05, wall to the column outside r 4.20: 2.15;
  neck holes r 2.05 at z 34 and 31.3, walls 2.91 inside and 2.19 outside along the radius. All 1.6 or more (definition 2.6).
- **Wheel clearances**: 12 steps over one blade pitch: drum top 1.525, hat 1.500, printed lower drum 1.300. Unfavourable: 0.85 up
  (motor H 12.8 and +0.15) drum top 0.710, hat 0.650; 0.45 down (H 13.8 and +0.15) lower drum 0.850; 0.25 sideways in 8 directions
  drum top 1.397, lower drum 1.162. To the printed pilot sleeve 3.47, guard 2.76, cap 5.17, hub 9.80, nut 14.78; cup screw heads to
  the guard 3.57; shaft stub to the guard 1.23.
- **Drum top on its neighbours**: 0 overlap with the printed lower drum; column ends at z 17.00; the lower drum 2.6 from each column axis
  ends at z 16.7 (its 0.3 relief for the insert's lip, as its hand-over says); printed head base 0 overlap, touching the neck top; latch bolt
  1.60; latch zone (r 29.5 to 33.7, 170 to 222 deg, above z 37.0): 0 mm3 printed and r4. Neck top z 37.0 band against r4: only the
  insert lead-ins and the sharp block corners inside the trench differ (C-top-8; the R0.5 refusal is in the hand-over).
- **Air path**: open area of the cylinder sections r 45 / 52 / 55.5 (z 10 to 30) between the printed lower drum and the drum top:
  printed 4858 / 5419 / 5976 mm2, r4 drum top 4858 / 5413 / 5976 mm2: the filled hollow over the seam lip takes nothing away.
  Designer's wheel exit 98.8 % of r4 (T-W04) not re-measured.
- **Supports**: hat web one piece, 123 mm2 at 0.2, plan clearance 0.293, drops out downward (0 blocked). Cup web 147 mm2 at 0.2,
  0.294. Drum top: 12 sectors, each on the bed (395 to 414 mm2), 223 to 231 mm2 at 0.2, drawn straight down free; four pilaster combs
  on the bed, plan 0.302. No support face nearer than 0.15 except C-top-7 (a). No support taller than 9.8: no ties needed.
- **PLA, by hand**: wheel hoop rho w^2 r^2 = 1240 x 837.8^2 x 0.040^2 = 1.39 MPa at 8000 rpm (20 allowed); blade 1.2 x 8.5
  fixed-fixed under its own centrifugal load 1.05 MPa (8 across layers): both as the designer's rows. Lifting the whole lid (10 N
  ruling 32, est.) by the head: 2.5 N per neck insert, column section above an insert 46 mm2: 0.05 MPa (8 allowed). No snap, arm or
  printed thread in this package.
- **Pictures** looked at: `png/*_above.png`, `*_below.png`, `*_part_below.png`, `*_supports.png` (made from the STL); the designer's
  pictures in `fdm/out/png/`.

## Not checked
- The slicer (PrusaSlicer) was not re-run: my clean run was killed before it; the designer's slicer numbers are for byte-identical
  files.
- Growth of the wheel's surfaces by 0.15 (only shifts of the whole wheel); the crush-rib press force (est. "firm push", not computed).
- The cause of the r 51.4 ledges and of the 17.2 mm slicer line is my reading, not traced in the code.
- The fan board 0.1 lower against the head package's parts above the board (hand-over open point 7); the motor's bell-face screw
  depth and raised centre (bought part, UNCONFIRMED in r4, unchanged here).
- Dynamic balance, motor temperature in a PLA hat, print times.
