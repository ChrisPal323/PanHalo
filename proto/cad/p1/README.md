# P1 CAD package, revision 2, simplified (brief 10.12): low head, flat motor, glass dome

**Simplified design (brief 10.12):** fan, filter and air-wash; one button; light slits (18 LEDs); USB-C charging. No sensors but one
thermistor on the head board; two boards only (head board, fan board); one six-wire cable and two supply wires; one pack
(Jauch LP103450JH); one hat file; one wheel; the acetal nozzle ring only. Removed parts are gone from the model, the
drawings, the order sheets and the lists. Start with `PART_LIST.md` and `order/README.md`.

**Appearance corrections (brief 10.14, 29 Nov 2026), upper lid:** the head is one black printed cup (head cap M-G02) with 18 light
slits over the LEDs and three hidden diffuser arcs (M-G06), on a hidden head base (M-G01); a rounded USB-C opening with a tethered
TPU cover (M-G07); a clean collar ring with two lobes that hide the four nuts; engraved LOCK reading from the cook's side; every
upper-lid audit finding corrected or explained. Read `INTERFACES.md` "Revision 4, upper lid" (P-14: the worst-case height rises
0.25 with a printed cap, for the lead) and `PARTS_PUCK.md`; pictures before and after in `review/after_png/puck_*`.

**Independent review (single review, corrections by the reviewer, no second check): read `review/REVIEW.md` first.**
It adds the fan board's link plug and wire link (brief 10.13), a 0.3 relief over the wheel in the drum top, the pack
wires' shortest route and a new fitting order for them, drops the carbon coring jig from the order, and lists what stops
part of the order (motor screw pattern before the hat and hub cup; Jauch wire gauge before the pack).

CadQuery 2.8 model of prototype P1 as defined by `proto/docs/P1_architecture_r2.md` (drum, motor, neck, head, boards)
and `proto/docs/P1_r2_lid_group.md` (glass dome, rim, hub, nut, cartridge, basket). Frame: z = 0 at the glass's outer
surface at r 46, seat plane z -73.0, mm.

| File | What |
|---|---|
| `params.py` | every dimension, each with its source; asserts 203 values against both definitions' numbers; height and mass budgets |
| `fits.py` | rules and allowances by process (R1 6, R9), fit classes S M L R C K N X, M3 / M2 screw families, threads in aluminium |
| `lib.py` | the `Part` record and geometry helpers |
| `bought/` | models of bought parts at their researched sizes, worst case where a spread is given (motor, battery, connectors, hardware, soft) |
| `lid_*.py`, `puck_*.py`, `boards.py`, `harness.py` | one module per group; `harness.py` draws the six-wire cable, the two supply wires and the pack's wires |
| `puck_checks.py`, `puck_drawings.py` | the upper lid's own checks (wheel, one hat and its shim room, clamps, wiring) and its drawings |
| `order.py`, `part_list.py`, `renders_simple.py` | one order sheet per made part (`order/`), `PART_LIST.md`, simple shaded pictures (`renders/`, no ray tracing) |
| `PART_LIST.md`, `PARTS_PUCK.md` | every made and bought part with counts; the upper lid's parts notes |
| `assembly.py` / `checks.py` / `export.py` / `sketches.py` | build / check / export / section sketches |
| `lid_checks.py`, `lid_drawings.py`, `lid_renders.py` | the lower lid's own checks on real solids (run by `checks.py`), its 2D drawings and DXF, its pictures |
| `PARTS_LID.md` | the lower lid's parts: process, material, critical sizes, how held, what was checked |
| `INTERFACES.md` | the joint, the board interfaces, conflicts found, ownership |
| `DESIGN_NOTES.md` | height and mass budgets, counts, open items |
| `STATUS.md` | work log (the machine restarts without warning) |
| `out/`, `drawings/`, `order/`, `renders/` | outputs |

    python3 checks.py && python3 export.py && python3 lid_drawings.py && python3 puck_drawings.py && python3 order.py \
        && python3 part_list.py && python3 renders_simple.py
