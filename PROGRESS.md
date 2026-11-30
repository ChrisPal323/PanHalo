# PROGRESS: P1 redesign round "r4" (founder's notes of 29 November 2026)

This file is the single record of the redesign. A session that continues the work reads `HANDOFF.md`, then this file,
then `git log --oneline -30`, and carries on from "Next step" below. It does not redo finished items.

**Last update:** 30 November 2026, session 1, start. **Model revision being made:** r4 (r3 is the hand-off state).

## Next step (always kept exact)

Session 1 has just started. Reading the brief, the two design definitions and the model. Nothing changed yet.
Next: set up the tool chain (done: `pip install cadquery`, CadQuery 2.8.0 on python 3.13), confirm the r3 model builds
(`cd proto/cad/p1 && python3 checks.py`), then item (a).

## Items of the founder's notes (HANDOFF.md section 1), in working order

| # | Item | Status | Where |
|---|---|---|---|
| a | Purchase list with exact links: McMaster part numbers and quantities for screws and inserts; real, checked Amazon pages (4-pack of motors) | not started | `proto/order/PURCHASE_LIST.md`, `purchase_list.csv` |
| b | No glass fibre near food: food-safe filter media; replacement filter cartridge designed and documented; dirty parts cleanable | not started | |
| c | Rigid upper-lid twist-lock that will not break and is easy to undo; intentional-looking fresh-air inlet gap | not started | |
| d | No visible bolt heads anywhere, especially the rim; heat-set inserts instead of trapped nuts at the exhaust lip (exact insert in the BOM); exact bolts modelled in the STEP | not started | |
| e | Smaller top button that feels good, cannot wobble, cannot be pressed by accident in a drawer | not started | |
| f | LED light-up chamfer like the V2 design review, at no extra cost | not started | |
| g | USB-C port that does not show the PCB when the plug is out | not started | |
| h | Colour-accurate PCBs; a model for every PCB part (made from the drawing where none exists) | not started | |
| i | Every part structurally sound and actually needed; full assembly STEP, checks, order package, purchase list, assembly guide, START_HERE | not started | |

## Decisions taken (also written into `proto/PROTO_BRIEF.md` as 10.15 onward)

None yet.

## Half-done work and exactly what to do next

None yet.

## Files changed in this round

- `PROGRESS.md` (new).

## How to check that the model still builds

    pip install cadquery          # once per machine (CadQuery 2.8.0 was used)
    cd proto/cad/p1 && python3 checks.py        # about 400 checks
    python3 export.py                            # part STEPs and the assembly STEP (re-import and validity asserted)

## Limits that must hold after every change

- Height: head top 127.6 mm nominal above the pan-rim seat plane, never above 133.0 mm (worst case 132.98).
- Every exported STEP is re-imported and every solid is valid.
- No AI model names in project files. The founder's name, email and the product name never go into web searches.
