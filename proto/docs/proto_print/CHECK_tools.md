# Independent check of package "tools" (M-X06a hub spanner, M-X06b nut key, M-X10 practice block, M-X20 fit test)

2 December 2026, P-tools check. I did not design this package. Checked: `fdm/pkg_tools.py`, `HANDOVER_tools.md`,
`fdm/out/tools_report.txt`, `tools_parts.json`, the six STL files, the BREP solids and the pictures, against `DEFINITION.md` and
`LEAD_NOTES.md` (rulings 1 to 42). No model file was changed. My scripts and logs: `proto/cad/p1/fdm/out/check_tools/`
(`c1_static.py` spanner and key on the printed hub, nut and dome; `c2_thread.py` the fit-test ring screwed along the whole bolt;
`c3_spanner.py` spanner without the flange cone, shifted and lowered; `c4_fit_pics.py` fit-test sizes by sections and pictures from
above and below; `printcheck.json`; `*.log`).

**Verdict: the six files print as they are (no support needed, 0 printcheck faults), and the fit test can be printed first as it is.
The spanner and the nut key should not be printed before C-tools-1 to C-tools-4 are settled: the spanner's notch corners are sharp in a
loaded band, the key holds on only 1.6 mm of post, and no text says how one person holds the lid, the spanner and the key at once.**

## Findings

