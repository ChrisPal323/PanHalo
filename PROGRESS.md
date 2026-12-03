# PROGRESS: P1 redesign round "r4" (founder's notes of 29 November 2026)

This file is the single record of the redesign. A session that continues the work reads `HANDOFF.md`, then this file,
then `git log --oneline -30`, and carries on from "Next step" below. It does not redo finished items.

**Last update:** 3 December 2026, 01:00 UTC, session 1. **Model revision:** r4 released (real unit); printed test version released beside it (PLA, FDM).

## Next step (always kept exact)

**State at 01:00 UTC, 3 Dec (session 1). THE PRINTED TEST VERSION (brief 10.59) IS FINISHED AND DELIVERED.** Nothing is running. The founder prints every custom part in PLA (FDM, 350 mm bed, slicer supports off) to test fit and function before ordering. **Delivered:** `BUILD_PROTO.md` at the repository's top (buy list for the test, print table, assembly steps, what differs), `build_proto/stl/` (36 numbered STL files in print position, designed supports in the files) and `build_proto/P1_proto_stl.zip`. **How it was made:** definition `proto/docs/proto_print/DEFINITION.md`; the lead's rulings 1 to 89 in `LEAD_NOTES.md`; seven packages (`proto/cad/p1/fdm/pkg_<hubnut|rim|cart|tools|drum|top|head>.py`, each with `HANDOVER_<name>.md` and an independent `CHECK_<name>.md`); three independent audits of the whole printed lid (`AUDIT_print.md`, `AUDIT_fit.md`, `AUDIT_pla.md`: 0 blockers; their findings corrected by follow-up jobs); log `LOG.md`. **Lead's tools in `proto/cad/p1/fdm/`:** `printcheck.py` (layer by layer: islands, ledges, bridges), `slicecheck.py` (PrusaSlicer: time, filament, bridge lines), `supcheck.py` (designed supports body by body: plan gap, direct contact, untied thin walls, hold on the bed), `integrate.py` (whole lid: overlaps and near misses of printed and bought parts; `--only M-..` for a partial run), `release.py` (numbered STL folder, both checks on every file, zip, `build_proto/print_table.json`), `build_proto/make_build_proto_md.py` (writes `BUILD_PROTO.md` from the table and three hand-written texts in `build_proto/`). **Last results:** every package 0 FAILED with the slicer; `fdm/out/integrate_report.txt` 0 faults (2 Dec 23:34 run); release 36 files, both checks pass, 106 h of printing and 1.2 kg of PLA in all (dome 32 h; its test slice first). **Texts:** written (T-texts), brought up to date after the audits (T-update), read independently as the founder will use them (`CHECK_build_proto.md`: 0 blockers, 3 major, 13 minor, all worked in by T-fix), then read in full by the lead; rulings 1 to 92. **Next, if the founder asks:** the firmware (not written: the fan cannot run and the smoke test cannot be done until it is); any change he reports from the first prints (the fit test and the dome's test slice come first). **To change a printed part later:** `workflows/proto_followup.js` with `args {pkg, job, text}` (one job on one package, by ruling), then `python3 fdm/integrate.py --only <part numbers>` and `python3 fdm/release.py` (stops on any fault), then the generator. **Known and told to the founder:** nothing has been printed yet; the fan does not run until the firmware is written (it is not); PLA softens at 55 C (cold tests only); the motor's bell diameter and hole depths are not measured (the printed wheel does not depend on them: loose cup, two screws at r4's reach); no filter and no soft parts in the test. **The r4 release is not touched** (`BUILD.md` is the one file for the real unit; export of 03:18 on 2 Dec; `proto/docs/r4/RELEASE_r4.md` section 0). **Rules that hold:** keep everything simple for the founder; jobs given to other engineers run on the cheaper model; one heavy python job at a time per engineer, under `ulimit -v 4500000`; commit before a long run.

