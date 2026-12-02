# Printed test version, package "head": hand-over (P-head model, 2 December 2026)

Module: `proto/cad/p1/fdm/pkg_head.py` (`python3 fdm/pkg_head.py [--only M-G01,M-G02] [--fast] [--no-checks]`).
Report: `proto/cad/p1/fdm/out/head_report.txt` (printcheck and slicecheck per STL, then my check rows HD-..).
STL, BREP, pictures: `fdm/out/stl|brep|png/M-G0x_*.{stl,brep,png}`. The r4 model is not edited: the module changes r4
parameters in its own process only (list `OVERRIDES` at the top of the module) and swaps three r4 helpers while it builds
(the bolt guide without the r4 tongue, the USB shroud with a chamfer under its shelf, the cap's USB cuts).

All parts PLA. Black: base, cap, button, plug, bolt, plate. White or natural: tray, window segments.

## 1. Parts

### M-G01 head base (absorbs M-S02 floor spacers)
| | |
|---|---|
| Differs from r4, why | Foot's underside raised 0.5 to z 37.0, flush with the floor: the whole underside is one flat bed face (r4: foot 0.5 lower than the floor, a 71 mm wide ceiling that cannot print). Finger room under the foot +0.5. Floor spacers and silicone washers absorbed: solid bosses dia 8 to z 40.8 (r4 40.0 + 0.8 silicone) with M3 passes dia 3.5 (0.5 x 45 at the bed): the M3 x 8 screws keep the r4 engagement in the neck's inserts (3.64, r4 row HEAD-M22), the clamp now runs through PLA. Spring tongue redrawn (see latch). Crush lands 0.35 proud (r4 0.45): 0.05 into the cap's pads. USB shroud: channel and window 0.30 round the socket's shell (r4 0.15), brow raised to z 51.19 (0.29 over the shell, r4 0.05), brow lead-in removed (the 0.29 gap is the lead-in), 45 deg chamfer under the shelf's +x end (it hung 1.0). |
| Print position | As assembled, underside on the bed (80 x 80 x 16.1). |
| Designed supports | 4 fin combs under the keys' 20 deg coned undersides (fins 0.5 at 1.5 pitch, 0.2 under the face, 0.3 off the key block), standing on the foot's top face (no bed below them); 1 comb under the shroud's brow (5 fins, standing on the window's floor). Off: pull each comb out outward by its tab with flat pliers. The foot top and the window floor are not contact faces. **The supports stand on the part (one fused layer), not on the bed: lead to rule (definition 2.4).** |
| Fits (measured) | Bolt in the guide pocket 0.300 (HD-F03; bolt's bottom edges 0.5 x 45, r4 0.3, to clear the pocket's R0.5 roots). Plate on the floor: overlap 0, pack 0.06 over it as r4 (HD-F05). Crush lands 0.050 at all four (HD-F06). Overlap 0 with plate, bolt, tray, pack, board (HD-F01). Board, posts, M2 inserts 94459A120, M2 x 6 flat heads as r4. |

### M-G09 latch bolt and the spring tongue (on the base)
| | |
|---|---|
| Differs, why | Bolt 4.7 wide (r4 5.0): 0.30 a side in the guide pocket and the cap's slot (5.3). Tongue: 1.2 thick x 12.5 tall (z 37.0-49.5) x 24 long round the axis (r4 1.2 x 8 x 20, hanging from z 41.5, which cannot print): it stands on the bed in a slit through the floor (r 29.8-33.7), its bottom rests on the neck top. It bends in the plane of the layers. Preload 0.4 into the bolt as printed (as r4). |
| Print position | Bolt on its side (profile, lug and 1.0 chamfer in the bed plane): no support. |
| Strain, force | Tongue as a straight cantilever 21.4 from its root to the bolt's centre line (est.): strain 0.16 % at rest (0.4 preload; limit 0.3 % held) and 0.79 % with the bolt pushed in 1.6 (limit 1.0 % in use) (HD-L01); force on the bolt 0.73 N at rest, 3.6 N pushed in (est., HD-L02). Free end pushed in keeps 0.46 to the slit's inner edge (HD-L03). Tongue to the plate 1.86 (HD-F02). |
| Bolt fits (measured) | In the cap's slot (locked): see HD-F04 (side 0.30, tip 0.20 short of the slot's back = end of travel, 0.20 over its top). Pushed in fully at the entry angle: 0.297 to the latch pad (HD-M04); in use the pad pushes the bolt by sliding on its 1.0 chamfer, as r4. |

