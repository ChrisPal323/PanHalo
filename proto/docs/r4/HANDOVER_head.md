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
| M-G05 spreader plate | strip of dia 73.6 | cut back to x -30.5 for abs(y) < 9.0 | 3.2 / 3.1 |
| BP-56 | aerogel disc | silicone sponge disc dia 53 x 0.8 (number kept: same job) | |
| BP-16 collar screws | ISO 4762 M3 x 8 into nuts | 4 x 91292A112 + 4 x 93475A210 from `bought/fasteners.py`, into the collar's BP-70 inserts (puck_top) | 4.29 (set) |
| BP-71 post inserts (new) | M2 nuts BP-59 | 4 x 94459A120, flush with the post tops | 1.11 (set) |
| BP-59 tray screws | 4 x M2 x 8 black countersunk through the cap | 4 x 92125A052 through the tray lugs and the board, heads 0.05 under the lug top (hidden) | 0.75 (set) |
| Deleted | M-G06 light arcs, BP-59 cap-screws and post-nuts, BP-56 aerogel, the r3 cover's toggle bar, the cap's bosses and slits | | |

Every made part is one valid solid (window segments: three identical loose pieces; sponge and silicone ring: cut
sheets in two pieces, as r3). STEP round trip `python3 review/r4_tools.py roundtrip puck_head`: **16 parts, 0 FAILED**
(after the last change).

## 3. Check rows (`r4_checks_head.py`; results in `out/r4_checks_head.txt`)

RESULTS_BLOCK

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
7. The three snap lips under the plate (r 11.6-12.1) lie outside the button's cone seat; modelled as defined.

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
