# PROGRESS: P1 redesign round "r4" (founder's notes of 29 November 2026)

This file is the single record of the redesign. A session that continues the work reads `HANDOFF.md`, then this file,
then `git log --oneline -30`, and carries on from "Next step" below. It does not redo finished items.

**Last update:** 30 November 2026, session 1. **Model revision being made:** r4 (r3 is the hand-off state and still builds).

## Next step (always kept exact)

**Wave 1 is running** (six small workflows started 30 Nov about 17:35 UTC, session 1: R11 with a link check, R12, R13, and the three definitions each followed by its review; the definitions started at the same time as the research and pick R12 / R13 up when those are written). They write into the repository as they go:

| Job | Output (committed by the job as it works) | State |
|---|---|---|
| R11 purchase links (web), then an independent link check | `proto/research/R11_purchase_links.md`, `R11_link_check.md`, rewrites `proto/order/PURCHASE_LIST.md` + `purchase_list.csv` | running |
| R12 food-safe filter (web) | `proto/research/R12_food_safe_filter.md`, `R12_products.csv` | running |
| R13 fasteners and inserts (web) | `proto/research/R13_fasteners_inserts.md`, `R13_fasteners.csv` | running |
| D-lid definition | `proto/docs/r4/R4_rim.md` first, then `proto/docs/r4/R4_cartridge.md` | running |
| D-joint definition | `proto/docs/r4/R4_joint.md` | running |
| D-head definition | `proto/docs/r4/R4_head.md` | running |
| First-round reviews | `proto/docs/r4/R4_lid_review.md`, `R4_joint_review.md`, `R4_head_review.md` | after each definition |

The jobs log their progress in `proto/docs/r4/AGENT_LOG.md` (newest line last).

**If this session was cut off:** look at `proto/docs/r4/AGENT_LOG.md` and at which of the files above exist and are complete
(each definition ends with six numbered closing sections; a file without them is unfinished). Re-run only the missing jobs:
their full task texts are in this session's workflow script; the short form is in "Job briefs" at the end of this file.
Then go on with wave 2.

**After wave 1:** the lead reads the three definitions and reviews, rules on their open questions (new brief sections
10.23 onward), then wave 2 = model the lower lid (cartridge, rim) and the joint (hub, lower drum, drum top columns);
wave 3 = model the head and the board models; wave 4 = integration, order package, guides.

## Items of the founder's notes (HANDOFF.md section 1), in working order

| # | Item | Status | Where |
|---|---|---|---|
| a | Purchase list with exact links: McMaster part numbers and quantities for screws and inserts; real, checked Amazon pages (4-pack of motors) | in progress (R11 links, R13 fasteners; fastener lines are completed after the r4 design is modelled) | `proto/order/PURCHASE_LIST.md`, `purchase_list.csv` |
| b | No glass fibre near food: food-safe filter media; replacement filter cartridge designed and documented; dirty parts cleanable | in progress (R12 research, definition `R4_cartridge.md`) | brief 10.16 |
| c | Rigid upper-lid twist-lock that will not break and is easy to undo; intentional-looking fresh-air inlet gap | in progress (definition `R4_joint.md`) | brief 10.17 |
| d | No visible bolt heads anywhere, especially the rim; heat-set inserts instead of trapped nuts at the exhaust lip (exact insert in the BOM); exact bolts modelled in the STEP | in progress (definitions `R4_rim.md`, `R4_joint.md` section 7, `R4_head.md`) | brief 10.18 |
| e | Smaller top button that feels good, cannot wobble, cannot be pressed by accident in a drawer | in progress (definition `R4_head.md`) | brief 10.19 item 2 |
| f | LED light-up chamfer like the V2 design review, at no extra cost | in progress (definition `R4_head.md`) | brief 10.19 item 3 |
| g | USB-C port that does not show the PCB when the plug is out | in progress (definition `R4_head.md`) | brief 10.19 item 4 |
| h | Colour-accurate PCBs; a model for every PCB part (made from the drawing where none exists) | not started (wave 3) | brief 10.20 |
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

Facts found on the way: this machine cannot open shop sites directly (network policy), so links are confirmed through the
web search and page-fetch tools; pages those cannot open are marked in the list. CadQuery 2.8.0 installs with
`pip install cadquery`; the r3 model builds (68 parts in 70 s).

## Half-done work and exactly what to do next

See "Next step". Nothing in the model (`proto/cad/p1/*.py`) has been changed yet: r3 still builds and exports.

## Files changed in this round

- `PROGRESS.md` (new), `proto/PROTO_BRIEF.md` (10.15 to 10.22 added).
- `proto/cad/p1/params.py`: a hook that merges `params_r4_lid.py`, `params_r4_joint.py`, `params_r4_head.py` (new, empty so far: one parameter file per model owner, so that engineers working at the same time never edit the same file). No value changed.
- Wave 1 outputs as listed above (as they appear).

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
