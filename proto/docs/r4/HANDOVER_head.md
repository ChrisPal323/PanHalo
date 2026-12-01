# Round r4, package "head": hand-over of the model (M-head model, 30 November 2026)

Definitions modelled: `R4_head.md` and `R4_head_light_port.md` (revision B, closed), brief 10.31 and **10.35** (10.35 wins).
Model: `proto/cad/p1/puck_head.py` (rewritten), `params_r4_head.py` (P["r4_head"]), checks `r4_checks_head.py`
(`out/r4_checks_head.txt`), pictures `proto/cad/p1/review/r4_png/head_*.png`, light script
`proto/docs/r4/head/light_mc_six_white.py` (new; the originals are unchanged). `harness.py` and `boards.py` were not
changed. **The package is not finished: see section 7.**

## 1. Brief 10.35: the light with eighteen white LEDs (what I chose, and why)

`light_mc_six_white.py` runs the physics review's model through `light_mc_closing.py` unchanged (read from its file),
with six white LEDs per group at the board's places, a baffle before every LED, white mask, walls and baffles to z 53.4,
no dips. 100 000 rays per LED; two seeds of the same case differ by up to about 0.4 in the ratio. All values (est.):

| Case | Brightest : darkest along a segment |
|---|---|
| W0 baffles 6.0 long (rev B length), even window | 2.26 |
| **W1 baffles 5.0 long, even window (chosen)** | **1.88** |
| W2 baffles 4.0 long, even window | 1.89 |
| W3 baffles 5.0 long with foil on their window side | 4.64 |
| W4 / W5 baffles 5.0, window graded with the 12 deg period, 1.2 / 0.8 and 1.0 / 0.6 | 1.59 / 1.41 |
| W6 = W1 for the **front group** (the board puts D14 at 249 deg, i.e. -21 from 270, not -18) | **2.86** |
| W7 = W1 with LEDs 1.1 tall / W8 = W1 with duller whites | 1.98 / 2.61 |
| Six LEDs on one port, Vf +-0.05 V (W5): 2.5 mA / 5 mA per LED, median | 1.93 / 1.50 |