### M-G02 head cap
| | |
|---|---|
| Differs, why | Printed top face down (the seen top is the bed face). Button hole straight r 11.6 with a 45 deg seat under it (r + z = 65.9) for the rigid button. USB opening the plain 13.2 x 7.3 stadium (no strap notch, anchor recess, counterbore: no TPU cover). The bolt slot is open at its bottom (its floor would print as a one-sided ledge; its flanks are the stop). Pads, pockets (20 deg cone, 12 deg turn), latch pad, pinhole, grip ribs, window slots: as r4. |
| Print position | Rotated 180 deg about x, plate top on the bed (81 x 80 x 15.6). Pads' tops are 45 deg in r4 already. |
| Designed supports | 4 combs in the pockets under the coned lips (fins 0.5 at 1.5 pitch, standing on the pocket roof z 49.5, which is 0.5 over the key, not a contact face), out inward by the strip; 3 combs in the window slots (fins 1.5 pitch, standing on the BED outside the cap, 0.35 off the upper lip), out outward by the tab; 1 comb in the USB opening (fins 1.5 pitch standing on the bed outside the cap, reaching in at 45 deg), out outward. |
| Fits (measured) | Path (HD-M01): cap with button, segments and plug lowered 17 mm at -12 deg in 9 steps, then turned home in 12 steps of 1 deg: overlap 0.000 mm3 at every step with the base (lands apart, bolt pushed in), board, board parts near the path, pack and tray. Smallest distances (HD-M02, at 1 and 0 mm over the seat at -12 deg, at -6 deg and home): board 0.40, parts 0.39, pack 0.82, tray 0.30; base 0.02 (the keys come down onto the lips' start as the turn begins; at home they bear on the lips by design). Lands (HD-M03): 0 overlap while lowered and up to -2 deg, then 0.58 / 1.04 mm3 (4 lands) at -1 / 0 deg: the pads ride on only in the last 2 deg. Tray to cap locked 0.30 (HD-F13). |

### M-G03 button (rigid, floating)
| | |
|---|---|
| Differs, why | Rigid PLA frustum (r4: sealed TPU membrane insert): top flush r 11.3 (0.30 in the hole r 11.6), 45 deg cone to r 12.1 at its flat underside z 53.8; it seats on the plate's 45 deg seat from below and cannot come out upward; a nub dia 3.0 to z 53.6 rests 0.20 over the switch's plunger (z 53.4). Not sealed. Top flush (r4 0.5 under) so that the underside keeps 0.3 to the 52.9 parts when pressed 0.6. |
| Print position | Top face down, 24 x 24 x 1.0; the cone is 45 deg. No support. |
| Fits (measured) | On its seat: overlap 0; pressed 0.3: 0.21 in the hole (HD-F07). Nub 0.200 over the plunger (HD-F08). Pressed 0.6: 0.30 to every board part but the switch, 0.20 to the switch body, 1.0 to the tray (HD-F09). The switch bottoms after 0.2 + 0.25 (travel est., UNCONFIRMED) = 0.45. |

### M-G07 USB cover = rigid plug
| | |
|---|---|
| Differs, why | Rigid PLA plug (r4: TPU stopper, tongue, strap and anchor flange: needs a soft part). Stadium 12.8 x 6.9 (0.20 a side), from the plane y 38.60 to r 39.90 (0.1 under the wall), three crush ribs (two on the top flat, one on the bottom) 0.8 wide, 0.35 proud (0.15 crush), 30 deg lead-in; fingernail tab 5.0 x 1.0 standing 0.8 proud at its bottom edge. Not tethered, not sealed. |
| Print position | Standing on its inner face (12.8 x 7.6 x 2.2). No support. |
| Fits (measured) | Body 0.200 to the opening, ribs 0.163 mm3 into its flats (HD-F10); 0.40 to the shroud, 1.30 to the board (HD-F11). The ribs grip over about 0.7 of length (the wall is 1.5 thick): the hold is light (est.). |

### M-G05 spreader plate
| | |
|---|---|
| Differs, why | PLA 1.0 thick from z 38.5 (r4 aluminium 0.5 on 0.5 silicone): no heat to spread in a cold test; it fills the silicone's height so the pack's seat stays z 39.5. Same outline and stop cuts. Cut from the tongue's slit to its edge (r 29.5-37.0, 173-217 deg) where the tongue stands. |
| Print position | Flat, 70 x 34.8 x 1.0. |

### M-G06 light tray
| | |
|---|---|
| Differs, why | White PLA. Hoop r 34.40-35.30, baffles r 36.50-37.40, end walls 1.5 deg: all 0.90 (r4 0.70 to 0.81). Pads stay dia 2.0 x 0.57 tall (under the "pin dia 3" rule; they are stubs, not pins: lead to rule). |
| Print position | As assembled, sheet on the bed. No support. |

### M-G08 window segments (3, one file)
| | |
|---|---|
| Differs, why | White PLA; inner face r 37.80 (r4 37.91) so its foot is 0.92 wide; held by two crush ribs on each end (0.35 proud into a 0.20 end gap: 0.15 crush) in place of silicone adhesive. |
| Print position | Upright on its flat foot, 8.7 x 45.5 x 1.6. No support. |
| Fits (measured) | Ribs 0.87 mm3 into the slot ends (3 x 4 ribs), 0.40 to the tray (HD-F12). |

## 2. Interfaces I changed
1. Head base to the drum top's neck (top is master): the base's underside is flat at z 37.0 everywhere (foot raised 0.5). Nothing of the base goes below z 37.0. The neck top is unchanged. The tongue's bottom (r 32.2-33.4, 175-217 deg) lies on the neck top at z 37.0 and slides on it when the bolt is pushed: the neck top must be flat there (not checked against the printed drum top).
2. No other interface changed: screws, inserts, posts, board, pack as r4.

## 3. Assembly: what the founder does differently from BUILD.md
1. Take the designed supports off every head part before anything else (see each part's `remove`).
2. Heat-set the four M2 inserts (94459A120) flush into the base's posts.
3. There are no floor spacers, no silicone washers, no sponge disc, no silicone under the plate: the M3 x 8 screws with their washers go straight through the base's bosses into the neck's inserts. Turn each until the head sits on its washer, then one eighth of a turn more, no further (PLA creeps).
4. Lay the printed plate on the floor (it is 1.0 thick, no silicone under it).
5. Put the bolt into its guide from above, pushing the spring tongue back with it.
6. Press the three window segments into the cap's slots from inside, ends first (crush ribs: no glue).
7. Drop the button into the cap's hole from inside (cone up) before the cap goes on.
8. Push the USB plug into the cap's opening from outside; pull it out by its tab to charge.

## 4. Print table (PrusaSlicer, standard settings of the definition)
| Part | Size (mm) | Time, filament | Supports |
|---|---|---|---|
| M-G01 base | 80 x 80 x 16.1 | 98 min, 15.3 g | 5 designed (0.07 cm3); slicer's own support wish 541 mm (information only) |
| M-G02 cap | 81 x 80 x 15.6 | 74 min, 12.1 g | 8 designed (0.44 cm3); slicer's wish 1662 mm (information only) |
| M-G06 tray | 75 x 73 x 1.4 | 23 min, 3.6 g | none |
| M-G05 plate | 70 x 35 x 1.0 | 12 min, 2.7 g | none |
| M-G09 bolt | 6 x 11 x 4.7 | 3 min | none |
| M-G03 button | 24 x 24 x 1.0 | 2 min | none |
| M-G07 plug | 13 x 8 x 2.2 | 1 min | none |
| M-G08 segment (x3) | 9 x 46 x 1.6 | 1 min each | none |

## 5. Not checked / open for the lead
1. Supports that stand on the part (base: under the four keys and the brow; cap: in the four pockets) are fused by one layer to a hidden face: definition 2.4 says "never fused". Lead to rule, or a different solution (e.g. separate key inserts).
2. PLA creep under the M3 clamp (the r4 steel spacers are gone): the screws may need re-tightening after a day (est.).
3. Tray pads dia 2.0 x 0.57 (pin rule dia 3).
4. The tongue's bottom slides on the neck top: not checked against the printed drum top (top package).
5. The plug's hold (three ribs over 0.7 mm) and the cap's turning torque on the 0.05 lands are estimates, not measured.
6. The whole-lid fit (integrate.py) is not run by me.
7. The slicer still wishes support on base (541 mm) and cap (1662 mm) where the designed supports are (its 40 deg rule and the 0.2 gaps): information only per run_package, not looked at place by place.
8. The cap's turning torque on the four 0.05 lands in PLA, and the bayonet's clamp at home, are not computed (est.: turns by hand, as the r4 0.15 in nylon).
9. The tongue rests 0.4 into the bolt as printed (its preload): the assembled BREP of the base overlaps the bolt by 19 mm3 by design (HD-F02); integrate.py must expect it.

## 6. For the top package (drum top M-T01: its neck top z 37.0 is the master face)
1. The head base now sits on the neck top with one flat underside at z 37.0 everywhere (the foot no longer hangs 0.5 below it outside r 35.6).
2. The latch's spring tongue stands on the neck top at r 32.2 to 33.4, 175 to 217 deg, and slides on it when the bolt is pushed in (up to 2.0 mm inward at its free end): please keep the neck top flat and free of features there (r 29.5 to 33.7).
3. The four M3 x 8 screws (91292A112) with washers 93475A210 go through the base's bosses (top z 40.8, passes dia 3.5) into the neck's M3 inserts: the same screw head height and thread engagement as r4 (3.64).
