# P1 CAD package (CadQuery 2.8)

The 3D model of prototype P1 with Module B, built so that two engineers can finish its two halves in parallel.
Read in this order: `INTERFACES.md` (what the halves and the boards promise each other), `DESIGN_NOTES.md` (the
design points the lead's rulings changed, worked out), `params.py` (every dimension, with its source).

## Run

```
python3 params.py            # derived numbers (heights, seam, rim stack, basket band); --md writes PARAMS_P1.md
python3 assembly.py          # builds every part, prints the mass budget (about 15 s)
python3 checks.py            # every check -> out/checks_p1.txt and .json (about 2.5 min); --quick skips interference and sweeps
python3 export.py            # STEP per part and of the assembly, masses, part list, bought-part report, unconfirmed list -> out/
python3 sketches.py          # section and plan sketches cut from the CAD -> drawings/sketch_*.svg
python3 studies/seam_study.py | basket_slots_study.py | rim_stiffness_study.py | moduleB_pressure.py
```

`checks.py` exits with 1 if any check fails; OPEN rows are tracked items for the lead or the engineers.

## Files

| File | What | Owner |
|---|---|---|
| `params.py` | every dimension (CAD frame: r, z mm, z = 0 at the dome's outer surface at r 46); each line carries its source | both (a change to an interface value goes through INTERFACES.md first) |
| `fits.py` | design rules and fit allowances by JLC process (R1 section 6), fit classes (architecture 2.2), the M3 fastener library with cutters | both |
| `lib.py` | the `Part` record, `Profile` (r-z outlines with arcs and fillets), solids helpers, distance and volume tools | both |
| `bought/catalog.py` | models of the bought parts at their datasheet sizes, worst-case envelopes, the DIMS table with tolerances and status | both |
| `lid_dome_rim.py` | dome M-D01, rim stack M-D02..05, silicone ring and gaskets SR-01..03, rim hardware: **real** | lid engineer |
| `lid_hub_cart.py` | hub M-H01, clamp nut M-H02, G1/G2, cartridge (cap M-C01, chimney M-C03, frame M-C04, carbon, pack, magnets): **skeleton** | lid engineer |
| `lid_basket.py` | basket M-K01 with its 116 slots, mesh sleeve, retainer M-K02: **real** | lid engineer |
| `puck_drum_b.py` | Module B lower drum M-FB01 (skeleton), guard M-F01 (real), guard clamp ring and G3, blower, sponge, sensor tab, thermostat, probe | puck engineer |
| `puck_top.py` | drum top with the neck M-T01 (skeleton), plate M-T02 (real), gap pad, power board envelope and screws | puck engineer |
| `puck_head.py` | head shell M-G01, light ring M-G04, top cap M-G02, button M-G03 (skeleton), head board envelope, battery, cable | puck engineer |
| `assembly.py` | collects every module's parts; mass budget groups | both (add a module to `MODULES`) |
| `checks.py` | interference, sweeps, clearances, process rules, flow areas against CAD V4, ruled numbers, mass | both (add rows for new parts) |
| `export.py`, `sketches.py` | outputs | - |
| `studies/` | the calculations behind DESIGN_NOTES.md | - |
| `out/` | STEP files, masses, check reports | generated |
| `drawings/` | sketches now; PDF drawings of every machined and sheet part later | - |
| `order/` | order sheets per JLC site (later) | - |
| `STATUS.md` | the job's progress log | - |

## How to add or finish a part

1. Put its dimensions in `params.py` with a source on the line.
2. Build it in your group's module and return a `lib.Part`: part number, name, group, process (a key of
   `fits.PROCESS`), material, the shape in its locked, assembled position, density or fixed mass, its r-z profile if
   it is revolved (the wall check uses it), `rules` (declared feature sizes), its assembly step and direction, and
   `level` ('real' when it is ready for a drawing).
3. Perforated or very detailed parts give an `envelope` for the interference and sweep checks.
4. Run `checks.py`. Zero interference (0.02 mm3), clear sweeps, clearances and process rules are the acceptance
   (architecture 8.1).
5. Parts touch only with `contact_gap` (0.03 mm) between them, as in CAD V4.

## Levels today

- **Real:** dome, rim (rings, silicone, gaskets, hardware), basket and its mesh and retainer, guard, plate.
- **Skeleton:** hub, nut, cartridge cap, chimney, frame, lower drum, drum top with neck, head shell, top cap,
  button, light ring: every interface surface in its final place; the details listed in each part's notes are to
  add.
- **Envelope:** power board, head board, sensor tab (until the board jobs deliver their STEP files), pleat pack,
  battery pack (worst case), blower (nominal body plus a worst-case envelope), cable.