**Chosen:** a baffle 5.0 mm long (0.6 thick, r 36.9 to 37.5, to z 53.4) before each of the 18 LEDs; floor strips
1.5 to 2.5 mm each side of each LED (under its baffle); **an even window** (the slot's real thickness, 0.68 to 1.81 mm
square to the chamfer). Reason for "even": the three segments stay identical and symmetric (LP-10, they fit any slot
either way round); a graded window keyed to the LED pitch would differ for the front group. Expected evenness about
**1.9 to 1** on the right and left segments and **about 2.9 to 1 on the front segment** (because of D14's place), est.
The graded window W5 (1.41 to 1) is the first tuning print on the real board. Numbers are in `params_r4_head.py`
`R4["r35"]`. **Lead to rule:** whether the front segment's 2.9 to 1 is accepted, or the front group gets its own
graded segment (one extra home print, the cap unchanged).

## 2. Part by part (r3 to r4)

| Part | r3 | r4 (as modelled) | Mass r3 / r4 (g) |
|---|---|---|---|
| M-G01 head base | floor, lip r 37.1-38.2, posts with M2 nut slots, port cheeks + face plate | foot dia 80 x 2.0 (z 36.5-38.5, R1.0, capillary groove r 38.7-39.6 x 0.5), release hole dia 2.0 at r 37.0 / 180 deg, rim wall 1.0 (z to 44.5, stepped to r 37.4 at the pads, open -33..+33 deg), four keys (54.5, 131, 229, 305.5 deg; to r 38.85; underside a 20 deg cone on a 0.05 mm/deg helix, lofted; step to r 36.0 above z 46.1), bolt guide r 31-37.4 / 168-192 deg with pocket, roof and floor slot, spring tongue 1.2 x 8 x 20, posts dia 8 cut at r 37.4 with M2 insert holes 3.3 x 4.7, closed USB shroud (block from the floor, channel, cheeks, shelf, web, band 0.75, brow z 50.95 with 0.3 lead-in). **Order 2** | 9.2 / 12.3 |
| M-G09 latch bolt (new) | - | 5.0 x 9.5 (z 40.4-49.9), r 33.0 to tip r 39.0 (cylindrical), step 0.4 inside r 36.6, 1.0 chamfer, release tab. Order 2 | - / 0.30 |
| M-G02 head cap | slits, bosses, countersinks, arc pockets | wall from z 39.0 (0.5 shadow line), plate 1.0, cone hole for the button, chamfer 2.2 with three slots +-35 deg, four pads with lofted coned helical pockets (skin 0.8), latch pad with chamfer and slot 5.3, opening 13.2 x 7.3 + strap notch 4.4 x 2.5 + anchor recess 9.0 x 3.4 x 0.5, relief r 38.9 at 94-110 deg, three snap lips, **grip: fine vertical grooves** 0.25 deep x 0.7 wide every 3 deg, z 40.0-51.0, only where the wall is whole (none over a pocket, the bolt slot, the port) | 9.5 / 9.0 |
| M-G03 button | nylon cap dia 47.4 on tabs | TPU insert, revolved section of R4_head 5 (face dia 12 at z 54.1, pad bottom 53.55) | 1.8 / 0.26 |
| M-G06 light tray | three resin arcs | white PETG: hoop, inner walls, end walls, 18 baffles, floor strips, four countersunk lugs with arms to the hoop | - / 0.53 |
| M-G08 window segments (new) | - | three identical white PETG bars, even wall | - / 0.37 (3) |
| M-G07 USB cover | stopper + strap + toggle bar | stopper 0.1 under flush, nail scallop in the top edge, tongue 4.0 x 2.3 in the notch, strap and anchor flange 8.4 x 3.0 x 0.45 | - / 0.15 |
| M-G05 spreader plate | strip of dia 73.6 | cut back to x -30.5 for abs(y) < 9.0; **dia 72.4** (the rim wall steps in to r 36.4 where the pads pass; the r3 plate reached r 36.8): new DXF | 3.2 / 3.0 |
| BP-56 | aerogel disc | silicone sponge disc dia 53 x 0.8 (number kept: same job) | |
| BP-16 collar screws | ISO 4762 M3 x 8 into nuts | 4 x 91292A112 + 4 x 93475A210 from `bought/fasteners.py`, into the collar's BP-70 inserts (puck_top) | 4.29 (set) |
| BP-71 post inserts (new) | M2 nuts BP-59 | 4 x 94459A120, flush with the post tops | 1.11 (set) |
| BP-59 tray screws | 4 x M2 x 8 black countersunk through the cap | 4 x 92125A052 through the tray lugs and the board, heads 0.05 under the lug top (hidden) | 0.75 (set) |
| Deleted | M-G06 light arcs, BP-59 cap-screws and post-nuts, BP-56 aerogel, the r3 cover's toggle bar, the cap's bosses and slits | | |

Every made part is one valid solid (window segments: three identical loose pieces; sponge and silicone ring: cut
sheets in two pieces, as r3). STEP round trip `python3 review/r4_tools.py roundtrip puck_head`: **16 parts, 0 FAILED**
(after the last change).

## 3. Check rows (`r4_checks_head.py`; results in `out/r4_checks_head.txt`)

Full run `python3 r4_checks_head.py` (all modules built, sweep included): **50 rows, 6 FAILED** (copy of that run:
`out/r4_checks_head.txt`). After it, two small changes were made (spreader plate and silicone ring dia 73.6 -> 72.4;
a 0.2 mm 45 deg clip on the tray's wall and baffle tops) and the rows they touch were re-measured directly (numbers
marked "after"). Round trip after the changes: 16 parts, 0 FAILED.

| Row | Result | Note |
|---|---|---|
| HEAD-M01 head top | 54.60 (127.60 above the seat plane) | ok; `python3 params.py` nominal 127.60, worst 133.226 as before (r3 P-14, ruled 10.15; the head's own worst case of R4_head 2 is 132.80 with the design glass) |
| HEAD-M02 cap inside r 37.70 below z 51.9 | 0 mm3 | ok |
| HEAD-M03a posts outside r 37.40 | FAILED 210 mm3 | **the row is wrong, not the model**: its +-8 deg window round each post also takes in the keys (to r 38.85 by design). The posts are cut by a cylinder r 37.40 in the code. Row to be narrowed |
| HEAD-M03b tray outside r 38.20 | 0 | ok |
| HEAD-OV1 overlaps between head parts and with drum top, collar inserts, wires | FAILED in the run; **after: base / plate 0, base / silicone 0**; left: cap / cover 0.038 mm3 (contact at the anchor recess, est.); base / supply wire "+" 0.289 mm3 | wire: harness at integration (section 5) |
| HEAD-OV2, OV3 head parts to every board component / bare board | 0 / 0 mm3 | ok |
| HEAD-M33 cone of the four keys | 0.393 mm drop over 1.08 mm = 20.0 deg, each key | ok |
| HEAD-M07 locked lip top to key underside | 0.012 mm at each key (full face) | ok |
| HEAD-M09k locked cap to base round each key | 0.020 mm | ok (the lip rests on the key) |
| HEAD-M08 skin outside each pocket | 1.000 (whole 0.80 skin, no groove over a pocket) | ok |
| HEAD-M06 hooked overlap | 1.15 | ok (radii of the built solids) |
| HEAD-M10 cap 180 deg wrong | 53 mm3 overlap with a key: it does not go down | ok |
| HEAD-M11 bolt in its slot / guide | 0.150 to the slot; 0.05 in the run is the outward stop (step on the roof, contact by design) measured with the bolt moved 0.05 in; flanks 0.15, underside to the pocket floor 0.10 (as defined) | FAILED by the row's method; geometry as defined |
| HEAD-M12a/b bolt pushed in 1.6: to the cap / pack and parts | 0.324 / 10.9 | ok |
| **HEAD-M12c release by a 1.3 mm rod** | **0.0 mm** | **FAILED: definition defect, section 4 item 3** |
| HEAD-M34 bolt meets before the keys | at +0.30 deg past home: bolt 0.60 mm3, keys 0 | ok |
| HEAD-M27 shadow line | 0.50 | ok |
| HEAD-M28 foot | 1.61 at r 39.8 (the R1.0 lower edge round starts there) / 1.50 under the groove | 2.0 inside r 39.0 by construction |
| HEAD-M24 finger room | 9.70 mm | ok (9.5) |
| HEAD-M13 cap to top-face parts | 0.50 | ok |
| HEAD-M16 / M17 / M18 button | 0.150 to SW1 / 0.70 to the rest / face 0.50 under the top | ok |
| HEAD-M19 M2 screw | 3.75 thread in the insert, head 0.05 under the lug top | ok |
| HEAD-M20 nylon at the post's flat | 0.819 | ok |
| HEAD-M22 M3 screw | 3.64 in the insert, tip 1.36 over the hole bottom | ok |
| LP-01 / LP-02a / LP-02b tray, segments | 0.390 / 1.29 / 0.300 | ok |
| LP-03 tray one solid | yes | plate pads not drawn |
| LP-07 black chamfer below the band | run: 0.0 (row read the 0.2 edge round as the slot); **after (row corrected): 0.58** | ok after |
| LP-11 / LP-12 / LP-13 port | plug body 0.40 / cover inside r 38.5: 0 / shell 0.05 (above) | ok |
| **HEAD-M04 sweep** (turning parts: cap, button, segments, cover; 17 mm down at 12 deg before home in 9 steps, then turned home in 2 deg steps) | **0.000 mm3 at every step** against base with the bolt pushed in, the bare board, every board part near the path, the pack, the tray | ok |
| HEAD-M05 sweep distances (last 2 mm and the turn) | board 0.400; parts 0.150 (= the button's pad over SW1, by design); tray 0.064 in the run, **after: 0.200** (the cap's corner fillet passed 0.064 over the walls' outer top corners; tops clipped 0.2 at 45 deg) | ok after |

Not measured (rows not written): HEAD-M09 (wall to rim wall all round), M14 and M15 (plate pads, not drawn), M21,
M23 and LP-16 (ray tests), M25 (radii, not drawn), M29 and M30 as separate rows (the sweep above includes segments,
cover and the port), M31, M32, M35, LP-04 (equal to M19), LP-05, LP-06, LP-08 to LP-10, LP-14, LP-15, LP-17 to LP-20.

## 4. Where the model differs from the definitions, and why

1. **Shroud band top** follows the cap's 45 deg inside-corner fillet 0.3 off (band top z 53.12 at r 37.45 instead of a
   square top at 53.3): the band as defined (r 37.45-38.2 to z 53.3) overlapped the cap's corner fillet (light-port
   A2.3, "1.0 mm of nylon under the chamfer at the back") by 2.3 mm3. The band still hides the board's edge.
2. **Spring tongue root:** the tongue (1.2 x 8 x 20, free end on the bolt's inner end) cannot be rooted on the floor:
   20 mm clockwise of the bolt is outside the spreader plate's notch and a post there hit the plate and the silicone.
   It is rooted by an arm (z 41.5-49.5) into the rim wall at about 208 deg, above the plate. The guide body is cut
   back to x -30.5 below z 39.6 (it also touched the plate at its corners).
3. **Release of the bolt does not work as defined (HEAD-M12c, lead to rule).** A 1.3 mm rod at r 37.0 (r 36.35 to
   37.65) pushed up meets the tab's flat underside (r 36.0-37.0) and lifts the bolt; it never drives it inward. For a
   45 deg ramp to move the bolt 1.6 mm the ramp would have to reach r 39.25 in the bolt's frame, but nothing of the bolt
   may pass r 37.7 below the slot (the cap's latch pad). The tab's outer end is cut back to r 37.45 (it was 0.15 from
   the latch pad's chamfer). Proposal: open the latch slot down to the cap's bottom edge (the slot then runs z 39.0 to
   50.1) and put the ramp on the bolt's tip under the slot (r 37.4 to 39.0), with the release hole at r 38.2; or a
   sideways push through a hole in the foot's rim. Not modelled.
4. **Window slot ends** are radial (+-35 deg), not cut at 45 deg; crush ribs on the segments are not drawn.
5. **Not drawn:** the tray's 20 + 12 plate pads and their spokes (spokes must be routed between the board's parts; not
   done), so the cap's plate rests on nothing in the model (HEAD-M14 not measured); the aluminium foil strips; the
   port opening's R0.5 outer round; R0.5 root radii on keys, lips, bolt flanks (HEAD-M25 not measured); the moulded
   arrow "SLIDE"; the 0.2 edge breaks on the black lines.
6. **Floor screw heads:** a dia 8.0 clearance is cut round each M3 screw above the floor boss (z 40.0 up): the washer
   (dia 7.0) of the screw at 58.9 deg reached 0.46 mm into the key at 54.5 deg (key root r 34.0).
7. **Tray tops:** the outer top corners of the tray's walls and baffles are clipped 0.2 mm at 45 deg (the cap's inside-corner fillet passed 0.064 mm over them while turning).
8. **Spreader plate and silicone ring dia 72.4** instead of 73.6 (section 2).
9. The three snap lips under the plate (r 11.6-12.1) lie outside the button's cone seat; modelled as defined.

## 5. Changes needed in shared files (for the integration engineer)

- `part_style.py`: new names and colours: `M-G09:latch-bolt` black PA12; `M-G03:button` black TPU; `M-G06:light-tray`
  white PETG (0.93, 0.93, 0.90); `M-G08:window-segments` white PETG; `BP-71:post-inserts` brass; `BP-59:tray-screws`
  stainless; `BP-56:sponge-disc` grey silicone. Delete `M-G06:light-arcs`, `BP-59:cap-screws`, `M-G03:button-cap`.
- `puck_checks.py`: rows that read `BP-59:cap-screws` and `BP-59:post-nuts` (line 138 ff.) must read
  `BP-59:tray-screws` and `BP-71:post-inserts` (screw tip in the insert, 3.75 mm of thread); the USB rows (line 342 ff.)
  still call `puck_head.usb_plug_envelope()` and `cover_parts("open")`, both kept (r4 shapes).
- `revision.py`: r4 entries: M-G01 (foot, keys, guide, shroud; order 2), M-G09 new, M-G02 (closure, slots, grip),
  M-G03 (TPU insert), M-G06 (tray, replaces the arcs), M-G08 new, M-G07 (tongue, anchor), M-G05 (notch), BP-71 new,
  BP-59 tray-screws replace cap-screws and post-nuts, BP-56 sponge replaces aerogel.
- `order.py` / `puck_drawings.py`: not edited (the model is not finished).
- `harness.py`: the supply wire "+" touches the shroud's cheek corner by 0.29 mm3 at its J3 end (HEAD-OV1); left for
  the wiring fix at integration (brief 10.26 item 5).

## 6. Pictures (`proto/cad/p1/review/r4_png/`)

All looked at. Made with `renders_simple` (no OpenGL), black parts drawn a little lighter so that their edges show.

| Picture | What it shows / what I saw |
|---|---|
| `head_before_top/side/below/usb/section.png` | r3 head before the change (slits, four cap screws, square-cornered port) |
| `head_after_top.png` | cook's side from above: one black unit, the recessed button in its dish (face dia 12 inside the dia 24.8 disc), the three white window segments on the chamfer (right, left, front), the black back; grip grooves in patches between the pockets. No screw, no slit on the top |
| `head_after_top_lit.png` | the same with the segments in a warm light colour (the lit state) |
| `head_after_side.png`, `head_after_grip.png` | the side: 0.5 shadow line over the foot, fine vertical grooves (brief 10.35 item 8). Where the view looks straight at the wall the grooves read faintly (their floors face the viewer like the wall): a renderer effect |
| `head_after_below.png` | from below: the foot and the drum top's collar; no fastener seen. The release hole at the cook's left is hidden behind the neck in this view |
| `head_after_usb_open_straight / 30left / 30right / 30above / 30below.png` | cover out, high resolution: only black nylon (cap, shroud band and brow, block) and the socket's mouth; no board, part or pack seen. Not a ray test (LP-16 not run) |
| `head_after_usb_closed.png` | cover in, flush, tongue in the notch |
| `head_after_section_button.png`, `..._button_close.png` | section y = 0: button over SW1, pack, bolt at the left |
| `head_after_section_bolt.png` | the bolt in the cap's slot, guide, release hole in the foot |
| `head_after_section_led.png`, `..._between.png` | through an LED (6 deg) and between two LEDs (12 deg): tray wall, baffle, window segment, the slot's lips, plate |
| `head_after_section_key.png` | through the key at 54.5 deg: coned lip under the key, skin 0.8, foot, rim wall |
| `head_after_section_port.png` | x = 0 through the port: shroud block, brow over the shell, cover |


## 7. Not done (where I stopped)

- Tray plate pads and spokes; foil strips; radii (section 4 items 4, 5).
- LP-16 ray-cast of the open port on the exported solids (only pictures at high resolution, section 6).
- The bolt release (section 4 item 3) needs a ruling and a redesign of the tab and slot.
- `order.py`, `puck_drawings.py`, PARTS / INTERFACES documents.

## 8. The lead's rulings on this note (30 November, 22:23 UTC)

The corrections engineer follows `proto/PROTO_BRIEF.md` section **10.38**: (1) the bolt is released through one dia 2.0 hole in the cap's side wall at the bolt's slot (straight push with the 1.3 mm key while the cap is turned clockwise); the foot hole, the tab and the ramp go; (2) the plate rests on pads standing on a perforated 0.4 mm floor sheet of the tray, made from the board model's part list (no spokes); (3) the front segment's 2.9 to 1 is accepted for the first build; (4) root radii and the segments' retention are drawn; (5) the ray test of the open port and the missing rows are written.

Added 22:40 UTC: `proto/PROTO_BRIEF.md` section **10.40** rules on the geometry audit (HG-1 to HG-15) and gives the order of work: bolt and release; open USB port (no line of sight to the board); plate support; button (own retaining bead, cap lips deleted, flexing ring 0.45); thin places, the sealed hollow, the fin; radii and the segments' hold; rows; documents. Commit after each.

Added 22:55 UTC: brief 10.40 items 7 to 11 rule on the independent check's F2 (guide cut back for the rod, tongue preload), F3 (shroud up to z 50.80, back fins, marker strip 10 mm), F9 (crush ribs centre the cap), F12 (one even ring of raised ribs) and F13 (black skirt at the pack end).

## 9. Corrections after the independent check and the geometry audit (F-head, 30 November, 22:45 to 00:30 UTC)

Sources: `head_check.md` (F1-F15), `head_geometry_audit.md` (HG-1 to HG-15), brief 10.38 and 10.40 (order of work followed: bolt,
port, plate support, button, thin places, radii, rows, documents). All corrected values are `R4["fix"]` in `params_r4_head.py` (the
definitions' copies above it are left as they were). Every made part is one valid solid (segments: three identical pieces). Check
rows: `python3 r4_checks_head.py` (full run with the sweep and the 0.2 mm ray grid; results `out/r4_checks_head.txt`); one row for
every finding, with its id in the row name, so that it cannot come back. Pictures: `proto/cad/p1/review/r4_png/head_fix_*.png`,
all opened and looked at. Measuring scripts of this job were throw-away (scratch); the rows hold the measurements.

### 9.1 Finding -> what was done -> evidence (row, measured value)

| Finding | What was done | Evidence |
|---|---|---|
| F1 BLOCKER (10.38 item 1): the cap could not be opened | Dia 2.0 pinhole through the cap's skin at the bolt slot's centre (180 deg, z 45.15); the foot hole, the bolt's tab and ramp deleted; the bolt is a plain block with its chamfered tip | HEAD-M12c: rod dia 1.5 through the hole, tip r 37.40: 0 overlap with the cap, touches the pushed bolt (tip 0.30 inside the pad: M12a 0.324); HEAD-HG12: foot hole gone; `head_fix_release_section.png`, `head_fix_pinhole_side.png` |
| F2 MAJOR: rod rubs the guide while turning; tongue had no preload | Guide's outer face cut back to r 36.9 over 165-181 deg, z 43.0-46.5; the stepped rim wall notched to r 36.3 over 163-168 deg (it would have been 0.5 thin); tongue drawn as printed 0.4 into the bolt's place | HEAD-M12d: cap turned open 12 deg in 0.5 deg steps with the rod in: 0 overlap, rod 0.500 from the base; HEAD-M12h: preload 0.40; HEAD-M12g: push 0.17 N hot (est.) against 0.001 N friction; `head_fix_release_turn_top.png` |
| (found here, in neither report) the tongue was fused to the guide's r3 root block 7.7 mm from its tip: at the 2.0 mm deflection of a release it would have seen about 100 MPa (calc) | Root block deleted; the tongue is free over its 20 mm and rooted by its arm in the rim wall (as the definition's 0.3 / 1.5 N need) | HEAD-HG6 slit 0.60 all along; 1.7 N and 15 MPa at 2.0 mm, 23 C (est.) |
| HG-1 BLOCKER: 0.40 roof ledge as the bolt's stop | Roof deleted; a lug under the bolt's inner end (r 33.0-34.0, to z 38.6) stops on the guide's back face r 34.0 | HEAD-HG1: stop wall 3.4; HEAD-M12f: bolt moved 0.05 out overlaps the guide (the stop works); HEAD-M11 flanks 0.150 / 0.136 |
| F3 MAJOR / 10.40 item 6: lines through the open port reached U1 and the board | Window round the socket follows its stadium shell 0.15 off (was a rectangle with open corners); cheeks, web and two back fins up to z 50.85; marker strip 10 mm | HEAD-F3: 0 lines to U1 (was 4); LP-16: 0 lines to any part; lines to the bare board: see 9.2 (the sliding gaps); LP-13 0.050 / 0.150 / 0.150; slide of the board: 0 overlap; `head_fix_usb_open_*.png` (black nylon and the socket's mouth only), `head_fix_sec_port*.png` |
| F4 / HG-3 MAJOR: 0.02-0.05 fin on the brow | Lead-in is a revolved cut (back face r 37.44) | HEAD-HG3: 0 mm3 in front of r 37.45 |
| HG-2 MAJOR: sealed hollow 403 mm3 | Block solid back to the web | HEAD-HG2: 1 solid, 1 shell |
| F5 / HG-7 MAJOR: 0.30 hinge band | Ring 0.45 from r 4.5 to 11.0 (underside 53.65 under the face, 53.80 beyond r 6.0) | HEAD-HG7: 0.450 / 0.450 |
| F6 / HG-4 MAJOR: nothing holds the button; 0.5 lips touching nothing | Lips deleted; skirt r 11.0-11.6 with a bead 0.4 proud, 45 deg upper flank under the hole's lower edge (0.3 proud over Q4, Q5, Q7, where the skirt stops at z 53.3) | HEAD-HG4: 0 mm3; HEAD-F6: pulled 0.3 / pushed 0.1 both overlap the cap, bead 0.40 / 0.30; HEAD-M17: 0.30 to Q4/Q5/Q7 at 1.1; `head_fix_sec_button.png` |
| F7 / HG-5 MAJOR: foot lip 0.40 | Groove r 38.5-39.0 x 0.5 (10.40 item 3) | HEAD-HG5: lip 1.0; HEAD-M28: 2.00 / 1.50; `head_fix_sec_foot.png` |
| HG-6 MAJOR: tongue slit 0.40 | Guide's back face at r 34.0 | HEAD-HG6: 0.60 |
| HG-8 / F8: strap 0.34, flange 0.23 | Strap 0.6 and flange 0.45 as arcs bent to the cap's radius; flange top overlaps the stopper's round (no hairline) | HEAD-HG8: 0.46 / 0.46 / 0.61 |
| HG-11 MAJOR: open cover two bodies | Strap runs out through the notch, stopper hangs upside down below the port | HEAD-HG11: 1 / 1; round trip of the open variant 0 FAILED; `head_fix_cover_open.png` |
| F10 MAJOR (10.38 item 2): plate on nothing | Tray floor: perforated sheet 0.4 (r 13.0-34.6), 85 part windows 0.4 clear read from the board model, 112 pads dia 2.0 (rings r 14-33 4 mm apart, plus one on each side of every part 0.9 tall or more), tops 0.2 under the plate | HEAD-M15 0.20; LP-01 0.39; LP-21 85 = 85; LP-22 112 pads, largest gap 5.2; HEAD-M14 +0.03 (9.2); `head_fix_tray_pads.png` |
| 10.38 item 4: radii, segments' hold | Key root R0.5 (70 deg corner: lip top relieved from r 37.55 to 38.10); pocket corner R0.2; guide pocket R0.5 with 0.3 chamfers on the bolt; two crush ribs 0.1 on each end of each segment | HEAD-M25k 0.33 (R0.5 drawn); HEAD-M06 overlap 1.150, bearing 0.91 measured; HEAD-M07 0.012; LP-10 0.19 mm3 press; `head_fix_sec_key.png` |
| F11b (10.38 item 6): supply wire in the cheek | The +x cheek starts at y 29.1: the wire's entry into J3 at (6.1, 28.15, 48.65) is fixed by J3, a wire of dia 1.7 cannot reach it past a cheek from y 28.0; `harness.py` unchanged | HEAD-F11b: 0 mm3, 0.104 |
| F11c: cover touches the cap | Strap only inside the notch | HEAD-F11c: 0 / 0.020 |
| F13 MINOR: silicone seen in the shadow line at 0 deg | Black skirt r 37.2-38.2 from -33 to +33 deg, to z 39.3 (z 38.98 over 28.5-33 deg, where a pad passes at the entry angle) | HEAD-F13: skirt 0.26 under the pack; `head_fix_shadow_0deg.png` |
| HG-9 MINOR: 0.15 slits | Key root at r 33.5 | HEAD-HG9: nylon 1.00 |
| F14 MINOR: rows measured the wrong thing | M03a, M06, M10 (descent from 5 mm, 12 placements), M11, M22 (hole floor read), M28, LP-13 (three gaps), M05 (SW1 apart) corrected; rows added for every finding | `out/r4_checks_head.txt` |
| HEAD-M10 (new evidence) | At the seat alone a key can sit in a wrong pocket (cap turned 173.5 deg: only the skirt touched, 0.086 mm3); the lip passing the key on the way down is what stops it | HEAD-M10: smallest of the largest overlaps over the descent > 1 mm3 for all 12 wrong placements, 0 for the right one |
| HG-14 MINOR: silicone ring missing from the part table | Row added below (9.3) | - |
| F9 MAJOR (lead): cap's sideways play | **Not changed.** The check's ribs at 45/135/225/315 deg would stand where the pads pass (the rim wall is stepped in to r 37.4 there and the pads sweep over it for the whole 12 deg turn): they would rub the pads through the turn. Ribs could only stand where the cap's plain bore passes (about 251-280, 153-158, 199-203 deg), and would add a rubbing torque over the whole turn | HEAD-M09: free play 0.30 all round. **Lead to rule** (accept the 0.3 inside 10.33, or ribs at the plain-bore arcs with a torque estimate) |
| F12 MINOR: grip in patches | **Not changed** (the choice is the lead's or the founder's, 10.35 item 8); an even band above the pockets (z 50.0-52.0) is possible: the wall is whole there | `head_fix_top.png`, `head_fix_pinhole_side.png` |
| F15, F11a, HG-13, HG-15 | Shared files: integration (see 9.4) | - |
| HG-10 MINOR: slivers under 0.05 | Not done (no time); they print as nothing | - |

### 9.2 Open points for the lead (with numbers)

1. **Lines to the board through the open port (10.40 item 6).** No line reaches U1 or any part. A few lines still reach the bare
   board: level lines in the 0.05 mm gap between the shell's top and the brow meet the board's edge, and lines at 30 deg through the
   0.15 mm ring at the shell's rounded corners meet its underside beside the shell; all at abs(x) 3.6 or less (inside the 10 mm
   marker strip). Count: LP-16 (0.2 grid, full run). They pass the clearances the socket needs to slide into the window; closing
   them by shape means the shroud touching the shell. Lead: accept as hairlines under the marker, or rule a different slide.
2. **HEAD-M14, the plate between pads under 30 N** (est., point load, E 1100 MPa at 60 C): the worst place is over Q10 in the crowded
   strip y 20-30, where no pad can stand within 7.0 mm (third pad): sag 0.27 as a clamped bay of the continuous plate (0.65 if it
   were simply supported) against 0.40 of clearance after the pads' 0.2: 0.03 to spare over the 0.1 of 10.31 item 5. A finger
   spreads the load, so the point load is the worst case. If the bench shows contact, the remedy is the reserve aluminium disc
   (10.31 item 5) or a 1.2 plate.
3. **Pocket corner R0.2, not R0.5.** The key tip leaves 0.35 to the pocket's back wall; R0.5 in that 70 deg corner runs 0.71 along
   the lip: the key's tip would have to end at r 38.4 (overlap 0.70, under the 0.8 of 10.31 item 1).
4. **Bearing width of the keys:** 0.75 mm x 8 = 6.0 mm2 a key with the R0.5 root (lift 1.2 MPa -> 1.8 MPa, four keys, est.); the
   hooked overlap stays 1.15.
5. **F9** (above): accept the 0.3 mm of free play, or ribs at the plain-bore arcs.
6. **Button bead** is 0.3 proud (not 0.4) over Q4, Q5, Q7 (about 70 deg of its 360), and its lower face is flat (the hole's cone
   is the lead-in), because those transistors stand under its rim (10.26 item 3).

### 9.3 Final numbers (measured on the solids)

| Part | Mass (g) | Key sizes and clearances |
|---|---|---|
| M-G01 base (order 2) | 12.76 | foot 2.0 / 1.5 under the groove, lip 1.0; stop wall 3.4; tongue slit 0.6, preload 0.4; to J4's shell 0.05 (brow) / 0.15; to J3 0.30; finger room under the foot 9.15 (the drum top rose: 10.36; limit 8.0 of 10.28 item 5) |
| M-G09 bolt (order 2) | 0.29 | flanks 0.150 to the slot, 0.136 to the guide; pushed in 1.6: 0.324 to the cap |
| M-G02 cap | 8.97 | overlap 1.150, cone 20.0 deg, lip on key 0.012, skin 0.80; shadow line 0.50; 0.50 to the board's parts; pinhole 2.83 from the nearest groove |
| M-G03 button | 0.30 | 0.15 over SW1; 0.30 to Q4/Q5/Q7 at 1.1; face 0.50 under the top |
| M-G06 tray | 2.42 | 0.39 to the board's parts; 112 pads 0.20 under the plate |
| M-G08 segments (3) | 0.37 | 1.29 to parts, 0.30 to the tray; crush press 0.07 an end |
| M-G07 cover | 0.16 | nothing inside r 38.5; plug body 0.40 clear |
| M-G05 plate | 3.03 | dia 72.4, issue C drawing |
| BP-57 head-silicone ring | 0.27 | dia 72.4 (was 73.6) and cut back at the guide like the plate (HG-14) |

Height: cap top z 54.60 = **127.60** above the seat plane (`python3 params.py`: nominal 127.60; its worst case still the r3 stack:
F15). Flow areas: the head has no flow section (the air path does not pass through it). STEP round trip `python3
review/r4_tools.py roundtrip puck_head`: **16 parts, 0 FAILED**; the open cover variant: 1 part, 0 FAILED.

### 9.4 For the integration engineer (shared files)

As section 5, plus: `revision.py` r4 entry for M-G05 = drawing issue C (dia 72.4, cut at the guide), M-G09 and M-G08 new, M-G03
renamed "button", M-G06 renamed "light-tray"; `part_style.py` names and colours of section 5; `fits.PROCESS` FDM_PETG / FDM_TPU
(HG-13); one BP number per bought screw (HG-15: BP-59 and BP-16 also name fan screws); `params.py` the r4 head stack (F15);
`export.py` writes the open cover variant (one body now). `order.py`, `puck_drawings.py` (M-G05 spec), `PARTS_PUCK.md` and
`INTERFACES.md` were edited in this job (head rows only); `python3 order.py` was not run here.

### 9.5 Check runs

- `python3 r4_checks_head.py --quick` (00:48 UTC, final model): **84 rows, 0 FAILED** (ray grid 0.4: 22 750 lines, 0 to a part,
  7 to the bare board = 0.031 %, all at abs(x) 3.6 or less).
- HEAD-M24 now reads 9.15 (9.40 at 23:40): the drum top under the foot rose with the joint package's corrections (10.36); the row's
  limit is 10.28 item 5's 8.0, which replaced the definition's 9.5.
- Full run `python3 r4_checks_head.py` (01:10 UTC, final model): **86 rows, 0 FAILED** (`out/r4_checks_head.txt`). Sweep of the cap,
  button, segments and cover (17 mm down at -12 deg, then home in 1 deg steps, 21 steps): 0.000 mm3 against base with the bolt
  pushed in, bare board, parts, pack and tray; smallest distances 0.40 board / 0.30 parts / 0.20 tray / 0.15 SW1. Open port, 0.2
  grid: 89 700 lines, 0 to U1 or any part, 16 to the bare board (0.018 %), all at abs(x) 3.6 or less.
- STEP round trip `python3 review/r4_tools.py roundtrip puck_head`: 16 parts, 0 FAILED (00:48, 112-pad tray); open cover: 0 FAILED.

## 10. Follow-up: brief 10.44 items 2 to 4 (F-head-2 follow-up, 1 December, 00:55 to 01:35 UTC)

Values: `params_r4_head.py` R4["fix"]["crush_land"] and ["grip_ring"]. Code: `puck_head.crush_lands()`, `puck_head.grip_ribs()`.
Rows: `r4_checks_head.py` HEAD-F9a to F9d, HEAD-F12a to F12c, HEAD-M14 (now with the strip y 24-30). Commits 0360682 (lands), 1c0d276 (ribs, rows).

### 10.1 Crush lands (10.44 item 2, check F9)

Measured on the solids first: the pads' inner face r 37.700 from z 39.44 (bottom chamfer) up; the pads' leading edges (locked)
75.44 / 151.94 / 249.94 / 326.44 deg; the stepped-in rim wall r 37.400, z up to 44.50, running about 0.8 deg past each leading edge.
Nothing stands in the way at any of the four pads, so all four lands are drawn.

- Each land: on the stepped wall behind the pad's end wall, top 1.0 wide at r 37.80 (0.40 proud, 0.10 into the pad's face), z 39.5 to
  44.5 (5.0 high), a 30 deg lead-in on the clockwise side (where the pad comes from) that crosses r 37.70 1.95 deg (1.28 mm) inside the
  pad's leading edge; its top ends 0.17 deg inside the leading edge. Press 0.542 mm3 a land, 2.167 mm3 in all. Base 12.77 g (+0.01).
- HEAD-F9a: cap, button, segments and cover lowered at the entry angle from 17 mm to the seat: 0.0000 mm3 with the lands, 0.0000 with the
  rest of the base and the pushed-in bolt; cap to the nearest land at the seat 0.700 mm.
- HEAD-F9b: turned from -12 deg to home in 0.5 deg steps (25 steps): 0.0000 mm3 with the lands up to -2.0 deg; first contact at -1.5 deg;
  lands' press 0.417 / 1.075 / 1.734 / 2.167 mm3 at -1.5 / -1.0 / -0.5 / 0 deg; 0.0000 with everything else at every step.
- HEAD-F9c: locked and moved 0.05 mm sideways in 8 directions (every 45 deg): the most-pressed land grows by 0.247 mm3 or more in every
  direction; total press 2.14 to 2.23 mm3. The free side play is 0.00 at nominal sizes (HEAD-M09 had 0.30).
- HEAD-F9d: land top r minus pad face r, measured: 0.100 at all four. With MJF +-0.3 on the land's diameter (as JC-F1a): -0.05 to +0.25
  per side; with both printed parts at their worst: -0.20 to +0.40.
- Rows changed so that the lands' designed press is not counted twice: HEAD-OV1 (M-G01/M-G02 2.167 by design), HEAD-M09 (measured away
  from the lands: 0.30), HEAD-M34, HEAD-M12d and the sweep HEAD-M04 (the base without the lands; the lands are row F9b).
