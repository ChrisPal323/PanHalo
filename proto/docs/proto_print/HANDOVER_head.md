# Printed test version, package "head": hand-over (P-head model 2 December 2026; corrected after CHECK_head.md, P-head correct; follow-up of ruling 76, section 9; follow-up 2 of 2 December, ruling 85, section 10)

Module: `proto/cad/p1/fdm/pkg_head.py` (`python3 fdm/pkg_head.py [--only M-G01,M-G02] [--keep] [--fast] [--no-checks]`; `--keep` with `--only`
re-runs only those parts and keeps the other parts' table rows and report lines of the last run; the check rows need a full run).
Report: `proto/cad/p1/fdm/out/head_report.txt` (printcheck and slicecheck per STL, then my check rows HD-..).
STL, BREP, pictures: `fdm/out/stl|brep|png/M-G0x_*.{stl,brep,png}`; parts with designed supports also `*_below.png`. The r4 model
is not edited: the module changes r4 parameters in its own process only (list `OVERRIDES` at the top of the module) and swaps three
r4 helpers while it builds (the bolt guide without the r4 tongue, the USB shroud with a chamfer under its shelf, the cap's USB cuts).

All parts PLA. Black: base, cap, button, keeper, plug, bolt, plate. White or natural: tray, window segments (ruling 18).

Designed supports (rulings 14, 20, 21), the same on every comb: fins 0.5 thick at 1.5 pitch (1.2 under the brow); the fin top one
layer (0.2 in z) under the face it carries, following the face where it slopes (the cap's window-slot combs: 0.32 under the 45 deg
lip, so that they keep 0.30 in plan from it, ruling 85); toothed tops (see each part: the fins here are
0.95 to 1.3 long, too short for 1.0 teeth 1.5 apart, so each fin has two short teeth at its ends and stops 0.8 under the face
between them: one tooth in the middle left the key's tip a 0.68 ledge and the pocket lip's entry a 0.70 ledge); a comb that
cannot stand on the bed stands on a hidden face with one empty layer under its foot strip (1.5 wide or more), and that hidden face
is cut to the 0.2 grid under the comb. Measured layer by layer in rows HD-S-G01 / HD-S-G02 (no layer of the part lies on a support
and no support lies on the part without one empty layer) and in 3D (smallest distance support to part 0.14 or more: 0.2 in z
under a 45 degree face).

## 1. Parts

### M-G01 head base (absorbs M-S02 floor spacers)
| | |
|---|---|
| Differs from r4, why | Foot's underside raised 0.5 to z 37.0, flush with the floor: the whole underside is one flat bed face. Floor spacers and silicone washers absorbed: solid bosses dia 8 to z 40.8 (r4 40.0 + 0.8 silicone) with M3 passes dia 3.5 (0.5 x 45 at the bed): the M3 x 8 screws keep the r4 engagement (3.64). Spring tongue redrawn (see latch). Centring lands 0.28 proud (r4 0.45): top r 37.68, 0.02 nominal gap to the cap's pads (ruling 26). USB shroud: channel and window 0.30 round the socket's shell (r4 0.15), brow at z 51.199 (print 14.2, 0.30 over the shell; r4 50.95), brow lead-in removed, 45 deg chamfer under the shelf's +x end. The step outside the rim wall at 28.7-33.1 deg (r 37.40-38.20) lowered from z 38.98 to 38.80 (print 1.8): 0.20 under the cap's pad bottom as the cap is set down (C-head-11). Hidden faces under the combs cut to the 0.2 grid: the foot top under each key comb to z 38.4 (r 37.45-39.55, 0.1 deep), the USB window's floor under the brow comb to z 47.2 (0.09 deep). |
| Print position | As assembled, underside on the bed (80 x 80 x 16.1). |
| Designed supports | 4 key combs: fins r 37.90-38.85 (outside the key block's R0.5 root fillet), teeth r 37.90-38.20 and 38.55-38.85, foot strip r 37.75-39.25 at z 38.6-39.0 (print 1.6-2.0) over the foot cut to 38.4 (one empty layer), grip block r 38.90-39.25 to z 40.2; the key's underside (the bayonet's bearing face) is carried at 1.5 pitch. 1 brow comb: 5 fins, top z 51.0 on y 37.55-38.05, foot strip y 36.70-38.20 at z 47.4-47.8 over the floor cut to 47.2, tab out of the window. Off: pull each comb out by its tab with flat pliers (key combs outward, brow comb out of the window). Smallest distance support to part 0.155 (key combs) and 0.200 (brow) (HD-S-G01). |
| Fits (measured) | Bolt in the guide pocket 0.300 (HD-F03). Plate on the floor: overlap 0, pack 0.06 over it as r4 (HD-F05). Centring lands: gap see HD-F06. Overlap 0 with plate, bolt, tray, pack, board (HD-F01). Board, posts, M2 inserts 94459A120, M2 x 6 flat heads as r4. |

### M-G09 latch bolt and the spring tongue (on the base)
| | |
|---|---|
| Differs, why | Bolt 4.7 wide (r4 5.0): 0.30 a side in the guide pocket and the cap's slot (5.3). Tongue: 0.9 thick (r 32.45-33.35; ruling 76: moved 0.15 outward from r 32.3-33.2) x 12.5 tall (z 37.0-49.5) x 25 long round the axis (r4 1.2 x 8 x 20, hanging from z 41.5, which cannot print), standing on the bed in a slit through the floor (r 29.5-33.7); R0.8 in both inside corners at its root (ruling 25), root block 2.0 deg long (219.2-221.2 deg; it joins the post at 225 deg, 2.4 or more from its insert hole's axis); bed edges chamfered 0.15 x 45 inside and 0.65 x 45 outside (and 0.4 x 45 on the slit's bed edges), so that its bottom is the line r 32.6-32.7 at z 37.0 (as before) and its outer chamfer passes 0.21 square to the neck's trench edge (r 33.0, z 37.0). It bends in the plane of the layers. Preload 0.35 into the bolt's flat inner face as printed (measured, HD-L00; r4 0.4; was 0.2). Its top outer edge has a 0.6 x 45 chamfer: the bolt, put in from above, lands on it with its lowest inner edge (HD-F19) and pushes the tongue back. A free arm: it is carried by its root alone (ruling 25). |
| Print position | Bolt on its side (profile, lug and 1.0 chamfer in the bed plane): no support. |
| Strain, force | See HD-L01 to HD-L03 (lever to the bolt's root-side edge, less half the fillet; strain with the tongue printed 0.15 thicker against ruling 25's 0.8 %). Section, length and preload measured on the solid (HD-L00); force at rest about 0.22 N (HD-L02, est.); the bolt must slide freely in its pocket; if it does not spring out, see assembly line 6. |
| Bolt fits (measured) | In the cap's slot (locked): HD-F04 (side 0.30, tip 0.20 short of the slot's back = end of travel, 0.20 over its top). Pushed in fully at the entry angle: HD-M04. |

### M-G02 head cap
| | |
|---|---|
| Differs, why | Printed top face down (the seen top is the bed face). Button hole straight r 11.6 with a 0.2 x 45 chamfer on its seen edge and a 45 deg seat under it (r + z = 65.9); a recess r 14.5, z 53.6-54.0 in the plate's underside for the button keeper M-G03b (the plate keeps 0.6 over it). USB opening the plain 13.2 x 7.3 stadium (no TPU cover). The bolt slot is open at its bottom (its floor would print as a one-sided ledge; its flanks are the stop). Pocket roofs cut 0.1 higher (z 49.6, print 5.0) under the four pocket combs. Wall behind the pockets 0.80 (accepted, ruling 27). Pads, pockets (20 deg cone, 12 deg turn), latch pad, pinhole, grip ribs, window slots: as r4. |
| Print position | Rotated 180 deg about x, plate top on the bed (81 x 80 x 15.6). |
| Designed supports | 4 pocket combs: fins r 37.60-38.90, teeth r 37.60-38.00 and 38.50-38.90, standing on the pocket roof (a hidden face 0.6 over the key's top) with one empty layer under the foot strip (z 49.4-49.0 = print 5.2-5.6, r 37.10-38.90, 0.30 short of the uncut roof at both ends); the lip faces are carried at 1.5 pitch. 3 window-slot combs on the bed outside the cap (needed: without them the lower lip's ridge with the chamfer starts in mid-air, printcheck ledge 23.52 mm at print z 1.8 in each slot), fins r 38.55-40.8, 0.30 off the slot ends, teeth r 38.55-38.85 and 39.30-39.70 (the ridge), their tops 0.32 under the 45 deg lip (ruling 85: 0.300 in plan from the lip and its chamfer in every layer, no lip directly on a comb; supcheck ok); the lower lip is the segment's seat: carried at 1.5 pitch. 1 USB comb on the bed outside the cap: fin region 0.30 in plan off the opening's round ends and 0.2 under its lower flat (print z 9.0, on the grid), the fins end 0.8 under the flat on y 39.0-39.5. Off: pocket combs by the strip's inner edge with flat pliers (inward); slot and USB combs by their tabs, outward. Smallest distance support to part: pockets 0.187, slots over 0.171 (0.300 in plan, supcheck), USB 0.171 (HD-S-G02). |
| Fits (measured) | Path HD-M01 / HD-M02 (cap with button, keeper, segments and plug lowered 17 mm at -12 deg in 9 steps, turned home in 12 steps of 1 deg): see rows. Centring lands never overlap (HD-M03). Tray to the cap locked HD-F13. |

### M-G03 button (rigid, floating) and M-G03b button keeper (new, ruling 24)
| | |
|---|---|
| Differs, why | Button: rigid PLA frustum (r4: sealed TPU membrane insert): top flush r 11.3 (0.30 in the hole r 11.6), 45 deg cone to r 11.9 at its rim's flat underside z 54.0 (0.3 under the hole's edge: it cannot come out upward); the disc 0.8 thick (four layers, underside z 53.8) inside r 11.0, 45 deg up to the rim band r 11.2-11.9 that stays at z 54.0 (ruling 76); a nub dia 3.0 to z 53.6, 0.20 over the switch's plunger (z 53.4) with the button on its seat. Keeper: a ring r 11.6-14.3, z 53.1-54.0, pressed into the cap's recess by four crush ribs (0.8 wide, 0.15 into the recess wall over its lower 0.2; 45 deg lead-in from 0.15 proud at the top, because the recess is only 0.4 deep); its lip r 11.6-12.2 lies under the button's rim r 11.9 (0.3 overlap); the lip's stop face is a 45 deg cone (z 53.2 at r 11.6, 53.5 at r 11.9), its underside z 53.0. In use the button stands on the plunger with its rim 0.3 over the lip (0.21 square to the cone); pressed until the switch bottoms (0.45, est.) it is still 0.05 over it; with the cap off it falls onto the lip and stays in the cap. Over the transistors Q4, Q5, Q7 (top z 52.9) the keeper has only its ring inside the recess (bottom z 53.6) along the r4 relief arcs 20-62.5 and 226-258.5 deg (home and the whole 12 deg turn); elsewhere its underside is z 53.1. The lip covers 285 deg. Not sealed. |
| Print position | Button top face down (24 x 24 x 1.0; its top edge is the 45 deg cone: no extra chamfer needed). Keeper upside down, the recess face on the bed (29 x 29 x 1.0; the lip's cone is 45 deg: a flat lip hung 0.6 and the slicer wanted 41 mm of support). No support. |
| Fits (measured) | HD-F07, F08, F09, F15, F16, F17. |

### M-G07 USB cover = rigid plug
| | |
|---|---|
| Differs, why | Rigid PLA plug (r4: TPU stopper with strap and anchor). Stadium 12.8 x 6.9 (0.20 a side) from y 38.60 to r 39.90, four crush ribs 0.8 wide, 0.35 proud (0.15 crush), 30 deg lead-in: two on the upper flat, one on each round end; none on the lower flat, which prints over the USB comb and may sag 0.3 (C-head-10). Fingernail tab 5.0 x 1.0 standing 0.8 proud at its bottom edge. Not tethered, not sealed. |
| Print position | Standing on its inner face (13.5 x 7.3 x 2.2). No support. |
| Fits (measured) | HD-F10, HD-F11. The ribs grip over about 0.7 of length (the wall is 1.5 thick): the hold is light (est.). |

### M-G05 spreader plate
| | |
|---|---|
| Differs, why | PLA 1.0 thick from z 38.5 (r4 aluminium 0.5 on 0.5 silicone): no heat to spread in a cold test; it fills the silicone's height so the pack's seat stays z 39.5. Same outline and stop cuts. Cut from the tongue's slit to its edge (r 29.5-37.0) where the tongue stands. |
| Print position | Flat, 70 x 34.8 x 1.0. |

### M-G06 light tray
| | |
|---|---|
| Differs, why | White PLA. Hoop r 34.40-35.30 and end walls 1.5 deg: 0.90. Baffles r 36.81-37.40 (0.59, one wide line; ruling 23 says 36.80: the LEDs' outer corners measure r 36.509 on the board model, so 36.81 keeps 0.30 to them; r4 36.70, which overlapped nothing only because r4's baffle was 0.70). 0.29 to the cap's pads r 37.70 as they pass (r4 0.30). Pads dia 2.0 x 0.57 accepted (ruling 16). |
| Print position | As assembled, sheet on the bed. No support. |
| Fits (measured) | HD-F13, HD-F14 (tray to the LEDs and every board part). |

### M-G08 window segments (3, one file)
| | |
|---|---|
| Differs, why | White PLA; inner face r 37.80 (r4 37.91) so its foot is 0.92 wide; held by two crush ribs on each end (0.35 proud into a 0.20 end gap: 0.15 crush) in place of silicone adhesive. `asm` holds the three pieces in their places (ruling 28). |
| Print position | Upright on its flat foot, 8.7 x 45.5 x 1.6. Print the three together on one plate; a 3 mm brim (est.). No support. |
| Fits (measured) | HD-F12. The seat they sit on (the slot's lower lip) is printed over the slot combs: up to 0.3 of sag (rule 2.3). |

## 2. Interfaces I changed
1. Head base to the drum top's neck (top is master, nothing of the neck changed): the base's underside is flat at z 37.0 everywhere (foot raised 0.5); nothing of the base goes below z 37.0. The spring tongue is a free arm (ruling 25): it needs nothing under it. At z 37.0 its bottom is only the line r 32.6-32.7 (175.4 to 219.0 deg; the same line as before ruling 76); at r 33.0 its outer chamfer is 0.3 over z 37.0 (0.21 square to the face); with the bolt pushed in, it moves up to 1.95 inward at the bolt (0.35 preload + 1.6 travel). Checked against the r4 drum top in HD-F18 (0.2 or more needed).
2. No other interface changed: screws, inserts, posts, board, pack as r4. The cap's new recess and keeper are inside the head (cap, button, board).

## 3. Assembly: what the founder does differently from BUILD.md
1. Take the designed supports off every head part before anything else (see each part's `remove`). Then put the cap on the base dry once and turn it: any rub is a stub to file off.
2. Heat-set the four M2 inserts (94459A120) flush into the base's posts.
3. There are no floor spacers, no silicone washers, no sponge disc, no silicone under the plate: the M3 x 8 screws with their washers go straight through the base's bosses into the neck's inserts. Turn each in until the head sits and the screw stops turning easily, then stop. The next day: if one has gone slack, turn it until its head sits again, then stop (ruling 74).
4. Lay the printed plate on the floor (1.0 thick, no silicone under it).
5. Check that the spring tongue moves freely in its slit (press it with a finger); if its first layer stuck to the floor, free it with a knife.
6. Put the bolt into its guide from above: its lower edge lands on the tongue's top chamfer and pushes the tongue back. Push the bolt in with a finger: it must spring back out by itself.
6a. The pack lies loose in its pocket; lay a small folded piece of paper towel on top of it before the board goes on, so that it cannot rattle. Never clamp or squeeze the pack (ruling 72).
6b. The board's four M2 x 6 into the base's inserts: turn each in until the head sits and the screw stops turning easily, then stop; the next day, if one has gone slack, until its head sits again, then stop (ruling 74).
7. Press the three window segments into the cap's slots from inside, ends first (crush ribs: no glue).
8. Put the button into the cap's hole from inside (cone up), then press the keeper M-G03b into the recess round it until it sits flat. The button must rattle freely and must not fall out when the cap is turned over. In use, press the button in its middle (ruling 76).
9. Push the USB plug into the cap's opening from outside. Charge with the head's cap off, so that the charger's heat can get out (the real unit has a metal plate for that); unplug when it is full (ruling 75).
10. If the cap is stiff in the last bit of its turn, a few strokes of a fine file on each of the four small lands of the base (ruling 26).
11. The tray M-G06 and the window segments M-G08 in white or natural PLA, or the lit band does not show (ruling 18).

## 4. Print table (PrusaSlicer, standard settings of the definition)
Final run (slicer on): 9 parts, 0 FAILED; longest free bridge line the slicer draws 0.0 mm on every part (ruling 19).
| Part | Size (mm) | Time, filament | Supports |
|---|---|---|---|
| M-G01 base | 80 x 80 x 16.1 | 97 min, 15.1 g | 5 designed (0.06 cm3); slicer's own support wish 532 mm (information only) |
| M-G02 cap | 81 x 80 x 15.6 | 74 min, 11.9 g | 8 designed (0.41 cm3); slicer's wish 1669 mm (information only) |
| M-G06 tray | 75 x 73 x 1.4 | 23 min, 3.6 g | none |
| M-G05 plate | 70 x 35 x 1.0 | 11 min, 2.7 g | none |
| M-G09 bolt | 6 x 11 x 4.7 | 3 min, 0.3 g | none |
| M-G03 button | 24 x 24 x 1.0 | 2 min, 0.4 g | none |
| M-G03b keeper (new) | 29 x 29 x 1.0 | 1 min, 0.2 g | none |
| M-G07 plug | 14 x 7 x 2.2 | 1 min, 0.1 g | none |
| M-G08 segment (x3) | 9 x 46 x 1.6 | 1 min, 0.1 g each | none |

## 5. Final run and key numbers
`bash -c "ulimit -v 4500000; timeout 2400 python3 fdm/pkg_head.py"` (slicer on), 2 December 22:43 UTC (follow-up 2): 9 parts, 0 FAILED; 34 check rows, 0 FAILED (about 20 min, check rows 993 s).
Supports body by body: `bash -c "ulimit -v 4500000; timeout 900 python3 fdm/supcheck.py fdm/out/stl/M-G02_head-cap.stl fdm/out/stl/M-G01_head-base.stl"`: both ok.
Tongue, measured on the solid (HD-L00): 0.900 thick, 12.50 tall, section 10.85 mm2, I 0.726 mm4, mean r 32.90, root 218.99 deg, free end 175.45 deg,
preload 0.350. Strain 0.123 % at rest, 0.683 % pushed (1.95), 0.797 % pushed and 0.15 thicker (HD-L01, limit 0.80 %); 0.858 % if the 0.15 is all
on its bolt side (preload 0.50, information). Force 0.22 N at rest, 1.25 N pushed; 0.36 / 1.98 N 0.15 thicker; 0.51 / 2.14 N bolt side fat
(HD-L02, est.); 0.77 to the slit (HD-L03); 0.350 to the rest of the base, bolt's lowest inner edge 0.116 outside the top chamfer's edge (HD-F19);
0.212 / 0.913 / 1.711 to the r4 neck at rest / in 1.0 / 1.95 (HD-F18). Supports
(HD-S-G01 / G02): 0.00 mm2 welded either way, contact 4.7 / 12.4 mm2 over one empty layer, smallest distance 0.155 / 0.171 (supcheck: in plan base 0.340 or more, cap
0.300 slot and USB combs, 0.288 pocket combs; 0.00 / 0.01 mm2 of part directly on a piece, no foot directly on the part). Lands 0.020
gap at all four, 0 overlap on the whole path (HD-F06, HD-M03). Tray: 0.301 to the LEDs, 0.290 to the nearest other board part (not
located; the row asks > 0) (HD-F14). Keeper: ribs 0.134 mm3 into the recess, 0.35 to the board parts, 0.37 to the tray (HD-F16);
button rim 0.212 over the lip on the plunger, 0.035 pressed 0.45 (rim band alone 0.035), caught when dropped (HD-F17); nub 0.200 over
the plunger (HD-F08); pressed 0.45: 0.450 to the board parts, 0.350 to the switch body (HD-F09); disc 0.8: 14.1 MPa in A-pla-7's case (HD-L08, est.). Cap path with button, keeper, segments,
plug: 0 overlap at every step; smallest distances base 0.200, board 0.400, parts 0.350, pack 0.820, tray 0.300 (HD-M01, HD-M02).
Plug: body 0.200, ribs 0.132 mm3 (HD-F10). Tongue into the bolt as printed (its preload, declared to the whole-lid check): 16.02 mm3
(HD-F02; was 9.03 mm3 at 0.2 preload).
Pictures looked at: M-G01 (and from below), M-G02 (and from below), M-G03b, M-G07; in the follow-up M-G01 (and a close-up of the tongue) and M-G03; in follow-up 2 M-G02 and M-G02 from below.

## 6. Not checked / open for the lead
1. The slicer's own support wish on base and cap (parts with designed supports: information only) was not looked at place by place.
2. PLA creep under the M3 clamp (ruling 15's next-day check covers it).
3. The plug's hold (ribs over 0.7 mm) and the keeper's hold (ribs over 0.2 mm) are light (est.); the keeper only has to hold a 0.26 g button.
4. The tongue's force at rest is 0.22 N (HD-L02, est., straight beam; r4 0.3): whether the bolt springs out reliably in PLA is not proven; assembly line 6 tests it.
5. Switch travel 0.25 (est., UNCONFIRMED): the keeper's lip clears the pressed button by 0.035 only (HD-F17).
6. The whole-lid fit (integrate.py) is not run by me. The tongue overlaps the bolt by its 0.35 preload as printed, 16.02 mm3 (HD-F02; was 9.03): integrate.py must expect it.
7. The tongue was checked against the r4 drum top only (HD-F18), not the printed drum top (top package not delivered).

## 7. For the top package (drum top M-T01: its neck top z 37.0 is the master face)
1. The head base sits on the neck top with one flat underside at z 37.0 everywhere.
2. The latch's spring tongue (175.4 to 219.0 deg, r 32.45 to 33.35, up to 1.95 inward at its free end) is a free arm: keep everything of the neck at or below z 37.0 between r 29.5 and 33.7 from 170 to 222 deg. The r4 trench there (r 28.0-33.0) may stay; nothing needs to rest under the tongue (ruling 17 is withdrawn by ruling 25).
3. The four M3 x 8 screws (91292A112) with washers 93475A210 go through the base's bosses (top z 40.8, passes dia 3.5) into the neck's M3 inserts: the same screw head height and thread engagement as r4 (3.64).

## 8. Findings of CHECK_head.md and rulings 23 to 28: what was done
| Finding | What was done |
|---|---|
| C-head-1 MAJOR tray on the LEDs | Baffles r 36.81-37.40 (ruling 23); row HD-F14 tray to the LEDs and to every board part. |
| C-head-2 MAJOR slot combs welded | The finding's premise is wrong in part: without the combs printcheck fails (ledge 23.52 mm at print z 1.8, the lower lip's ridge with the chamfer starts in mid-air). Combs kept, rebuilt: no cut by the body, fins 0.30 off the slot ends (were 0.05: the fin's half thickness was not counted), toothed, 0.2 in z under the 45 deg lip (0.141 square to it, ruling 21). |
| C-head-3 MAJOR supports fused on the part | Every comb on a hidden face now has one empty layer under its foot strip (ruling 14); the faces under them cut to the grid; HD-S rows measure it layer by layer. |
| C-head-4 MAJOR tongue root sharp, strain | R0.8 at both root corners, 0.9 thick, 25 long, preload 0.2; strain at the bolt's root-side edge, +0.15 thick, in HD-L01 (limit 0.8 %, ruling 25). |
| C-head-5 MAJOR button not captive | Keeper M-G03b in a recess of the cap (ruling 24); rows HD-F16, HD-F17; keeper in the cap's path HD-M01 / HD-M02. A first keeper with a full lip came 0.20 from Q4, Q5, Q7 (top z 52.9): relief arcs added; the flat lip became a 45 deg cone for the print. |
| C-head-6 MAJOR tongue foot over the trench | Free arm (ruling 25); bed edges chamfered 0.3 / 0.5 so that it keeps 0.2 or more from the neck (a 0.4 chamfer gave 0.141 square to the trench edge); HD-F18; sections 2 and 6 rewritten. |
| C-head-7 MINOR chamfers | 0.3 / 0.5 x 45 on the tongue's bed edges, 0.4 x 45 on the slit's; 0.2 x 45 on the button hole's seen edge (0.4 would leave a knife edge with the seat under it); the button's top edge is already its 45 deg cone. |
| C-head-8 MINOR cap wall 0.80 | Accepted by ruling 27; no change. |
| C-head-9 MINOR lands interference | Lands 0.02 nominal gap (ruling 26); HD-F06, HD-M03 changed to match; assembly line 10. |
| C-head-10 MINOR USB comb 0.216, plug rib | Comb region 0.30 in plan off the opening's ends; plug ribs moved off the supported lower flat onto the round ends. |
| C-head-11 MINOR block 0.02 under the cap | Step lowered to z 38.80 (0.20 gap, on the grid). |
| C-head-12 MINOR cap `differs` text | Corrected (slot open at its bottom). |
| C-head-13 MINOR PLA rows | HD-L04 to HD-L07 added (bolt, keys, lips, ribs). |
| C-head-14 MINOR screw text | Assembly line 3: "until the head sits on its washer, then stop" (ruling 31). |
| C-head-15 MAJOR rulings 20, 21 | Toothed tops (two short teeth per fin, see the head of this file), feet and tops on the 0.2 grid (foot strips at print 1.6, 10.4, 5.2; brow at 14.2; USB flat at 9.0). |
| Ruling 28 | `asm` with the three window segments; print note. |

## 9. Follow-up of 2 December (ruling 76; A-pla-5, A-pla-7; texts of rulings 72, 74, 75)
Work plan, per part:
- M-G01 base, tongue. Print position as before (underside on the bed). Nothing new hangs: the tongue's bed chamfers are 45 deg, the new 0.6 x 45 chamfer is on its top edge (a top face). Change: the tongue moved 0.15 outward (r 32.45-33.35, still 0.9 thick) for 0.35 preload into the bolt. Functional faces: the tongue's outer face (bears on the bolt), its top chamfer (cams the bolt in), the slit's walls.
- M-G03 button. Print position as before (top face down). Nothing hangs: the new underside is the print's top face. Change: the disc 0.8 thick (z 53.8-54.6) inside r 11.0; the rim band r 11.2-11.9 stays at z 54.0. Functional faces: the top (pressed), the 45 deg cone (seats in the cap), the nub (on the switch), the rim's underside (over the keeper's lip).

Changes (one line each):
1. Tongue (M-G01): moved 0.15 outward, r 32.45-33.35 (0.9 thick, 25 long, 12.5 tall as before): preload into the bolt 0.35 (was 0.2), measured (HD-L00).
2. Tongue: bed chamfers 0.15 inside / 0.65 outside (were 0.3 / 0.5): its bottom stays the line r 32.6-32.7, 0.212 to the neck's trench edge (HD-F18).
3. Tongue: new 0.6 x 45 chamfer on its top outer edge: the bolt, put in from above, lands on it and pushes the tongue back (HD-F19, 0.116 margin).
4. Tongue rows from the section measured on the solid: 0.22 N at rest, 1.25 N pushed; strain 0.683 % pushed, 0.797 % pushed at +0.15 (limit 0.80); HD-F18 now at 1.95 inward.
5. Whole-lid check: the declared tongue-into-bolt overlap is now 16.02 mm3 (was 9.03 mm3).
6. Button (M-G03): disc 0.8 thick (four layers, underside z 53.8, was 54.0) inside r 11.0, 45 deg up to the rim band r 11.2-11.9 kept at z 54.0. Why not the rim too: with the rim 0.2 lower it keeps only 0.1 in z over the keeper's lip with the nub on the plunger, and would meet the lip 0.1 into the 0.25 (est.) of travel to the click. Now: nub 0.200 over the plunger (HD-F08), rim 0.212 over the lip (HD-F17, limit 0.10), 0.035 left at full travel; 14.1 MPa in A-pla-7's case (HD-L08, est., was about 25). Part 0.42 g (was 0.32).
7. Texts: tightening rule of ruling 74 for the four M3 x 8 and the four M2 x 6 (base notes, assembly lines 3 and 6b; no "one eighth" left in this package); "press the button in its middle" (button notes, line 8); battery line of ruling 72 (base notes, line 6a); charging with the cap off, ruling 75 (plug notes, line 9).
8. Not done here (done in follow-up 2, section 10): ruling 85 (the cap's window-slot comb teeth 0.30 from the lower lip's chamfer); the base's `differs` still says "crush lands 0.05 into the pads (r4 0.15)", while the lands have a 0.02 gap (ruling 26).

## 10. Follow-up of 2 December (ruling 85, finding A-print-4; texts)
Work plan: M-G02 cap, print position as before (top face down). What hangs: the lower lip of each window slot (the segment's seat, a
45 deg face) starts as a ridge in mid-air at print z 1.81 (r 39.61). Change: only the three window-slot combs; the lip stays as r4.
Functional faces: the lower lip (carried, 1.5 pitch as before), the slot ends.
1. Cap M-G02, window-slot combs: the comb's top follows the 45 deg lower lip 0.32 under it (was 0.20; `SLOT_OFF`); fins, teeth (r 38.55-38.85,
   39.30-39.70), pitch 1.5, strip and tab as before. Measured with `fdm/supcheck.py`: 0.300 in plan to the part in every layer (was 0.188
   at print z 1.8 and 2.4), 0.00 mm2 of lip directly on a comb (was 0.32 to 0.34 per comb). The ridge's first layer (print z 1.8) lies
   on every fin over one empty layer (1.39 mm2 a comb) and over two empty layers for the rest of the fin (1.51 mm2): a 45 deg face 0.3 off
   a support cannot have one empty layer everywhere. printcheck unchanged: ledge 0.60 bracket, bridge 0.8, no new fault.
2. Base M-G01 `differs`: "centring lands 0.02 short of the cap's pads (a gap, no interference: ruling 26)" in place of "0.05 into the pads".
3. The tongue with all 0.15 of print fat on its bolt side (preload 0.50, strain 0.858 % pushed, over ruling 25's 0.80) is accepted by the lead (brief of follow-up 2, not yet a numbered ruling); HD-L01 shows it as information.
4. `pkg_head.py --only ... --keep`: re-runs only the named parts with the slicer and keeps the other parts' table rows and report lines.
5. Pocket combs (unchanged): 0.288 in plan by supcheck (limit 0.25 there; rule 2.4 asks 0.30): not changed in this job.
