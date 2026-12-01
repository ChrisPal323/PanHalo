# Release r4: final independent check (V-final, 1 December 2026)

What was checked: the release as the founder receives it. The assembly STEP in `proto/cad/p1/out/P1_assembly_r4_step.zip`
(the lead's re-export of 01:36), the order tree `proto/order/`, the purchase list, the guides and START_HERE, against the
founder's notes (`HANDOFF.md` section 1) and the rulings (brief 10.15 to 10.47). I took no part in the design, the model or
the documents. Every number below was measured by me on the exported files unless it says otherwise.

**How.** The zip was unpacked into a scratch folder and read with the OCCT XCAF reader (the reader CAD viewers use),
`check/final/vf_readback.py`. Every part was saved from that read-back and **all pictures and ray tests use the read-back
shapes and colours**, not the model's code (`vf_pictures.py` draws them with `renders_simple.draw`). Scripts, their text
results and the pictures are in `proto/docs/r4/check/final/`. I opened every picture I name here.

Words: (est.) = an estimate; UNCONFIRMED = nobody has confirmed it; "ray test" = straight lines from points on a part out
into the open: a line that meets no other part (the glass counts as see-through) means that point can be seen from outside.

**Not re-run by me (on purpose):** the full `checks.py` (the lead's run on the final model started 01:44 to 01:46; its
result is the record). The known items of `LEAD_NOTES_release.md` ("For the final check and the final corrections") are
not repeated below as new findings.

## 1. The founder's notes, sentence by sentence

| # | The founder wrote | What was done | Where it shows / what I measured | Verdict |
|---|---|---|---|---|
| 1 | "For the order cart i need the EXACT link for the parts" | Every purchase line has a product-page address (Amazon `/dp/<ASIN>`, `mcmaster.com/<number>/`, shop item pages) and an alternate | `order/PURCHASE_LIST.md` lines 1 to 32. **No page was opened from the design machine**; each line says so ("search result only") | **Partly**: exact addresses, existence not seen on the page; "check before you pay" covers it |
| 2 | "for screws link the exact mcmaster part and quanitity" | 9 McMaster numbers with use, pack, packs (lines 5a to 5k, 8); three sets are not McMaster by ruling (10.23 item 4, 10.45 item 2: set screw 6a, M2 x 4 and M2 x 3 countersunk 6b, 6c) | Counts agree in all four places (section 3, "fasteners") | **Fixed**, except the three ruled exceptions |
| 3 | "for amazon link the actual product and make sure it exists and makes the most sense" | Amazon lines name the ASIN and the variant to pick | Pages not opened (as row 1) | **Partly** |
| 4 | "like for the motors ... a nice 4 pack of them for 38" | The four-pack is very probably another maker's motor, 1.0 mm shorter; it is line 1b, an option with three ruler checks; the boxed note in ASSEMBLY.md (U1 to U3); the design stays on the FlyFishRC Flash 2004 | `PURCHASE_LIST.md` lines 1, 1b; brief 10.25 | **Answered**; which motor the founder saw is UNCONFIRMED (the lead asks for the link) |
| 5 | "The button on the top should be reworked ... if stored in a drawer ... make it smaller" | r3's MJF cap dia 47.4 is replaced by a sealed black TPU insert: visible disc dia 24, face dia 12 | Measured on the STEP (`vf_button.txt`): face z 54.10, flexing ring z 54.25, cap top z 54.60: **face 0.50 mm under the top**. Pictures `27_head_top_full.png`, `14_head_front.png`. A 10 mm ball still reaches the face; the 0.6 s hold and the 45 min auto-off protect it (firmware not written) | **Fixed in the model**; drawer protection depends on firmware that does not exist yet |
| 6 | "make sure the button feels good, it looks like right now it would wobble around" | No gap round the button (sealed insert); click on the board's 1.6 N switch, about 2 N (est.) | The definition's own estimate is 2 to 10 degrees of tilt under an off-centre press (R4_head, "Wobble"), with a home-print pass / fail test that is **not in VERIFICATION.md or the order gates** (finding F9) | **Partly**: nothing built; wobble UNVERIFIED |
| 7 | "The LEDs should look more like ... the V2 design review, like that lightup chamfer ... shouldnt cost extra" | Lit 45 degree chamfer in three white segments (right, left, front; back dark); no slits on top; all 18 LEDs white (parts-list change, no cost); tray and segments home-printed in white PETG | Pictures `27_head_top_full.png`, `13_head_left.png`, `14_head_front.png`: reads as one black puck with a white chamfer band. 18 white LEDs in the STEP | **Fixed in looks.** Evenness only estimated (finding F10) |
| 8 | "We need to do a better job of hiding bolt heads ... we should not be able to see them" | Rim screws from below under the red silicone; caps M-F05 over the column screws; heat-set inserts; head closed by a twist without screws | **Ray test, lid as exported:** 101 fastener solids (every screw, washer, insert, plunger, steel sleeve and spacer), 40 points each, 160 directions (`vf_rays_A.txt`): all hidden except the clamp nut's lock screw. **But a test by lines from the viewer (`vf_plunger_view.txt`) finds the three ball plungers seen through the fresh-air inlet from 4 to 10 deg below its level**: the point test had missed them (narrow window). Pictures `25_lockscrew.png`, `30_plunger_inlet.png` | **Partly**: two kinds of bright stainless end still show (F1, F2) |
| 9 | "in the STEP file make sure you model the exact bolt you use for assembly" | Every bought fastener is a named solid with its McMaster number | Sizes measured on the read-back solids (`vf_fastener_dims.txt`), e.g. 92125A128 dia 6.00 x 8.00 overall; 92855A309 head 5.50, 10.00 overall; 91292A112 5.50, 11.00; washer 7.00 x 0.50; insert 94459A130 4.70 x 4.30; 92125A052 dia 4.00 x 6.00 | **Fixed** (naming nits, F12) |
| 10 | "also the PCB is not color accurate so please fix this too" | Head board white mask (ordered white: brief 10.31 item 7), fan board green, gold pads, parts in their colours; white print not drawn (10.27) | Read back: head board (0.93, 0.91, 0.86) with 74 gold pad solids (0.85, 0.68, 0.25); fan board (0.09, 0.40, 0.19) with 94 gold solids; chips black, WAGO terminals white, USB shell metal, LED lens pale yellow | **Fixed** |
| 11 | "The exhaust lip ... has the trapped nuts showing ... do like heated inserts ... include the exact one ... in the BOM" | 8 x 94459A130 (columns 4, collar 4) and 4 x 94459A120; tips 92160A227 / 92160A311; no nut in the model | Ray test: 0 of 480 insert points and 0 of 160 column-screw points seen. Picture `22_seam.png` (into the seam at the column, fasteners drawn red): black nylon only. Purchase lines 5g, 5h, 5j, 5k | **Fixed** |
| 12 | "Lets improve the way the upper lid twist and locks into place too" | Three solid blocks with 3.0 mm lugs on the hub, closed claws, three ball plungers for the click and no play, one wide block (one way only), about 30 degrees | Joint rows (80, 0 FAILED in `out/r4_checks_joint.txt`, not re-run by me). The plunger's force and the twist torque are estimates (85015A46 data UNCONFIRMED) | **Fixed in the model**; nothing built |
| 13 | "the tabs ... are absouletly gonna break, these need to be super rigid ... not too hard to twist apart" | Lugs and feet 3.0 mm, stop faces 8.9 mm2, rigidity 0.20 mm or less at 50 N (est.); twist up to 1.0 N m (est.) | Not re-measured by me (the joint's check and audit did) | **Fixed in the model** (est.) |
| 14 | "make this gap that lets air in more intentional, right now it just looks like a missing gap on the bottom" | The drum's foot over one even black base (black G1, hub's bevelled base ring) | Pictures `18_inlet_glass.png` (1 deg up), `02_cook_side.png`, `04_low_0.png`: one even dark band, no gasket edge. **From 4 to 10 deg below the gap's level the plungers' stainless ends show in it** (F2); **the foot's edge itself is 0.36 to 0.6 mm thick** (F3) | **Partly**: looks intentional from above its level; F2 and F3 |
| 15 | "cannot have glass fiber near food! ... filters need to be reasonably safe" | Filtrete MPR 1900 media (polypropylene by 3M's US listing), product-grade glass-free media by sample; carbon closed by stainless cloth on both faces, after the filter; aerogel gone (silicone sponge) | No glass, mineral or aerogel line left on the purchase list (searched); lighter test in `FILTER_CARTRIDGE.md` 3.2 proves the media on the bench. Wording F11 | **Fixed** |
| 16 | "The rubber plug for the usbc port looks good but when its removed you can see inside the PCB" | Closed black shroud round the socket; cover out | **Ray test, cover out:** 95,850 parallel lines through the opening from 25 directions (`vf_rays_B.txt`): they end on the cap, the base, the socket (9,339), the drum top (160, black) or outside; **14 lines reach the bare board, all at x -3.58 to 3.58 mm, inside the 10 mm marker strip** that the guide blackens (ruled 10.44 item 1). No part, wire or the pack. Pictures `15_usb_open.png`, `16_usb_open_side.png` | **Fixed** (the strip is closed by marker, as ruled) |
| 17 | "overall just make sure parts are structurally sound and actually required" | Each definition lists deleted parts (15 deleted) | My wall scan of 26 made parts (`vf_thin*.txt`): F3, F6, F7 | **Partly** |
| 18 | "For PCBs make sure all the models are generated and if they dont have a model look at the drawing and make it!" | Boards package: a body for every placed part | 186 board leaves in the STEP, every one coloured and valid; I did not re-count against the parts lists (the boards check did) | **Fixed** (per `boards_check.md`; count not re-verified by me) |
| 19 | "Make sure again the parts that get dirty are cleanable" | `guide/CLEANING.md`: a row for every item of 10.16 item 6 with how it comes off and how it is washed | Ruled P1 exceptions: fan wheel and drum inside (founder opens the drum, 10.34 item 2), inlet guard wiped in place (10.43 item 4), the hub's inner air passage (rule: fan on until the lid is off) | **Partly** (ruled exceptions; product items recorded) |
| 20 | "and that we can make replacment filter cartirages and what that looks like" | One-piece cartridge M-C10 with its tools; making procedure with pictures (`guide/FILTER_CARTRIDGE.md`); the product's cartridge described | Three cartridges' frames ordered (4 frames, 4 grids) | **Fixed** (none made yet) |
| 21 | "Also definitly need to remove the visible bolt heads espically around the rim!" | 12 x 92125A128 from below, under the opaque red S1; top ring's face unbroken | Ray test: **0 of 480 points** of the twelve rim screws seen. Pictures `20_rim_low.png` (one band, the breather dash by design), `29_rim_below_green.png` and `09_below_red.png` (fasteners green: none) | **Fixed** |
| - | Standing wish: "Cant be taller than review page" (133.0 at most) | - | Read back: highest point z 54.600 (head cap), lowest z -73.000 (S1, the seat plane): **127.60 mm**. Worst case 132.80 with the design glass is the model's figure (not re-measured) | **Met** |

## 2. Findings

Classes: BLOCKER = must be corrected before anything is ordered; MAJOR = against a founder's note, a ruling or the process
rules, correct before release unless the lead rules otherwise; MINOR = wording, colour, file hygiene.

### F1. MAJOR: the clamp nut's lock screw shows through the glass
- **Evidence.** BP-50(lid), the M3 x 6 dog-point set screw (A2, bright), stands about 1 mm out of the nut's lump below the
  glass (z -11.9 to -5.9, at x -22, y -37). Ray test (`vf_rays_A.txt`): 6 of 40 points on it can be seen; the fine sweep of
  low directions (`vf_rays_low.txt`): 11 of 30; lines from the viewer (`vf_view_scan_part1.txt`): seen from 12 of 54
  views, fully (12 of 12 lines) from straight across (elevation 0) at azimuth 180 to 240, i.e. from the cook's left-front,
  at the height of the dome's side. Picture `25_lockscrew.png` (glass not drawn, screw in red) and `18_inlet_glass.png`
  (with the glass: a bright stub under the dark lump, at the left). The guide (L12) even says "the screw stands about 1 mm out of its lump". Against brief
  10.18 item 1 ("no ... screw end is visible ... from any outside direction") and founder's note 8. It is an r3 detail no
  r4 package owned.
- **Correction proposed.** In the nut M-H02 (r3, machined, not yet ordered): a counterbore under the lump so that the screw's
  back end sits 0.5 mm or more inside the lump when set (or lengthen the lump downward by 1.5 mm); the guide's L12 check
  becomes "the screw's end is inside the lump". Re-run the ray test on BP-50(lid). If the lead prefers not to touch M-H02:
  a dot of black RTV over the screw end at L12 (it is a wet place, so no black-oxide screw), and say so in the guide.

### F2. MAJOR: the three ball plungers show through the fresh-air inlet from a low angle
- **Evidence.** `vf_plunger_view.txt`: for each plunger, views from every 10 deg of azimuth at elevations -10 to +2 deg,
  orthographic lines from outside into the **whole** read-back lid (glass see-through) aimed at its lower end. Lines end on
  the stainless plunger body or ball from 9, 16 and 14 of the 360 views (all at 4 to 10 deg **below** the line of sight's
  horizontal, i.e. the eye a little lower than the inlet, e.g. beside the lid on a counter; the lines run nearly
  tangentially under the drum's foot, over the glass, along the under-skirt path). Up to 29 of 231 lines of a 6 x 3 mm
  window per view. Picture `30_plunger_inlet.png` (fasteners green). My point-sampled ray tests (`vf_rays_A.txt`,
  `vf_rays_low.txt`, `vf_rays_plunger.txt`) reported the plungers hidden: their sampling misses a window this narrow, so
  **a "0 visible" from a point test is not proof**; the joint's JC-F12 rows and the head's ray rows have the same limit.
  Against 10.18 item 1 ("looking into the fresh-air inlet") and the founder's note 8; 10.17 item 4 names "at or above the
  level of the glass", which these views are just below.
- **Correction proposed (lead to rule).** (a) A black cap on the plunger's lower end is not possible (it is the detent);
  (b) a low black lip on the hub's bevelled base ring under the foot's inner edge, high enough to cut lines below about
  4 deg (est. 0.5 to 0.8 mm), with the under-skirt path's area re-measured (rule: within 2 %); or (c) accept with the
  reason (seen only from below the inlet's level, a few degrees wide) and say so in START_HERE. Whatever is chosen, re-run
  `vf_plunger_view.py` on the new export.

### F3. MAJOR: the lower drum's foot edge is 0.36 to 0.6 mm thick all round
- **Evidence.** `vf_foot.txt` (horizontal lines through M-FW01 at 180 deg, read-back solid): the skirt's wall is 1.50 at
  z 3.0, 1.10 at z 1.5, 0.85 at z 1.0, 0.70 at z 0.7, 0.55 at z 0.45 and **0.36 at z 0.32**, just above its bottom face
  (z 0.30); the inner face tapers from r 60.0 to r 61.0, the outer face is r 61.5. The wall scan finds it at every angle
  (106 places, `vf_thin_big.txt`). MJF's rule in `fits.PROCESS` is 1.0 mm; this place is not among the listed exceptions of
  brief 10.45 item 5. It is the edge the founder looks at in the fresh-air inlet, and the edge the upper lid stands on when
  it is set down on a counter: PA12 this thin can chip or fray. The shape is r3's (R4_joint keeps "skirt edge z 0.30 and
  dia 123 untouched").
- **Correction proposed.** Keep the outside (r 61.5, z 0.30, 10.15) and move the inner taper's lower end from r 61.0 to
  r 60.5, so that the wall is 1.0 mm or more down to the bottom face (a 0.2 mm round on the outer corner stays). The
  under-skirt throat at the foot's inner edge (18.47 cm2) then changes by about 0.8 % (est.; the rule allows 2 %): the joint
  row that measures it must be re-run. Or the lead lists it as an accepted exception with the reason.

### F4. (Not new) the lead's known items are still open
The guide's practice row ("2 + 2 + 1"), its fan-board screw row ("UNCONFIRMED: r3 part"), the tools sentence, the file note
for the cap's lands, the head pictures (renders and `guide/img`) and RELEASE_r4's numbers (e.g. "8 McMaster numbers",
"93475A210 ... 4", 12.4 MB, 69.3 MB) are as `LEAD_NOTES_release.md` lists them: I looked, they are still uncorrected.

### F5. MINOR: the assembly guide's step references
- **Evidence.** `guide/ASSEMBLY.md` fastener table: "Ball plungers (U10)"; the plungers are U12 (U10 is the hand tie-offs).
  The purchase list's lines 5a to 5i and `out/fasteners_r4.csv` name the model's step ids (L7b, D4a, D4b, D5, B4, C0, C1,
  C4, A2 to A4, H0) which do not exist in the guide (it uses L8, I1 to I3, U1 to U17, H0 to H9). U17 still says "whether
  the integrated model already carries them was not checked here": **it does** (four M-F05 caps, black, read back). After
  H9 the guide says "The closed cap keeps about 0.3 mm of side play (... the lead rules whether crush ribs are added)":
  stale since brief 10.44 / 10.46 (four crush lands, side play 0.00).
- **Correction proposed.** Table row to U12; a column "guide step" in the purchase list (or the guide's ids in
  `asm_step`); delete the U17 parenthesis; replace the side-play sentence with the line of 10.46 item 1 (known item 4).

### F6. MINOR: walls under the process rule that no ruling lists (measured on the read-back solids)
Method: from each mesh triangle a line goes inward; a face that looks back within 30 degrees gives the wall
(`vf_thin.py`; on curved faces the mesh can read up to about 0.05 mm thin, so only clear cases are listed):

| Part | Thinnest | Where | Rule | Comment |
|---|---|---|---|---|
| M-G08 window segments (PETG, home print) | **0.28** | segment ends, (31.9, +-22.3, 52.6) | FDM 0.8; ruled 0.45 in the gaps | a feather end a 0.4 nozzle cannot print; harmless to light, but not as ruled |
| M-G06 light tray (PETG) | **0.08 to 0.13** | webs between two windows of the 0.4 sheet, e.g. (7.2, 11.2, 52.1), (-30.1, -16.8, 52.1) | sheet 0.4 ruled (10.38 item 2) | slivers that will not print; harmless |
| M-F05 screw caps (MJF) | **0.65** | under the knife-tip groove | MJF 1.0 | the groove is where a knife levers the cap out; eight are ordered |
| M-G07 USB cover (TPU) | 0.44 | lower edge, (+-2.8, 38.9, 42.9) | TPU 0.6 (est.) | flexible part; listed for completeness |
| M-G09 latch bolt (MJF) | 0.92 | stop lug, (-33.0 to -33.9, +-2.4, 39.8) | MJF 1.0 | loaded part (the cap's hard stop) |
| M-C10 cartridge frame (MJF) | 0.96 | r 68.8, z -24.7 (lip seat) | MJF 1.0 | 0.04 under |
| M-G01 head base (MJF) | **0.009** | a sliver at (4.62, 29.1, 48.58), beside the USB shroud's back fin | - | a boolean remnant in the order STEP; remove it |

- **Correction proposed.** Remove the M-G01 sliver (file hygiene of an order file). For the rest: correct the M-G08 ends and
  M-F05 groove if it takes minutes, otherwise the lead adds them to the list of 10.45 item 5 with these numbers.

### F7. MINOR: the grip ribs may come out faint
The ribs on the head cap are 0.25 mm proud and 0.70 mm wide (measured: 0.70). MJF's surface is about 0.1 mm rough (est.);
an embossed detail of 0.25 is near what the process shows. UNVERIFIED by anybody. Proposed: ask JLC3DP in the same
question list as the 0.8 skins, or accept with "may be faint" in the order guide.

### F8. MINOR: colours that do not match what is bought
- BP-42 pilaster pads are red in the STEP; purchase line 13 buys a **black** sponge sheet.
- G2 nut gasket, G6 band, S7 spring ring and the six S4 pads are dark grey in the STEP; they are cut from **translucent /
  clear** silicone (lines 10, 15). G2 lies under the glass and can be seen through it.
- Proposed: `part_style.py` colours as bought (pads black; G2, G6, S7, S4 the translucent grey of S2, S3).

### F9. MINOR: the button's off-centre (wobble) test is not a gate
`R4_head.md` "Wobble": a home-print pass / fail test before the cap is ordered (press 3 mm off centre: it clicks, the far
edge stays below the head's top). It is not in `VERIFICATION.md` nor in the order guide's gate L (which has only the light
bench test). START_HERE says the button "cannot wobble". Proposed: add the test to gate L and change START_HERE to "is
tested for wobble with a home print before the cap is ordered".

### F10. MINOR: the lit chamfer's evenness is weaker than the papers read
The estimate (HANDOVER_head 1) comes from one Monte Carlo model: two seeds of one case differ by up to 0.4 in the ratio, so
the chosen 1.88 is 1.5 to 2.3; with duller whites it is 2.61, with 1.1 mm LEDs 1.98; the front segment is 2.86 (D14's
place). The founder's aim (10.19 item 3) is about 2 to 1: the sides meet it only on the favourable side of the noise and
the front does not. Accepted by 10.38 item 3 with the bench test as the gate. Proposed: state it in START_HERE as "about 1.5
to 2.5 to 1 on the sides, about 3 to 1 at the front, est." and make the graded front segment (W5, 1.41) the bench test's
first print, not a later tuning.

### F11. MINOR: claims stronger than their evidence
- Purchase line 18: "polypropylene fibres, no glass fibre (maker's statement, R12)". R12 shows 3M's US listing (a 4 in size)
  says polypropylene and the 1 in Canadian listing says polyester; no source says "no glass fibre" in words. Proposed:
  "3M lists polypropylene (or polyester for some sizes); the lighter test (FILTER_CARTRIDGE 3.2) proves no glass".
- START_HERE item 1 "every screw and insert is one McMaster-Carr part number" and item 6 "every screw ... is the bought
  McMaster part": the set screw and the nine M2 countersunk screws are not (ruled exceptions). Item 3 "cannot wobble": F9.
  Item 5 / 8 "no visible bolt heads ... nothing visible": F1, F2.
- START_HERE "Status (1 December 2026)" still says the corrections, the assembly STEP, the order package and the purchase
  list's fastener lines are "being finished": stale.

### F12. MINOR: names and tags in the STEP and the files
- The three non-McMaster sets are named only "BP-59 motor screws", "BP-59 cup screws", "BP-59 clamp screws" (no size); the
  others carry size and number. Proposed: "M2 x 4 countersunk ISO 10642 A2 (not McMaster, 10.23 item 4)" and so on.
- The fan-board screws changed in r4 (92095A177 + washer, brief 10.45) but their file is still
  `P1_BP-16_fan-board-screws_r2.step`.
- The button head 92095A177 reads 1.51 mm high in the model (ISO 7380: 1.65); 0.14 mm, no effect on fit.

### F13. MINOR: carbon fines
10.16 item 1 bans materials that shed dust. The stop-gap carbon pad (line 19) and the honeycomb (line 19b) can shed fine
carbon; the 40-mesh cloth (0.38 mm openings) does not hold dust. They sit after the particle filter, so the air carries
fines up and out of the seam, not onto the food (est.). Proposed: one sentence in FILTER_CARTRIDGE (shake the disc over
paper before fitting; carbon is after the filter) so the founder knows it was considered.

### F14. MINOR: with the upper lid twisted off, bright steel shows on its underside
Picture `24_upper_below_red.png` (upper lid alone from below, fasteners green): the three plunger balls (the detent, by
design); a thin crescent of each column screw / sleeve beside its black cap M-F05 (dia 6.6 cap with ribs in a dia 7.0
pocket); and, through the inlet guard's holes, the wheel's two cup screws and three clamp-ring screws. Brief 10.18 item 1
allows only black screws, flush, on faces seen with the upper lid off. Proposed: accept with this sentence (they are
stainless because the place is wet, 10.23 item 3), or close the caps' gap (ribs on a dia 6.9 disc).

## 3. What I verified as correct

- **STEP:** the zip opens (one file, 70.4 MB); 253 named parts, 1,050 solids, **every solid valid** (BRepCheck on the
  read-back); every part has a name and a colour; **only the glass is see-through** (alpha 0.35); groups Lower lid (26),
  Upper lid (41), Boards and wiring (186); 18 white LEDs on the head board. Height **127.60 mm** (z 54.600 to -73.000).
- **Fasteners, one count everywhere:** model (read back) = `out/fasteners_r4.csv` = purchase list = guide table: 12 rim
  92125A128, 1 set screw, 4 column 92855A309, 4 collar 91292A112, 3 fan-board 92095A177, 7 washers 93475A210, 4 M2
  92125A052, 9 M2 countersunk (4 + 2 + 3), 8 M3 inserts, 4 M2 inserts, 3 plungers; 37 screws. Caps M-F05: 4 fitted in the
  model, 8 ordered.
- **Hidden fasteners (ray test, 101 solids, 160 directions; and with the USB cover out):** all hidden but F1 and F2 (with
  the limit stated in F2). The rim screws, the column screws under their caps, every insert, the collar, tray and
  fan-board screws, the motor-side screws, sleeves and spacers: no line found. The latch bolt is seen through its dia 2.0
  pinhole (black nylon, by design: 10.38 item 1); the black plunger plugs M-F04 can be seen in the seam (black nylon).
  Lines from the viewer (the method that found F2; `vf_view_scan_part1.txt`, `vf_view_scan_2.txt`; elevations -10 to 45 deg,
  azimuths within 60 deg of each part's outward side, 0.5 mm grid): a column sleeve, a column screw, a column insert, a
  motor screw and a fan-board screw are seen from **0** views. Not every solid was scanned this way (time).
- **Open USB port:** as row 16 above.
- **Key access, ten steps of the guide in its order** (`vf_access.txt`; only the parts fitted by then present; 9 lines per
  screw along the key's path): L8 rim screws, L12 lock screw, U1 clamp-ring, U2 cup, U3 motor, U8 fan-board, U12 plungers,
  U16 column screws, H2 collar screws, H5 tray screws: **every path clear for 100 mm**.
- **Order tree:** each of the 44 made parts of `PART_LIST.md` has its STEP and order sheet in `proto/order/`; every
  machined and sheet part also its PDF (and DXF for sheet); printed parts need no drawing. Every STEP in the order tree is
  byte-identical to `out/step/`. The machined parts' drawings (01:05) match: no machined STEP changed at the 01:36
  re-export (only its date line).
- **Guides:** no deleted part named (searched "nut" (only the clamp nut and its key), "slit" (the rim's breathing slit
  only), "aerogel" (only as "replaces r3's aerogel"), "glass fibre" (only as forbidden), "kit" (only the soldering-iron
  alternate), M-C04, G7, G8, BP-18, M-X04, light arcs, cap screws, post nuts, MERV, magnet, thermostat (only the J3 tie-off).
- **"Confirmed" in the papers:** the purchase list never calls a line confirmed that was only seen in a search; its
  "Confirmed" column wording matches `R13` (e.g. 91292A112 "McMaster printout + reseller", 92855A309 "snippet + SKDIN",
  92095A177 "ISO 7380 table snippet", 94459A120 "order summary + reseller", 92125A052 "reseller cross-reference").
- **Button recess** 0.50 mm (row 5). **Light:** no slit on the top face; three segments; back dark (`27_head_top_full.png`).
- **Pictures** (all opened): see section 5.

## 4. What nobody has verified (built or measured by nobody)

- Nothing of r4 is built: every check is a model check. The first build is the test.
- Every purchase link and McMaster number (search results only); the plunger 85015A46's force, travel, length and slotted
  end; the M2 insert's pack size; whether 1.3 mm is in the hex key set; the four-pack motor's identity; the motor's base
  pattern (ruler check).
- The twist torque, the rigidity figures, the cap's lands at real print sizes, the button's click and tilt, the lit
  chamfer's evenness, the head's heat, the filter life (20 h), the Filtrete media at 110 C, the honeycomb carbon sample.
- The crush ribs and press fits of MJF parts (M-F05 caps, M-F04 plugs, segments, drum halves) at real print sizes.
- The full `checks.py` on the final model: running (the lead's); I did not see its result.
- The firmware (not written); the 0.6 s hold, 45 min auto-off and the white light patterns exist only as rules.
- The boards' part bodies against the parts lists (the boards check counted them; I did not).

## 5. Pictures (read-back shapes; `proto/docs/r4/check/final/png/`; each opened and looked at)

Black parts are drawn 0.10 lighter so that edges show. "Fasteners GREEN" = every screw, washer, insert, plunger, steel
sleeve and spacer drawn bright green (the first pictures used red: `22_seam`, `25_lockscrew`, `21_rim_below`; red there
can be confused with the red pan silicone, so the rim is repeated in green as `29`). Whole-lid views use a coarse mesh
(0.35 mm), close-ups 0.01 to 0.06 mm; some close-ups leave out far parts or the glass (said in the title).

| Picture | What I saw |
|---|---|
| `01_above`, `11_above_red` (60 deg above, green) | One black head with the white chamfer segments, the drum top with LOCK, the cap and its LOCK through the glass, a clean rim. No green anywhere |
| `02_cook_side`, `03_usb_side`, `04_low_0`, `06_low_180` | Rim band, glass dome, cap and basket under the glass, black drum with its seam, black head. Reads as one product; no screw |
| `08_below`, `09_below_red`, `10_below45_red` (green) | Red pan silicone, glass, basket with its slotted cone: no green |
| `12_head_top`, `27_head_top_full` | Head from above: button disc dia 24 in the centre, three white segments (right, left, front), the back over the port dark, no slit, no screw |
| `13_head_left` | Cook's left: even raised grip ribs, the pinhole in a plain field, lit chamfer band under a black lip |
| `14_head_front` | Cook's side, 15 deg up: one black puck, white chamfer front and sides, button dish, LOCK on the drum top, the seam with its black column stubs |
| `15_usb_open`, `16_usb_open_side` | Cover out: only the socket's metal mouth in black plastic; the stadium recess and the strap notch |
| `17_usb_closed` | Cover in: flush, its outline a fine line; strap notch below |
| `18_inlet_glass` (1 deg up, with glass), `19_inlet_20` (20 deg up) | An even dark band under the drum's foot. With the glass: the lock screw's bright stub under the nut (F1) |
| `20_rim_low`, `29_rim_below_green` | One closed band, the breather dash; from below only red silicone, no green |
| `22_seam` (red) | Into the exhaust seam at a column: black nylon stub only |
| `23_lower_alone` (green) | Lower lid with the upper lid off: hub with three blocks (one wide), black G1, the cap's top grid in the well; no green |
| `24_upper_below_red` (green) | Upper lid alone from below: plunger balls, thin crescents at the four capped pockets, cup and clamp screws through the guard (F14) |
| `25_lockscrew` (red) | The lock screw standing out of the nut's lump (F1) |
| `28_lock_text` | Drum top engraving from above: "LOCK" reads left to right from the cook's side; the arrow points clockwise |
| `30_plunger_inlet` (green) | From 8 deg below the inlet's level: a green plunger end in the gap between the drum's underside and the hub (F2) |
| `31_plunger_inlet_wide` (green, glass drawn) | The same view of the whole lid: a small green dot in the dark band under the drum's foot (F2) |