| Id | Severity | Part | What | Evidence | Proposed correction |
|---|---|---|---|---|---|
| C-tools-1 | MAJOR | M-X06a | **The notches' inside corners are sharp in the loaded band.** Rule 2.3 asks R0.5 or more in every loaded inside corner. Every notch corner of the spanner is a sharp vertical edge: the corners at r 52.05 and r 59.3, where the flank the block pushes on meets the band behind the notch. The only rounds on the part are the two R5 at the handle and the dia 6 hole. The band behind the key notch is 6.7 x 5.6 and is the part's highest stress (SPN-07: 15.5 MPa at 3 N m, limit 20). A sharp inside corner in PLA raises the local stress about 2 to 3 times (est.). | `c1_static.log`: 66 sharp vertical edges between r 47 and 62.5 (for example r 59.3 at 78.3 and 101.7 deg, r 52.05 at 77.0 and 102.5 deg); cylindrical faces of radius under 10 only at r 130 (R3, the hole) and r 67.4 (R5, the handle). `pkg_tools.py` lines 391 to 398: the notches are cut from polylines, with no fillet. | R1.0 in the notch corners at r 59.3 and r 52.05, and run SPN-02 again (0.356 now: there is room). Also widen the body ring to r 70 (band 10.7 wide): the stress at 3 N m falls from 15.5 to about 6.1 MPa (designer's own formula). The printed dome is at z -8.6 at r 70 (est., sphere R 172): far under the spanner. |
| C-tools-2 | MAJOR | M-X06a, M-X06b, hand-over | **The strength rows use 3 N m, but the text tells the founder to use "a firm one-hand pull near its end".** A firm one-hand pull is 50 N or more (est.); at the tongue's end (r 100.6) that is 5.0 N m. With the designer's own formulas: spanner band 26.0 MPa (limit 20), key tongue 4.6 MPa (ok), key post bearing 7.2 MPa (ok). Ruling 10 asks for a feel the founder can judge. The hubnut hand-over (assembly line 4) already gives one: stop when the hub's flange no longer turns on the dome when you twist the hub by its lugs. By my estimate (est.: PLA on PLA friction 0.35, thread at r 43.3, nut face at r 50) that stop is about 2.4 N m, under 3 N m. | Hand-over "Assembly" line 5; rows SPN-07, KEY-08, KEY-09; my hand calculation (awk) in this file. | Replace line 5 with hubnut's stop: "turn the key in short strokes; stop as soon as the hub no longer turns on the dome when you twist it by its lugs with your fingers". Make the spanner strong enough for 5 N m (C-tools-1: r 70 band). |
| C-tools-3 | MAJOR | M-X06b | **The key holds on only 1.6 mm of post. The hand pulls it 34 mm below the ring, so it will tip off unless it is pressed up hard.** The nut's posts end at z -12.0 and the key's top face is z -10.4, so they engage 1.60. The hole's 0.4 entry chamfer leaves 1.2 of straight hole on the post. Pushed up until it touches the nut, the key rises 0.371: then 1.97 engaged, 1.57 straight. A grip 45 mm along the 50 deg tongue is 34.5 mm under the ring top. At 3 N m (33 N) that is a 1.14 N m tilting moment. A 1.6 mm deep pin pattern cannot hold it. The key stays on only while the hand presses it up against the nut's roof with about 20 N (est., the moment over r 58). The hand-over says "pushed up onto the posts" and nothing more. r4's posts reached z -14.79. | `c1_static.log`: post section 5.000 x 5.000 from z -11.98 to -10.5; key hole 5.400 from z -10.8 down, chamfer to the face; "key can rise 0.371 until it touches the nut", contact at r 61.9, z -10.03 all round. KEY-06 = 1.60. | Lead to rule. (a) Text: "keep the key pressed up against the nut with the palm under its ring while you pull the tongue with your fingers; short strokes". (b) Better: hubnut lengthens the six posts so that 3 mm or more is engaged (that is hubnut's interface). Then KEY-06 limit 3.0. |
| C-tools-4 | MAJOR | hand-over, assembly | **No text says how one person holds the lid, the spanner and the key at the same time.** BUILD.md 25 puts the lid upside down in the bowl stand, and BUILD.md 26 puts the spanner on the hub "from above" and the key on the nut "from below". The tools hand-over (line 5) does not say where the lid is. The hubnut hand-over says "lid on its side, or a second person holds the spanner". The spanner only lies on the hub's flange cone (line contact at r 48.40) and stays only while the lid is dome-up. The key stays only while the hand presses it up (C-tools-3). With the lid dome-up on its seat ring on the table, the key's lowest point (z -59.96) is 13 mm over the table, inside the closed rim: it cannot be reached. | `c3_spanner.log`: nearest hub contact all round at r 48.40, z 1.98; `c1_static.log` key z -59.96 to -10.40; BUILD.md lines 25 and 26; HANDOVER_hubnut.md assembly 4. | Lead to rule on one posture and write it once, for example: "a helper holds the lid dome-up by the rim, with the spanner on the hub, its handle against the helper's hand; you turn the key from below". If no helper: the lid on its side with the spanner's handle pointing up. Then press the spanner onto the hub with one hand and turn the key with the other (C-tools-3 text). |
| C-tools-5 | MAJOR | M-X10 (and M-X20c) | **No hole to practise the rim's self-cut threads (dia 2.8, ruling 7) with the rim's flat-head screw.** The 12 rim screws (5a, flat head M3 x 8) cut their thread in dia 2.8 blind holes in bosses with a 1.20 wall. That is the largest group of self-cut holes in the lid. Ruling 22 allows each to be formed once, with no dry run. The practice block and the fit test have only dia 2.7 holes in thick walls (4.15 and 2.05), and practise with the socket-head 5c. So the founder forms the rim's 12 threads with no practice on that hole, that wall or that screw. | `pkg_rim.py` line 63 HOLE_FORM 2.8; LEAD_NOTES 7 and 22; BLK-03 and FIT-12 (2.7, walls 4.15 and 2.05); `tools_parts.json` fasteners of M-X10 and M-X20c (5c only). | Add to the practice block one copy of a rim boss: dia 2.8 blind hole, 0.4 x 45 lead-in, the rim's depth, wall 1.20. Practise with one 5a screw and the rim's text: "until the head sits, then one eighth of a turn". Add a row for its diameter, depth and wall. |
| C-tools-6 | MINOR | M-X20c, hand-over "How it must feel" 5 | **"An M3 x 8 then turns in by hand" into the M3 insert: the screw bottoms before its head seats.** The insert hole is blind, 5.8 deep, and the insert is 4.3 long (bought/fasteners.py). An 8 mm screw meets the floor 2.2 mm before the head sits. Turned on, it jacks the fresh insert up out of the PLA, and the founder then wrongly blames the hole size. | FIT-10: depth 5.80 blind; `bought/fasteners.py` line 125 (94459A130 4.3 long); hand-over line 5 of "How it must feel". | Use the M3 x 5 button head (5d, on the buy list): "turns in by hand until the head sits". Or: "an M3 x 8 turns in by hand four turns". |
| C-tools-7 | MINOR | hand-over, feel 4 | **"This is the play of the hub's lugs in the drum" is not true.** The test's lug (3.0, printed on the bed, top face free) runs in a 3.6 slot, 0.30 a side between printed walls. In the lid, the hub's lug runs in a window of its thickness + 0.8 between two faces that both lie on designed supports and sag up to 0.3 (ruling 29). A tight test lug does not mean a tight twist-lock, nor the other way round. Its correction text (outer-wall compensation -0.05) would also change every part's outer walls. | LEAD_NOTES 29; FIT-08 0.300. | Reword: "this tells you whether the free class (0.30 a side) between a layer-built thickness and a printed slot is right; the twist-lock has more room". |
| C-tools-8 | MINOR | M-X06b | **The key's holes are dia 5.4 (locating 0.20). The hubnut hand-over, the master, says 5.6.** The hand-over does not say why it differs. The key goes on and off at every nut tightening, so it is a part that is fitted by hand many times, not once. Shifted 0.15 in any direction, the key keeps 0.050 to the posts. With the posts 0.15 fat as well, there is no gap left (est. -0.10). | HANDOVER_hubnut "For the tools package": "holes in the key dia 5.6"; `c1_static.log` "key shifted 0.15 ...: dist 0.050" in all 8 directions. | Use 5.6 (free class 0.30) as the master wrote, or write the reason for 5.4 in "differs". |
| C-tools-9 | MINOR | hubnut / tools hand-overs | **The nut's six key posts have no 0.4 chamfer at their ends.** Both hand-overs (hubnut "For the tools package", tools KEY-06 text) say they do. The posts' ends are the nut's bed face, so the first layer squashes outward exactly where the key's 0.2 gap is. The key's own 0.4 entry chamfer lets it start, but the post's fat end then sits in the key's straight hole. | `c1_static.log`: post at 35 deg, section 5.000 x 5.000 at z -11.98, -11.9, -11.7, -11.6. | Hubnut adds the 0.4 x 45 at the post ends (its interface; it widens the gap). Tools corrects the KEY-06 text. |
| C-tools-10 | MINOR | tools_parts.json | **The print note says "about 30 min, est." for the fit test. Slicecheck gives 32 + 17 + 40 = 89 min**, and the hand-over says 1.5 h. BUILD_PROTO.md reads the json. | `tools_parts.json` M-X20a `notes`; `tools_report.txt`. | Note: "about 1.5 h (slicecheck), the three on one plate". The lead rules on open point 10 of the hand-over. |

