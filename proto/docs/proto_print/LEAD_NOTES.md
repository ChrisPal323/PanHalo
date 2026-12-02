# Printed test version: the lead's notes for the engineers

Read this file when you start and again before each commit: rulings made while you work are added at the end.

1. The founder's printer has a 350 mm class bed and prints PLA only. Supports are OFF in his slicer: what your STL needs, it carries.
2. Nothing of the r4 model is edited. If an r4 builder cannot give you what you need, build that piece yourself in your package module.
3. The lead pushes to the remote. You commit only your own files (`git add <files>`, never `git add -A`); if git reports `index.lock`, wait five seconds and try again; never rebase, reset, stash, amend or push.
4. One python job at a time, always as `bash -c "ulimit -v 4500000; timeout <seconds> python3 ..."` from `proto/cad/p1`. Never run `checks.py`, `export.py`, the whole `assembly.build()`, a ray test or a sweep of the whole lid: the lead does the whole-lid work.
5. While you iterate on a part, call `run_package(..., slicer=False)` (seconds); the last run of the package is with the slicer.
6. A fastener or insert that is not on BUILD.md's buy list needs the lead's yes: write the question into your hand-over and go on with the nearest listed one.

## Rulings, 2 December, 06:00 (after the rim package's hand-over)

7. **Self-cut holes in thin bosses.** Where the wall round a self-cut M3 hole is under three walls (1.35), the hole is dia 2.8 (not 2.7) and the hand-over's assembly text says "until the head sits, then one eighth of a turn". This applies to the top ring's 12 bosses (wall 1.20 accepted, engaged length 5.2 accepted: RIM-P15 becomes a pass with these numbers) and to any other boss of that kind in any package.
8. **The dome's print time (27.6 h with its web) is accepted.** Because one failed dome costs a day, the rim package adds a small proof piece, printed before the dome: a 30 degree slice of the dome from the foot to the hole WITH its part of the web (file M-D01_dome-test-slice, about one hour of printing, est.), so that the founder sees the stair, the web and how it pulls out before he starts the long print. It is listed in the hand-over's assembly text ("print this slice first; the web must pull out by hand and the underside must be clean enough").
9. The rim package's concentric rings on shelves (instead of radial fins) and the stair on the dome's underside are accepted in principle; the independent check looks at them hard (removal, bridges of the shelves, the stair's treads).
10. Wherever a hand-over says "tighten until ...", it gives a feel a person can judge (head seated plus a fraction of a turn), never a torque alone.

## Rulings, 2 December, 06:50 (after the drum package's hand-over)

11. **Air paths keep their r4 open area within 5 %**, because the smoke test is about flow. Where the 0.9 wall rule would close a perforated or slotted part (the inlet guard's holes, the basket's slots, the cartridge frame's grid, the hub's windows), open the pattern instead of accepting the loss: the inlet guard gets hexagonal holes 3.0 across flats with 0.9 webs (open share about 59 %, as r4's dia 2.4 on 3.0 pitch); the same thinking for the other perforated parts. Every package that owns an air path states its smallest section against r4 in its check rows.
12. No proof slice for the lower drum (7.7 h is short enough to print again). The dome keeps its slice (ruling 8).
13. The drum's new material near its neighbours (bore ring wall, sleeve cone and skirt r 37.4, the fill under the seam lip, the bellmouth cone) is checked by the lead in the whole-lid run against the cartridge cap's chimney and the fan wheel; the cart and top engineers design to the drum's hand-over ("For the top package", "Interfaces I changed").

## Rulings, 2 December, 06:55 (after the head package's hand-over)

14. **A designed support that cannot stand on the bed stands on a hidden, non-functional face of the part WITH A 0.2 GAP UNDER IT as well** (one empty layer below its foot, one above its top): never fused to the part at either end. `printcheck` accepts this (it reports the support's first layer as "on-gap"). Give such a support a foot strip 1.5 wide that ties its fins together at the bottom, so that its first layer holds. This applies to the head base (key combs, brow comb), the head cap (pocket combs) and any other package.
15. Screws that clamp through PLA where r4 had a steel spacer or sleeve (head base on the neck, drum columns): accepted; the assembly text adds "check these screws again the next day; if one has gone slack, one eighth of a turn".
16. The light tray's pads (dia 2.0, lower than their diameter) are not pins in the sense of rule 2.3: accepted.
17. **The top package reads `HANDOVER_head.md` section 6** as well as the drum's hand-over: the neck top must be flat and free of features between r 29.5 and 33.7 from 170 to 220 degrees (the latch's spring tongue stands and slides there).
18. **Light:** the tray M-G06 and the three window segments M-G08 must be printed in white or natural (uncoloured) PLA if the founder wants to see the lit band; in black PLA they fit but pass no light. The head package writes this into the two parts' `notes`; the assembly text says it.
