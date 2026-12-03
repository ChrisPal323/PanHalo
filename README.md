**To build prototype P1, open [BUILD.md](BUILD.md).** It is the one file: what to buy, what to have made, the assembly steps and the cost for one unit.

**To print a test unit first (every custom part in PLA on your own printer), open [BUILD_PROTO.md](BUILD_PROTO.md).** It is the one file for that: what to buy, the 36 STL files, the assembly steps.

# PanHalo V2: what is in this folder

PanHalo V2 is a glass lid for frying pans with a battery fan and filter in its knob. This folder holds the design as it stood on 23 November 2026. Everything in it is simulated or estimated; nothing has been built or measured yet.

## Start here

- **The review page:** `page/panhalo_v2_design_review.html` (also published as a private page). Pictures, a 3D model, how the air moves, noise, battery, heat, cost, the build plan, and what is proven and what is not.

## Which file answers which question

| Question | Open |
|---|---|
| What is it, how does it work, how big is everything, what must it do? | `docs/V2_design_spec.md` |
| What does it cost to make, what should it sell for, what do I buy for the prototypes? | `docs/BOM_and_cost.md`, `docs/bom_prototype.csv` |
| How do I build and test the prototypes, week by week? | `docs/build_and_test_plan.md` |
| What is each part made of, how is it cleaned, how is it assembled, what do I send to suppliers? | `docs/materials_cleaning_assembly.md` |
| The battery, the boards, the wiring, the firmware rules | `docs/electronics.md`, `firmware/panhalo_proto/panhalo_proto.ino` |
| Why was each decision made? | `docs/V2_lead_decisions.md` (later sections win over earlier ones) |
| One number, looked up quickly | `docs/design_facts.json` |
| The 3D model and pictures | `cad/out_v4/panhalo_v4_assembly.step`, `cad/renders/`, `cad/PARAMS_v4.md` |
| The airflow simulations and the noise and battery model | `analysis/cfd/fix/fix_final.md`, `analysis/model/results/v2_fix.md` |

Older versions of the documents are in `docs/archive/`.

## What is proven and what is not

- Simulated, not measured: the airflow (smoke stays in, the glass stays clean, the exhaust does not come back in), the temperatures, the noise (about 47 dBA at Medium against a 45 dBA target), the runtime (about 9 cooks per charge).
- Largest risks left: the battery runs warm on long, very hot cooks (about 51 C); noise is over target on the estimate; gas hobs are not validated; the cost needs a higher price or a cost-down.
- The firmware has passed its tests on a computer but has never been compiled for the board.
- Two checks were started and not completed: an independent review of the final airflow simulation, and the last cross-check of the documents against each other (the four main documents were each closed on the final numbers; the cross-check may have corrected only part of what it would have found).

## Decisions that are yours

1. **Price.** Recommended: $109 retail, $99 launch, $89 for a capped early-bird batch, instead of $99 / $89 / $79.
2. **Dome.** Glass, or a lighter plastic dome.
3. **Rim.** A slim steel trim band, or all-silicone (10 g lighter and cheaper).

Do not share V2 details publicly before a provisional patent application is filed.