## What I verified and found right

- **Rerun from a clean start** (`bash -c "ulimit -v 4500000; timeout 1500 python3 fdm/pkg_tools.py"`, 321 s): `package tools: 6 parts,
  0 FAILED` with the slicer and `check rows: 0 FAILED` (52 rows), the same values as the committed report. The six STL files are
  byte-identical to the committed ones (md5). The rerun changed only three timing lines in `tools_report.txt`; I put the committed file back.
- **Parts against the definition's list:** M-X06a, M-X06b, M-X10, M-X20 (as three files: a bolt, a ring and a plate, because
  `run_package` takes one solid per file; this is stated in the hand-over). None missing.
- **Printcheck on the STL files** (`printcheck.json`): 0 faults in all six files. No bridge, no ledge, no slope, no on-gap area and
  no island. None of the parts has a designed support, and none needs one. Bed areas: spanner 7631, key 3686, block 771, bolt 1033,
  ring 574, plate 1542 mm2. "Thin" 3.0 mm2 on the key (summed over 248 layers: the tongue's sloped end, est., not a functional face)
  and "fused" 0.6 to 1.4 mm2 on the ring, plate and spanner: negligible. One body per file. Size within 335.
  Key: its centre of mass (est.) is 19 mm from the middle of a 124 mm ring on the bed, so it will not tip. The tongue's underside is
  40 deg from the vertical.
- **Spanner on the printed hub** (own code): at rest at z 1.985 on the flange cone (line contact r 48.40 all round). Overlap 0 with the
  hub, nut and dome. 0.356 to the blocks above r 48.6 (as SPN-02). Shifted 0.15 in 8 directions (raised off the cone): 0.229 to 0.243,
  0 overlap. Lowered from 12 to 0 in 0.25 steps: 0 overlap. Lowered while shifted 0.3: no block contact. Play 0.47 deg each way
  (bisection to 0.01 deg; SPN-04 0.51 at 0.05). The blocks stand to z 8.3, so the spanner (z 1.98 to 7.58) bears over its full 5.6.
  1.822 from the printed dome. Only one way on: blocks at 90 / 205 / 330 deg, not 120 deg apart.
- **Key on the printed nut** (own code): overlap 0 with the nut, hub and dome. 0.200 to the posts. Hole 5.400 straight, 0.4 chamfer at the face.
  Wall outside each hole 0.92 at the face (z -10.41), 1.71 at 0.4 down (0.9 rule met). Pushed up to the nut: 0.351 to the dome (KEY-04 0.703 is
  for the key hanging at z -10.4). Posts dia 5.000 at 35 + 60k deg, r 58.
- **Fit-test thread, whole path** (own stepping, `c2_nominal.log`): the ring screwed from seated (z 3.2) up past the bolt's top
  (3.17 turns, 20 deg steps, 60 positions): 0 overlap at every step. The nearest distance is 0.350 all through the engaged length
  (0.200 at the seated start is the ring 0.2 over the flange). Turned the wrong way (+30 deg, -0.25): 22.1 mm3 overlap, so the
  stepping does follow the helix. One step (dz 7.5) gave no volume (OCC); its nearest distance was 0.353.
- **Fit-test thread, bolt 0.15 fat on its flanks** (`c2_fat.log`: bolt thread profile moved 0.212 out in radius, ring as printed; 41
  positions over 3.3 turns): nearest distance 0.138 at every sampled position (crest r 15.21 to the ring's root flat r 15.35), so it
  still turns. The boolean volumes of this run are not usable: OCC returned 4040 mm3 "overlap" at 0.138 distance, which cannot both be
  true, so I take only the distances.
- **Fit-test sizes by sections** (`c4_fit_pics.log`): pin 20.000 from z 11.6 to 16.8 (0.5 lead at the top). Holes 20.400 and 20.600
  straight from z 0.45 to 5.5, 0.4 chamfers at both faces. Slot 3.600 from z 1.0 up, 0.4 chamfer at the bed. Lug 3.000 thick
  (z 3.2 to 6.2) and 10.000 wide at r 21, 25 and 29. Block holes 2.70 / 1.75 / 3.60 with 0.35 bed and 0.25 top chamfers. Gaps: 0.20
  (locating), 0.30 (free), lug 0.30 a side: as FIT-06 to FIT-09.
- **Pictures:** the package's six pictures, and mine from above and below (`check_tools/png/*_above.png`, `*_below.png`). I looked at
  the key, the spanner, the plate, the ring, the bolt and the block. Flat bed faces, nothing hangs. On the plate, the slot block and
  the 20.6 boss stand past the plate's edge, but on the bed, so they are not overhangs.
- **Fasteners and inserts:** insert holes M3 4.1 x 5.8 (boss dia 8.0, wall 1.95) and M2 3.3 x 4.0 (boss 7.0, wall 1.85), both above the bought
  part's smallest boss in `bought/fasteners.py` (7.0 and 5.6). Self-cut M3 2.7 through 8 (plate) and 10 (block), M2 1.75 through 6 and 10, plunger
  3.6 through 10. Every fastener is on BUILD.md's buy list (5c, 5f, 5g, 5h, 5i) in packs large enough (50 inserts each).
- **PLA by hand** (designer's formulas checked, the same numbers at 3 N m): handle root 2.5 MPa, spanner band 15.5 MPa / 0.47 %,
  tongue 2.8 MPa across the layers, post bearing 4.3 MPa. At 5 N m: see C-tools-2.
- **Master faces:** the tools change no face of another package. The hub and nut BREP files the tools were drawn on (11:38 and 11:42) are the
  ones of hubnut's closing commit bcd55cc (11:54). The dome BREP is from 08:06, and the rim has not been committed since 08:42.

## Not checked

- The slicer's G-code was not opened, and no slicer run of my own (slicecheck numbers are the package's).
- The fit-test thread with BOTH pieces fat along the path (only the bolt was grown; the designer's FIT-03 covers both, seated only).
- No offset (grown) solids of the spanner, key or nut: the 0.15 cases are rigid shifts.
- The stress concentration factor at the spanner's sharp corners is an estimate. No break test.
- The bench posture (C-tools-4) is from the texts and the solids' sizes, not tried with a real lid.
- The fit-test ring's R1.0 at the lug root: the code drops it silently if OCC fails; I did not look whether it is there (the lug is not loaded).