- Pictures: `head_fix2_land_top.png` (locked, cap cut at z 43.0: the land under the end wall), `head_fix2_land_top_2deg.png` (2 deg
  before home: no contact yet).

### 10.2 Grip (10.44 item 3, 10.40 item 10, check F12)

The grooves in patches are gone. One even ring of 113 raised ribs on the cap's outer face: 0.25 proud, 0.7 wide, every 3 deg from 0 deg,
z 40.0 to 51.0. The 7 ribs over the USB opening's span (81 to 99 deg) are left out; the ribs stop on a plain disc of dia 4 round the
pinhole (180 deg, z 45.15). Cap 9.32 g (was 8.97); dia 80.5 over the ribs.

- HEAD-F12a: cap 1 valid solid; 113 ribs counted at z 41; pitch 3.00 to 3.00 deg; one gap of 24 deg at the port; proud 0.250; width
  0.700; z 40.00 to 51.00.
- HEAD-F12b: cap material removed by the ring 0.0000 mm3 (no skin thinner); added material outside the band r 40.0-40.25, z 40-51:
  0.0000 mm3 (nothing else moves); added 217.1 mm3.
- HEAD-F12c: ribs to the base's foot 1.05 mm (the shadow line HEAD-M27 stays 0.50); to the USB opening's edge 1.35 mm; to the closed
  cover 1.38 mm. HEAD-M12e: plain nylon round the pinhole 1.00 mm. HEAD-M08: skin over the four pockets whole (1.0). LP-11 0.40.
