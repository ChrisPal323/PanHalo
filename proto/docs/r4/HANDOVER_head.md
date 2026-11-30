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