**Model use (founder, 19:55: "use less" of the main session's model).** From then on every job names the cheaper model in its call (closing revisions, independent checks and the final check included). The main session itself runs on whatever `/model` is set to.

| Package | Where it stands | Next step |
|---|---|---|
| Purchase list (item a) | Non-fastener lines done with exact pages (`proto/order/PURCHASE_LIST.md`; evidence `proto/research/R11_*`), confirmed by search results only | Fastener, insert, filter, pan-silicone (opaque, two sheets), black gasket sheet, 1.3 mm key and white PETG lines: completed by the documents job at release (`workflows/r4_release.js` flow `documents`) |
| Boards (item h) | **Done**: `proto/cad/p1/boards.py`, `board_models.py`, `board_artwork.py`, `r4_checks_boards.py`, coloured STEPs in `proto/pcb/for_cad/*_r4.step` | Running since 21:00 (`workflows/r4_head_board_parts_list.js`): r4 parts list of the head board (all eighteen LEDs white, brief 10.35 item 2), white solder mask in the order sheets and the model, with an independent check (`proto/pcb/head_board/R4_PARTS_LIST_CHANGE.md`, `R4_PARTS_LIST_CHECK.md`) |
| Rim (item d) | **Finished**: definition revision B (`R4_rim.md`), model (`lid_rim.py`, `params_r4_rim.py`, `r4_checks_rim.py`: 63 rows, 2 wait for the purchase list and the guide), independent check `rim_check.md`, geometry audit `rim_geometry_audit.md`, corrections and documents (`HANDOVER_rim.md` section 0) | Shared files at integration |
| Joint (item c; columns of item d) | Modelled (`lid_hub_nut.py`, `puck_top.py`, `puck_drum.py`, `params_r4_joint.py`, `r4_checks_joint.py`: 87 rows, 1 failed = wheel clearance, ruled 10.36). Independent check `joint_check.md` (2 blockers: the two drum halves slide 0.15 mm on each other; wheel clearance) and audit `joint_geometry_audit.md` (thin walls, slivers in the hub) done. **Rulings: brief 10.36, 10.37** | `r4_model.js` flow `joint`: corrections and documents (stage F) run automatically; if cut off, restart with `{flow: "joint", from: "fix"}` |
| Cartridge (item b) | Modelled (`lid_cartridge.py`, `lid_basket.py`, `lid_tools.py`, `params_r4_lid.py`, `r4_checks_cart.py`: 61 rows, 0 failed; round trip clean). Audit `cart_geometry_audit.md`: 1 blocker by rule (cap neck 0.56 mm, unchanged r3 shape), 6 minor. Independent check `cart_check.md` running | `r4_model.js` flow `cart`: check, then corrections; if cut off, restart with `{flow: "cart", from: "check"}` or `"fix"` |
| Head (items d, e, f, g) | Modelled but **not finished** (`puck_head.py`, `params_r4_head.py`, `r4_checks_head.py`: 50 rows; turning-on sweep 0 overlap; round trip 16 parts clean). Open: bolt release, plate pads, radii, ray test of the port (`HANDOVER_head.md` section 7). **Rulings: brief 10.38** (release through a dia 2.0 hole in the cap's side wall; pads on a perforated floor sheet of the tray) | `r4_model.js` flow `head`: check and audit running, then corrections; if cut off, restart with `{flow: "head", from: "fix"}` |
| Release (item i) | Not started | After the four packages are corrected: `r4_release.js` flows `integrate`, then `documents`, then `final` |

The jobs log their progress in `proto/docs/r4/AGENT_LOG.md` (newest line last). Their full task texts are in
`proto/docs/r4/workflows/` (see its README). The lead's notes for the reviewers and closers: `proto/docs/r4/LEAD_NOTES.md`.

**If this session was cut off:** for each package look for its closing note / hand-over / check files named above. A
closing revision that did not finish: `r4_close.js` with `args {flow: "<rim|cart|joint|head>", closeOnly: true}`. A model
package: `r4_model.js` with `from: "check"` or `from: "fix"` if its earlier stages are complete (HANDOVER and check files
exist), else from the start (the job continues from the files it finds).

**What went wrong, and the rule that follows.** The first head engineer and the first lid engineer (on the cartridge)
each spent 25 minutes at a time thinking without writing, twice, and hit the output limit with nothing on disk; about an
hour was lost on each. Both jobs were stopped and restarted with (1) a baseline design written by the lead, (2) the rule
"write the skeleton in ten minutes, then one sub-system at a time, each decision written and tested before the next",
(3) a lower effort level for the job, (4) two parallel jobs per definition with a stated envelope between them.
**For any further design job: give a baseline, demand small written steps, and set the effort level in the call.**

**What comes next, in this order:**
1. When a definition is written: its closing flow (`proto/docs/r4/workflows/r4_close.js`, `args: {flow: "rim" | "cart" | "joint" | "head"}`:
   two or three independent reviews, then the closing revision that resolves every finding in the definition itself).
   When `R4_<package>_closing.md` is in: the lead rules on its "For the lead" points (brief 10.26 onward) and
   starts that package's model job: `proto/docs/r4/workflows/r4_model.js` with `args: {flow: "cart" | "rim" | "joint" | "head"}`
   (each runs: model, independent check on the exported files, corrections and documents). `cart` and `rim` both follow
   the lid definition's two files; `joint` also takes the collar inserts from the head definition.
2. When all packages are corrected: integration (assembly, full checks, `out/P1_assembly_r4.step` + zip, renders), then the
   order package, the purchase list's fastener lines, the guides and START_HERE, then the final whole-package check.

**If this session was cut off:** look at `proto/docs/r4/AGENT_LOG.md` and at which of the files above exist and are complete
(each definition ends with its numbered closing sections; a file without them is unfinished; a model package is finished
when `proto/docs/r4/<package>_check.md` exists and `HANDOVER_<package>.md` has its "finding -> what was done" table).
Re-run only the missing jobs (the scripts tell an interrupted job's successor to continue from the files it finds).

## Items of the founder's notes (HANDOFF.md section 1), in working order

| # | Item | Status | Where |
|---|---|---|---|
| a | Purchase list with exact links: McMaster part numbers and quantities for screws and inserts; real, checked Amazon pages (4-pack of motors) | **non-fastener lines done** (exact pages, confirmed through search results only: this machine cannot open shop pages; link check running). Left: lines 5 to 8 (fasteners and inserts with McMaster numbers and packs, after the model), 18, 19 (filter, from brief 10.24), 30 (light-ring material) | `proto/order/PURCHASE_LIST.md`, `purchase_list.csv` |
| b | No glass fibre near food: food-safe filter media; replacement filter cartridge designed and documented; dirty parts cleanable | in progress: media ruled (10.24); cartridge design and its making / changing / cleaning procedures written and ruled (10.29), in closing; modelling and the founder's guides next | brief 10.16 |
| c | Rigid upper-lid twist-lock that will not break and is easy to undo; intentional-looking fresh-air inlet gap | in progress: definition written and ruled (10.28), in closing; modelling next | brief 10.17 |
| d | No visible bolt heads anywhere, especially the rim; heat-set inserts instead of trapped nuts at the exhaust lip (exact insert in the BOM); exact bolts modelled in the STEP | in progress: rim defined, closed and being modelled; columns in the joint definition (in closing); head closure in the head definition (being written); exact fasteners in `bought/fasteners.py` | brief 10.18 |
| e | Smaller top button that feels good, cannot wobble, cannot be pressed by accident in a drawer | in progress (definition `R4_head.md`) | brief 10.19 item 2 |
| f | LED light-up chamfer like the V2 design review, at no extra cost | in progress (definition `R4_head.md`) | brief 10.19 item 3 |
| g | USB-C port that does not show the PCB when the plug is out | in progress (definition `R4_head.md`) | brief 10.19 item 4 |
| h | Colour-accurate PCBs; a model for every PCB part (made from the drawing where none exists) | **done and checked** in the model (180 placed parts with true colours, gold pads; black head board, green fan board; coloured board STEPs `proto/pcb/for_cad/*_r4.step`); white print not drawn (brief 10.27); enters the assembly STEP at integration | brief 10.20 |
| i | Every part structurally sound and actually needed; full assembly STEP, checks, order package, purchase list, assembly guide, START_HERE | not started (wave 4) | brief 10.15, 10.22 |

## Decisions taken (written into `proto/PROTO_BRIEF.md` as 10.15 to 10.22)

1. **10.15 Round r4:** what may not change (height 127.6 / 133.0, the drum's outside, flow areas within 2 %, the glass, the two boards, motor, battery, 10.12 simplification). Height point P-14 of r3 ruled: the head top may drop up to 0.3 mm. Rule for structure: no load-carrying nylon cantilever under 2.0 mm, 3 MPa long-term and 12 MPa shock limits in hot nylon, parts that only hold a nut or hide a gap are designed out. Method: definition, model, independent check on exported files, corrections.
2. **10.16 Filter:** no glass or mineral fibre and nothing that sheds, anywhere in the lid (also the aerogel disc). Fully synthetic media, 46 Pa or less at 5.3 cm/s. One replaceable cartridge holding pleat pack and carbon, changed by hand without tools or sealant. Making procedure, life in fan hours, cleaning table for every dirty part. Reason: the founder's note; fibres above food.
3. **10.17 Twist-lock and inlet:** engaged sections 3.0 mm or more in aluminium and nylon; hard three-point seat under 25 N or more of elastic preload (no rocking on a sponge); 30 degrees, detent and hard stop, 0.3 to 0.8 N m; new load case 50 N sideways on the head; inlet gap keeps 19.5 cm2 and shows only a clean dark base. Reason: the r3 lugs (1.2 mm aluminium) and hook feet (1.0 mm nylon) carry the whole lower lid when it is lifted by the head.
4. **10.18 Fasteners:** none visible from any outside direction. Rim: the twelve screws come from below into bosses of the top ring; heads flush under the bonded pan silicone. No trapped nuts: brass heat-set inserts (McMaster part numbers) in nylon; a soldering iron is the one tool added. Every fastener in the STEP is the exact bought part, one supplier (McMaster-Carr), no assortment kits.
5. **10.19 Head:** first choice a twist-on cap (cup) with lugs under the base's floor, hard stop and a printed latch, to be confirmed by the head definition; board on its own four M2 screws into inserts. Button 12 to 16 mm, recessed 0.5 to 0.8 mm, on a printed flexure, 0.6 s hold to start. Light = lit 45 degree chamfer ring on the top edge (three segments: right, left, front), one cheap printed translucent ring. USB port: snug opening and closed black shroud round the socket.
6. **10.20 Boards in the model:** head board black mask, fan board green, gold pads, real part colours; a 3D body for every placed part; unplaced parts not shown.
7. **10.21 Purchase list:** exact product pages, confirmed on the day; McMaster part number, pack size and packs for every fastener and insert.
8. **10.22 Names:** definitions in `proto/docs/r4/`, research R11 to R13, new part numbers from M-G08, M-C10, M-F03, BP-70; outputs `out/P1_assembly_r4.step` (zipped).
9. **10.23 Fasteners (after R13):** heat-set inserts McMaster 94459A130 (M3 x 4.3, 4.0 hole) and 94459A120 (M2 x 4.0, 3.3 hole); screws only from the listed 18-8 families (M3 flat 92125A1xx with a 6.0 x 1.7 head, M3 socket 91292A11x, low head 92855A30x, button 92095A1xx, M2 socket 91292A83x, M2 flat 92125A052); black-oxide screws only in dry hidden places; two stated exceptions to the one-supplier rule (dog-point set screw, short M2 motor screws). Reason: these are the numbers the research could confirm; the model takes all fastener geometry from `bought/fasteners.py`.
10. **10.24 Filter (after R12):** first build from a Filtrete MPR 1900 furnace filter (polypropylene, no glass fibre, charged: efficiency stated discharged; oven check at 110 C); product grade Fibertex Pleatex E-Flow (polyester with nanofibre) by sample request; carbon as scissor-cut pad discs closed by scrim, honeycomb disc as upgrade; DOWSIL 748 for potting; cartridge life 20 fan hours (est.).
11. **10.25 Motor:** the Amazon four-pack is very probably a different motor ("2004 Plus 1800KV", LANNRC / SparkHobby, 1 mm shorter); the design stays on the genuine FlyFishRC Flash 2004 (two pieces from a US shop); the four-pack is an option only if three ruler checks pass, fitted with 1.0 mm of washers. The founder is asked for the link of the four-pack they saw.
12. **10.26, 10.27 Board models:** exposed gold pads drawn; white print not drawn (145 MB as solids); the heights on the head board's top face are a contract for the head (L1 is 1.20 mm tall and touched the r3 cap).
13. **10.28 Joint:** concept accepted (solid blocks with 3 mm lugs on the hub, closed 3 mm claws in the drum, ball spring plungers, bevelled base ring over the gasket, inserts in closed columns). Rigidity first: a set-once down-stop (0.10 mm play or less), no movement up to 20 N at the head, twist torque up to 1.0 N m at room temperature; stainless screws in the drum's pockets; neck foot R3.5; BP-70 / BP-71 / BP-72 for the M3 insert, the M2 insert and the plunger.
14. **10.29 Cartridge:** concept accepted ("top hat": ring with the pleat pack dia 134, three spokes, cup with carbon dia 64 x 15.5 in the chimney; printed grey frame M-C10 + grid M-C11; a bending silicone lip; two finger tabs; cap unchanged). For P1 a tell-tale (grey band seen through a notch in the basket's rim) instead of an interlock; an interlock is recorded for the product.
15. **10.30 Rim:** closed definition accepted (M3 x 8 flat heads 92125A128 from below into stadium bosses of the top ring, stop webs, heads 0.07 to 0.26 under flush). The pan silicone must be opaque (red), two sheets; `fasteners.csk_seat()` corrected.
16. **10.31 Head:** fingers lift on the hidden base's full-diameter foot, so the cap's twist-lock (four keys, 1.15 mm overlap, counter-clockwise to lock, one printed latch) carries only the cap; button = sealed black TPU insert (face dia 12 in a 0.5 dish) with a 0.6 s hold to start and a 45 min auto-off; top plate on pads of the light tray; **head board ordered with white solder mask** (the light chamber's floor); light = white tray with baffles + three window segments with graded wall, home-printed white PETG, bench test as the gate; shroud band 0.75 accepted.
17. **10.32, 10.33 Joint closed:** revision B accepted (turned pilot sleeve for the sideways location, plunger body as the set-once down-stop, black gasket G1, drum-top skin 1.8 mm); the head's top moves 0.10 mm or less up to 13 N and 0.20 mm or less at 50 N.
18. **10.34 Cartridge closed:** induction and electric hobs only; hook band on the basket; counter weighted by speed; honeycomb carbon dia 64 x 15.5 with one pad disc as stop-gap; tell-tale notch deleted; cleaning exception for the fan wheel in P1.
19. **10.35 Head closed:** bolt M-G09 released with a 1.3 mm hex key; **all eighteen LEDs white** (parts-list change only) so that the lit chamfer is even: states are shown by white patterns, the amber and red colours go (the released parts list stays as the alternative: the founder is told); two head bases; grip on the cap.
20. **10.36, 10.37 Twist-lock model:** the drum top's inside stays as r3 over the fan wheel (extra skin on the outside); crush ribs locate the two drum halves on the steel sleeves; stop faces 7.5 mm2 or more; plugs that grip; thin walls brought to the process rule (two listed exceptions); hub without flakes or slits; practice block M-X10.
21. **10.38 Head model:** the cap's bolt is released through one dia 2.0 pinhole in the cap's left side wall (the hidden hole under the foot could not work); the top plate rests on pads standing on a perforated floor sheet of the light tray; the front light segment's evenness (about 2.9 to 1, est.) is accepted for the first build and tuned with home prints.
22. **10.41, 10.42 Cartridge and twist-lock closed:** cartridge flow rows carry the ruled figures; the cap's 0.60 mm roof is a listed exception with a question to the shop; drum-top skin 1.8 mm (outside raised 0.55); column screws are the low-head 92855A309 under black caps M-F05, so no screw head is seen from below through the glass.
23. **10.43 Button and light:** starts at Low; a short press never switches off; reset and battery-hot patterns.
24. **10.44 Head:** four crush lands centre the locked cap (its 0.3 mm side play is not accepted); one even ring of raised grip ribs; hairlines to the bare board inside the marker strip accepted.
25. **10.45 Integration:** BP-16 and BP-59 stay family numbers (sets told apart by name and McMaster number); fan-board screws are McMaster 92095A177; height 132.80 mm worst with the design glass; listed thin-wall exceptions.
26. **10.46, 10.47 Head closed; order questions:** the cap's centring lands bite 0.15 mm (filed at first fit if stiff); the motor's base pattern is four holes on a 12 mm circle (UNCONFIRMED until measured); the bench test uses a home-printed cap; the pan silicone's main line is a red high-temperature sheet without a food statement, with a food-grade sheet listed beside it.
27. **10.48, 10.49 Final check:** every fastener is hidden from every outside direction except two accepted or covered places: the three detent plungers can be seen from a narrow band of directions below the inlet's level (accepted for P1, told to the founder), and the nut's lock screw gets a dot of black silicone. The drum's foot edge is 1.0 mm (it was 0.36), at the cost of 4.3 % of the under-skirt air section (accepted). Grip ribs 0.40 x 0.80.
28. **10.50 to 10.52 PCBWay:** the made parts are ordered from PCBWay; nothing in the design changed. Nylon parts: MJF HP-PA-12 (black dyed if offered, else natural grey; never spray paint; never SLS for the head's cap and base); cartridge frame and grid: MJF HP-PA-12 natural grey; aluminium parts: 6061-T6 (rings 6061-T651) anodised Type II black or clear, no bead blast; sleeves and spacers: stainless 304; nozzle ring: POM; sheet parts: stainless 304 and aluminium 5052, laser cut. Boards: a PCBWay option beside the checked JLCPCB package.
29. **Full check run and its 11 rows (`proto/docs/r4/FULL_CHECKS_r4.md`):** no real collision; stale rows corrected with control rows; the rim's land share 0.914 is the r4 design; the USB opening is 13.2 x 7.3 mm with 0.40 mm a side (0.25 at the worst print); two wire ends and a plug in `harness.py` corrected.
30. **10.53, 10.54 (founder, evening of 1 Dec):** one simple BUILD.md for the founder from now on; everything on the product outsourced; clean round neck instead of the collar with lobes; index triangle deleted; very simple thread drawings; tables written for Xometry.

Facts found on the way: this machine cannot open shop sites directly (network policy), so links are confirmed through the
web search and page-fetch tools; pages those cannot open are marked in the list. CadQuery 2.8.0 installs with
`pip install cadquery`; the r3 model builds (68 parts in 70 s).

## Half-done work and exactly what to do next

See "Next step". Nothing in the model (`proto/cad/p1/*.py`) has been changed yet: r3 still builds and exports.

## Files changed in this round

- `PROGRESS.md` (new), `proto/PROTO_BRIEF.md` (10.15 to 10.22 added).
- `proto/cad/p1/params.py`: a hook that merges `params_r4_lid.py`, `params_r4_joint.py`, `params_r4_head.py` (new, empty so far: one parameter file per model owner, so that engineers working at the same time never edit the same file). No value changed.
- Research R11, R12, R13 (new files in `proto/research/`), `proto/order/PURCHASE_LIST.md` and `purchase_list.csv` (rewritten), brief 10.23 to 10.25.
- `proto/cad/p1/bought/fasteners.py` (new: exact fasteners and inserts by McMaster number), `proto/cad/p1/review/r4_tools.py` (new: STEP round trip, pictures, check rows), `params_r4_rim.py` (new), `proto/docs/r4/workflows/` (the workflow scripts).

## How to check that the model still builds

    pip install cadquery          # once per machine (CadQuery 2.8.0 was used)
    cd proto/cad/p1 && python3 assembly.py      # builds all parts, about 70 s
    python3 checks.py --quick                   # checks without interference and sweeps; python3 checks.py = all (slow)
    python3 export.py                           # part STEPs and the assembly STEP (re-import and validity asserted)

## Limits that must hold after every change

- Height: head top 127.6 mm nominal above the pan-rim seat plane (or up to 0.3 lower), never above 133.0 mm.
- Every exported STEP is re-imported and every solid is valid.
- No AI model names in project files. The founder's name, email and the product name never go into web searches.

## Job briefs (short form, for a session that must re-run a job)

- **R11:** every non-fastener line of the purchase list gets its exact product page, opened and checked; the four-pack of FlyFishRC Flash 2004 1800KV motors on Amazon first (confirm KV, size, screw pattern against `proto/research/R6_flat_motor.md`); aerogel line replaced by 1.0 mm closed-cell silicone sponge; a soldering iron with insert tips added; rewrite `PURCHASE_LIST.md` and the csv.
- **R12:** glass-free filter media (synthetic MERV 13 by brand, polyester, PTFE membrane, synthetic mechanical grades, metal mesh), carbon that cannot shed, food-safety frame, how production cartridges are made and what they cost; a recommendation for the first build and for the product.
- **R13:** exact McMaster-Carr part numbers and dimensions: heat-set inserts M2, M2.5, M3 (hole, depth, boss), screws M2 and M3 by family and length, dog-point set screw, washers, ball-nose spring plungers; the fewest different screws for the design.
- **D-lid, D-joint, D-head:** design definitions per brief 10.16 to 10.19 with dimensions, strength, fits, flow areas, a parameter block for `params.py`, the checks the model must pass, changed assembly steps, risks, questions for the lead. Each is then reviewed by a second engineer (`*_review.md`).