- Pictures (all opened and looked at): `head_fix2_cook_side.png` (cook's side, level: reads as one even band), `head_fix2_top.png`
  (from above: ribs all round, open at the port), `head_fix2_left_pinhole.png` (the cook's left), `head_fix2_pinhole_close.png` (the
  ribs stop on the disc round the pinhole), `head_fix2_port_side.png` (the ring stops beside the opening).

### 10.3 Plate between pads (10.44 item 4, HEAD-M14)

When this job started, `out/r4_checks_head.txt` held the quick run; the full run (started 00:39) finished during the job with the same
value, 0.0329 (its log only). The row's calculation was run again on the final model (30 N point load, E 1100 MPa at 60 C, est.). Worst place anywhere: over Q10 (y 21.6), sag 0.27 against 0.40 of clearance after the
pads: margin 0.13, 0.03 after the 0.1 of 10.31 item 5. In the crowded strip y 24-30: over U3 (y 26.2), sag 0.13 against 0.40: margin
0.27, 0.17 after the 0.1. The sag is smaller than the clearance everywhere, so nothing was changed (no 1.2 plate, no added pad).

### 10.4 Check runs after these changes

- `python3 r4_checks_head.py --follow-up` (01:24 to 01:29 UTC, final model): **86 rows, 0 FAILED** (`out/r4_checks_head.txt`). It
  re-ran every row except those listed next, including the new F9a-d, F12a-c, M14 and the rows the changes can reach: OV1, M06-M09k,
  M08, M09, M10, M11, M12a-h, M27, M34, F13, M13, M15, LP-10, LP-11, LP-12, F11c, HG2, MASS.
- **Not re-run after the changes:** the sweep HEAD-M04/M05, the ray test LP-16 and HEAD-F3, HEAD-OV2, HEAD-OV3, LP-01, LP-02a. The
  changes only add material: ribs outside r 40.0 and lands at r 37.4-37.8, z 39.5-44.5, on the base. The full run of the model before
  this follow-up (started 00:39, finished during this job) had 86 rows, 0 FAILED: M04 0.000 at every step, M05 0.400 / 0.300 / 0.200 /
  0.150, LP-16 0 lines to a part and 16 of 89 700 (0.018 %) to the bare board inside the marker strip. The sweep's turn against the
  base and bolt is now also covered by HEAD-F9a/F9b in 0.5 deg steps; its turn against the board, parts, pack and tray is not re-run.
- STEP round trip `python3 review/r4_tools.py roundtrip puck_head` (01:30): **16 parts, 0 FAILED** (cap 9229.21 mm3, base 12647.58 mm3).

### 10.5 For the lead

1. **The lands at the worst printing sizes (HEAD-F9d).** Nominal 0.10 as ruled. With MJF +-0.3 on the land's diameter the press is
   -0.05 to +0.25 per side; with both parts at their worst -0.20 to +0.40. At the small end up to 0.05 (0.20 with both parts) of side
   play is left; at the large end the first turn shaves up to 0.25 (0.40) off each land and the last 2 deg need more force (not
   estimated). The joint's JC-F1a asks 0.15 nominal so that the ribs still grip at the small end. Keep 0.10, or 0.15?
2. The head is now dia 80.5 over the grip ribs (z 40-51); dia 80 elsewhere.

### 10.6 For the integration engineer (shared files)

- `checks.py` ALLOWED: the pair M-G01:head-base / M-G02:head-cap now overlaps by design: the four crush lands, 2.167 mm3 (0.542 each).
- The cap changed (ribs, 9.32 g) and the base changed (lands, 12.77 g): export, masses and pictures of the head to be run again.
- `order.py` head rows edited here (M-G01 remark and checks: the four lands; M-G02 description, remark and checks: grip ribs, about 80.5
  across); `python3 order.py` was not run here. PARTS_PUCK.md and INTERFACES.md: one line each.
