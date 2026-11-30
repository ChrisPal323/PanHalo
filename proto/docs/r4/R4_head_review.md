# Round r4: independent first-round review of the head definitions

30 November 2026. Reviewed: `R4_head.md` (mechanics) and `R4_head_light_port.md` (light and USB port), both written from
`R4_head_baseline.md`, with their scripts in `proto/docs/r4/head/`. I did not write them. Rulings checked: brief 10.15 to
10.31 (10.31 is the lead's ruling on these two files; it came after them, so the files do not yet follow it).

Frame as in the definitions: r from the axis, z up, mm; angles counter-clockwise from +x seen from above; 90 degrees is
the back (USB port), 270 the cook, 180 the cook's left. "(est.)" = estimate. "UNCONFIRMED" = nobody has checked it.

## How I checked

| Script (in `proto/docs/r4/review/R4_head/`) | What it does | Output |
|---|---|---|
| `rh_geom.py` (run from `proto/cad/p1`) | Builds the r3 head, drum top, harness and the coloured board model; puts the two definitions' shapes together (cap pads of R4_head 3.2 with the port shroud of the light-port B2); lists every board part under the button insert; measures the drum top under the head; looks for anything in the latch bar's path | `rh_geom.txt` |
| `rh_calc.py` | My own numbers: height chain, hooked overlap with MJF tolerances, the latch as a curved spring bar (compliance by numerical integration, friction and rake), stop stresses, the TPU button as a stepped round plate (finite differences, checked against the closed formula: 0.400 = 0.400 N/mm), the foot under a lift, four LEDs sharing one current-sink port, brightness, the M2 screw in PETG, the plate edge in the lit arcs | `rh_calc.txt` |
| `rh_spokes.py` | Can all 100 plate pads be joined to the tray's hoop by spokes lying on the board between the parts? Raster search on the board's top face | `rh_spokes.txt` |

The definitions' own scripts were read, not re-used. Every input above is typed from the definitions' text.

## Findings

### 1. BLOCKER: the latch is pulled out of its slot by the twist it must hold

**What the definition says (R4_head 3.5, 3.7).** A curved spring bar on the base, 1.6 thick, r 35.7 to 37.3, rooted at
218.4 degrees, runs clockwise to a tooth at 180 degrees. "A twist that tries to open the cap pulls the tooth deeper into
the slot. The bar is then in tension, not in bending." The tooth's flank leans back 5 degrees.

**What I found (`rh_calc.py` block C).** The cap pushes the tooth along +y at r 38.45. The bar's root sits at
(x -28.6, y -22.7), so the push passes **9.8 mm outboard of the root**. The bar is not in tension: it bends, and its
free end swings inward, out of the slot. To carry the tooth along with the slot, the slot's flank must push it outward
with 0.38 of the twist force. A flank leaning back by alpha with friction angle phi gives that only if
**alpha + phi is 20.8 degrees or more**. The drawn 5 degrees holds only with dry friction of 0.3 or more:

| Friction (nylon on nylon) | Result | Twist at which the tooth leaves the slot |
|---|---|---|
| 0.30 (dry, clean) | holds | - |
| 0.20 | slips | - |
| 0.10 (greasy kitchen hands, or a smear of oil) | slips | **0.29 N m hot (E 1000), 0.50 N m cold (E 1700)** |

The hand that locks the drum (clockwise, up to 1.0 N m, 1.3 N m hot: brief 10.28 item 1) turns the cap in its opening
direction. So a greasy cap opens when the drum is locked. Brief 10.19 item 1 asks for 5 N m in both directions. Had the
tooth held, the bar's root would see 130.5 N x 9.8 mm = **about 300 MPa in bending** (not 8.2 MPa in tension).

**Fix (numbers).** Do not let the bar carry the twist. **Run the tooth in a radial guide that is part of the base:** a
solid block at 180 degrees (r 33.0 to 37.3, z as the bar) with a pocket 4.4 wide in which the tooth (4.0 wide, 9 tall)
slides in and out; the flank against the cap's slot is square (no rake). The twist then goes tooth, guide wall, base:
bearing 3.3 x 9 = 30 mm2, **4.4 MPa at 5 N m**. The 1.6 mm bar only springs the tooth outward (0.5 N preload, 2.5 N at
release, as now). A plain rake of 25 degrees or more would also hold, but the tooth could then only be released if the
slot gave it 0.7 mm of play along the circle (1.5 x tan 25), which is 1.1 degrees of free turn on the cap. Not
recommended.

### 2. BLOCKER: ruling 10.31 item 1 (the base's foot) undoes the closure's lowest 2 mm, its release and its pinch backing

10.31 item 1: the base keeps a foot of the head's full diameter, z 37.0 to 38.5; the cap's wall ends on it with an even
0.5 mm shadow line. So the cap's lowest edge is at z 39.0. The definition (written before the ruling) puts there:

- **the four lips** (z 37.0 to 39.3 / 39.9): they would sit inside the foot;
- **the latch's release path**: the nail groove (up to z 38.5) and the tab (down to z 37.2) are now closed from below
  by the foot. Nothing is left to put a fingernail into, except the 0.5 mm shadow line, 2.3 mm deep, which no nail can
  use to push a tab 2.1 mm inward;
- **the pinch backing** (3.8): "the base's rim sits 0.3 inside the wall". The rim is now the foot, under the cap, not
  inside it. Nothing backs the wall's lower edge.

Checks HEAD-M06 to M09, M11, M12 and M24 are written for the old geometry.

**What I checked so that the fix is known to fit.** Raise the whole closure by 2.0: lips z 39.0 to 41.3 at the entry
and 41.9 at the stop; keys z 41.9 to 46.9; pocket roof 47.6; pad top 49.1 with its 45 degree lead-out above. It stays
clear of the board (the pads are outside r 37.7; the board ends at r 37.3 and at z 50.9), of the pack (every point of a key at r 34.0 or
more lies at |y| 25.5 or more, or at x below -20.5; the pack is x -20.5 to 33.5, |y| 17.25: `rh_geom.txt` block 5), and of
the socket (the pads never come inside |x| 9.2). The latch pad's slot then starts at z 40.0 or higher (1.0 of nylon
under it).

**Fix (numbers).** (a) Closure raised 2.0 as above. (b) **Backing ring on the base:** an upstand r 38.2 (r 37.4 where
a pad passes or sits), z 38.5 to 41.0, 0.3 inside the cap's wall and pads: the pinch argument of 3.8 then holds again.
(c) **Release:** either a nail slot 8 x 1.6 through the foot's underside at 180 degrees, r 37.8 to 39.4, under a 45
degree face on the tab (a nail pushed up moves the tab inward; the slot is seen only from below), or the lead allows a
small flat screwdriver in the shadow line (it is on the founder's tool list; a nail is not enough). The lead must rule.

### 3. MAJOR: the foot is a 1.5 mm nylon cantilever that carries the lift

Under 10.31 item 1 the fingers lift on the foot. The foot is the base's floor, 1.5 thick, standing 4.8 mm out past the
collar's edge (r 35.2 to 40.0). Brief 10.15: no nylon cantilever under 2.0 mm that carries a service load; 12 MPa in a
shock. `rh_calc.py` block F, 45 N (1.4 kg with shock factor 3), two hands, load at r 38.5:

| Finger contact per side | 1.5 thick (as ruled) | 2.0 thick |
|---|---|---|
| 15 mm | **13.2 MPa** (over 12) | 7.4 MPa |
| 25 mm | 7.9 MPa | 4.4 MPa (est.) |

**Fix.** Foot 2.0 thick: lower its underside to z 36.5 outside r 35.6 (a 0.4 ring clear of the collar's edge, which
also centres the base on the collar). The head's height does not change. Finger room under the grip sides stays 9.7 mm
high from r 35.2 out (drum top measured at z 26.8 there, `rh_geom.txt` block 3).

### 4. MAJOR: a cap pad comes within 0.19 mm of the port's shroud (the two definitions were never swept together)

The mechanics sweep used the r3 base without the new shroud; the light-port sweep used a cap without the pads. Put
together (`rh_geom.txt` block 1): with the cap locked, the pad of the key at 54.5 degrees ends at 75.89 degrees; its
inner corner (r 37.7) is at x 9.19, **0.19 mm from the shroud block's side face (x 9.0)**, level with it (pad z 37.0
to 47.1, block z 38.5 to 50.9). R4_head 10.7 item 4 claims 0.4. The rule is 0.3 or more (0.6 per R1 for moving parts).

**Fix.** Shorten the pad's end wall beyond the entry from 2.0 to 1.7 mm: the corner moves to 75.44 degrees, x 9.48,
**0.48 mm** clear. (Or narrow the shroud block to |x| 8.7: it only needs to cover the socket's cheeks to x 5.62.) Add
one check row: **one combined sweep** of the cap (pads, latch pad, window segments, cover and strap) and the base
(keys, guide block, shroud, posts), the tray and the board with every part, lowering and turning, smallest distance.

### 5. MAJOR: the button insert is about ten times softer than calculated; force and travel change

R4_head 5 computes 4.2 N/mm for "a ring r 6.0 to 11.5, 0.6 thick, with a rigid centre". The section it then draws has
no rigid centre: r 2 to 6 is **0.45 thick, thinner than the 0.6 ring** (r 0 to 2: 0.55). `rh_calc.py` block E (stepped
plate, clamped at r 11.5, finger load over r 5):

| Ring / E | Membrane | Force at the click, 1.6 N switch | 2.5 N switch |
|---|---|---|---|
| 0.5 / 26 MPa | 0.14 N/mm | **1.65 N** | 2.55 N |
| 0.6 / 45 MPa | 0.43 N/mm | **1.77 N** | 2.67 N (est.) |
| 0.7 / 70 MPa | 1.09 N/mm | 2.04 N | 2.94 N |

With the 1.6 N switch the button is **under the 2 N floor** of brief 10.19 item 2, and the click is almost the bare
switch's. Good news: a soft membrane can never hold the switch down (at the worst stack, 0.15 mm into the switch:
0.06 N). The other end changes instead: at the stack's +0.4 to +0.6 the travel to the click is 0.8 to 1.0 mm, and six
parts sit under the button's face (`rh_geom.txt` block 2): **Q2 (nearest r 5.21) and Q6 (r 5.92), 1.0 tall (1.1 at
most)**, C16, R27, R28, R46. The face's underside (z 53.65) reaches Q2 and Q6 after 0.65 to 0.75 mm. So at the upper
scatter the TPU lands on two transistors before or as the switch clicks.

**Fix.** (a) Put the **2.5 N grade** of the switch in the head board's parts list (a part value, no layout change, as
10.12 allows; which grade is on the board is UNCONFIRMED today): 2.6 to 2.9 N, inside 2 to 4 N. (b) Order or print the
inserts in **three centre-pad lengths** (gap to the switch 0.0, 0.15 and 0.30 nominal) instead of three ring
thicknesses; the founder fits the one that clicks soonest without being held. Travel to the click then stays 0.25 to
0.45 mm, 0.2 mm or more short of Q2 and Q6. (c) Correct the force table and HEAD-M17 to the drawn section.

### 6. MAJOR: the four white LEDs of a group share one current-sink port; their spread is not in the light estimate

Board DESIGN.md H: the four white LEDs of a group are in parallel on one AW9523B port (10 mA), each with its own 33 ohm,
anodes on +3.3 V. The current splits by each LED's forward voltage. `rh_calc.py` block G (dynamic resistance from an
ideality of about 3.5, est.):

| Mean current | Forward-voltage spread 0.05 / 0.10 / 0.15 V | Brightest to darkest LED |
|---|---|---|
| 2.5 mA (hold) | 2.18-2.82 / 1.87-3.13 / 1.55-3.45 mA | **1.3 / 1.7 / 2.2 to 1** (est.) |
| 5.0 mA (show) | | 1.2 / 1.4 / 1.65 to 1 (est.) |

On top of that comes each LED's own brightness spread within one bin (often 1.3 to 1.6 to 1, est.). The Monte Carlo's
2.0 to 1 (white mask) assumes four equal LEDs. The phone-torch bench test, ruled as the gate (10.31 item 8), cannot show
this. A bigger ballast cannot help: 3.3 V minus about 2.9 V leaves no headroom.

**Fix.** (a) Order note on the head board: all white LEDs from one reel (UNCONFIRMED that JLCPCB will promise it).
(b) **Arrival check** on the bare board in a dark room: a sheet of printer paper 5 mm over the LEDs at the hold level;
note any white LED clearly dimmer. (c) The segment's thickness in front of each white LED is a free parameter of a
10-minute home print: print the segment 0.3 thinner in front of a dim LED (about 1.3 times brighter by the model
T = 1/(1 + t/0.25)). (d) State evenness as "2.0 to 1 from the chamber, times the LEDs' own spread".

### 7. MAJOR: the window slots cut the top plate free from the wall over 210 degrees

The slot (light-port A2.3) runs through the cap's corner from the chamfer to the plate's underside. In the three lit
arcs (3 x 70 degrees) the plate and the wall are two separate pieces with the PETG segment between them. The plate is
joined to the wall only over **150 degrees** (the back 110, two bridges of 20). Consequences the mechanics does not
carry:

- The grip sides (0 and 180 degrees) are the middles of lit arcs. There the wall's top edge is free; with finding 2 its
  bottom edge is not backed either. A pinch bends the wall in until it meets the board's edge 1.2 mm behind (est. about
  1 mm under 15 N per side). It feels soft and pushes the segment onto the baffles.
- R4_head 4 says the plate over the light chambers "spans 5.5 mm between the tray's inner wall and the cap's wall:
  stiff". It does not reach the wall. Resting on the segment, a 30 N press there sags 0.13 to 0.19 mm (clearance 0.3:
  OK). Without that support, a press at the edge would sag 2 to 3 mm (est., `rh_calc.py` block J). So **the segments
  are structural** (they carry the plate's edge to the wall in compression), which the light definition does not say.
- The plate's lip above the band is 0.57 mm thick square to the slot face; the wall's lip below is about as thin (0.55
  of chamfer and the 0.72 relief). Both are under R1 6.1's 1.0 mm MJF wall and are not among the thin places ruled
  (10.31 item 1: the 0.8 skin; item 9: the 0.75 band). R1 also gives 0.3 to 0.5 mm as the sharpest MJF edge radius: the
  0.55 mm black lines will print as soft rounded beads, not crisp lines.

**Fix.** (a) Keep, also with the white mask, the tray floor's **outer rim** in the lit arcs (r 37.5 to 38.2, z 51.9 to
52.3, 0.3 inside the bore; it is outside the board's edge, under the segment's keep-out): it backs the wall's top. (b)
Say in the light definition that the segments carry the plate's edge; crush ribs on both long sides; a press test on
arrival (30 N with a thumb on the black line above a band: no click, no gap). (c) Put the two slot lips on the JLC3DP
question list with the 0.8 skin, and draw the black lines 0.6 wide with a 0.2 break (R1 6.1).

### 8. MAJOR: the brow over the USB socket has no allowance (0 to 0.05 mm), set by two features of one MJF part

Light-port B2: the brow's underside is at z 50.90, which is both the posts' tops and the socket shell's top; clearance
above the shell 0 to 0.05. The board is slid 1.2 mm so that the socket's nose goes under the brow. MJF gives about
±0.3 mm (R1 6.1); between two faces at the same height on one part, 15 to 50 mm apart, I take ±0.1 to ±0.2 (est.). A brow printed 0.1 low: the nose
jams and the board cannot be slid home (assembly stops). A brow printed 0.1 high: a slit over the shell through which
the board's edge (bare FR-4, 0.65 behind the nose) and, with the white mask, the board's underside are seen.

**Fix.** Brow underside nominal **z 50.95** with a **0.3 x 45 degree lead-in** on its back lower edge, so the nose finds
its way under it; the marker step of 10.31 item 7 also blackens the board's edge over the socket (8 mm wide) and the
underside strip; a guide line: "if the board will not slide home, sand the brow's underside with two strokes".

### 9. MAJOR: the hooked overlap meets 10.31 item 1's 0.8 mm only with the cap centred

`rh_calc.py` block B. Nominal 1.15. MJF ±0.3 on a diameter (±0.15 on each radius), both prints at their worst:
**0.85 centred**. The cap is not centred: the latch presses it 0.3 to the left (the keys at 54.5 and 305.5 degrees lose
0.17): **0.68**; a hand pushing the head sideways moves it 0.3 (0.6 at the worst fit) on the base: 0.55 (0.25). Brief
10.28 item 1 also asks for no movement of the head at 20 N at its top; the cap's 0.3 to 0.6 mm of free radial play on
the base is such a movement.

**Fix.** Make the key's underside and the lip's top a **30 degree cone** (inward and down), so that the lip ramp that
pulls the cap down on its last degrees also centres it on the four keys: radial play 0, overlap 0.85 at the worst
prints. Recompute the lip and skin stresses with the cone's radial component (0.58 of the lift, est.).

### 10. MINOR: the definitions disagree with each other (settle in the closing revision)

- **Radius rule.** R4_head 10.7 item 1 and HEAD-M03: everything stationary inside r 37.4. Light-port: tray floor to
  r 38.2, baffles to r 37.5. Geometry is fine (the cap's pads end at z 47.9; the tray starts at z 51.9); the rule is
  wrong. Write it by height: inside r 37.4 below z 51.9, inside r 38.2 above.
- **USB cover.** R4_head 9: "cover in" after H6, "cover out" first in service. Light-port B1: fitted on the bench and
  never removed. The light-port's is right (it lies inside the 1.5 mm wall and turns with the cap).
- **Board slide.** R4_head H4 and service step (6) leave out the light-port's 1.2 mm slide; service must also slide the
  board 1.2 mm forward before lifting it.
- **Firmware.** The 45 minute auto-off of 10.31 item 4 is not in R4_head 10.5.
- **BP numbers.** 10.28 item 6: M3 insert BP-70, M2 insert BP-71; R4_head 10.1 leaves them out.

### 11. MINOR: the latch bar stands on the spreader plate

Measured on the r3 model (`rh_geom.txt` block 4): the spreader plate M-G05 (z 39.0 to 39.5, out to x -36.8) touches the
bar's underside (z 39.5) at **0.00 mm**; with the 0.06 mm tape of R4_head 2 they overlap. The bar must slide 2.1 mm
inward on it. Fix: the bar starts at z 39.9 or higher (finding 2's rise does it), or the plate is trimmed to x -33.5 at
the left.

### 12. MINOR: the M2 screws in the PETG lugs, and the 1.3 mm key

R13's 0.15 to 0.2 N m into a brass insert gives about 375 N on the countersink: **47 MPa on PETG** (yield about 50 at
23 C, 20 to 30 at 65 C, est.; `rh_calc.py` block I). The lug is crushed at assembly and creeps hot. "Stop when the heads
are flush" (light-port C4) is the right rule: say "flush, then stop: about 0.05 N m, 16 MPa". The board's location needs
no clamp force (the cap presses it onto the posts). The same creep applies to the tray's pads under the cap's lip-ramp
preload (up to 15 N): a tight cap may loosen to a ticking one after the first hot runs; the guide's remedy (pads 0.2
taller) stays. The 92125A052 needs a **1.3 mm hex key**; R13 says 1.3 is uncommon in cheap sets. The founder checks the
set; the lead rules whether a key goes on the list (10.12 item 5 says no tools).

### 13. MINOR: the TPU parts cannot be ordered from JLC3DP as drawn

R1 lists JLC3DP's only flexible material as FDM TPU 95A with a **1.2 mm** smallest wall. The button membrane (0.45 to
0.6), the cover's strap (0.5) and its anchor flange (0.45) are thinner. R4_head 5 and 10.1 speak of an "order sheet"
of nine inserts. Fix: both TPU parts are home prints (10.31 item 3 allows it); the order sheet says so; the founder's
printer must take TPU 95A (UNCONFIRMED: a Bowden printer may need very slow printing).

### 14. MINOR: with the cover in, the strap notch reads as a keyhole

The 4.4 x 2.5 notch under the opening stays open 1.0 mm deep in front of the 0.5 mm strap. Same finding as
`R4_head_review_hands.md` 7; I agree with its fix: the cover's face carries a tongue that fills the notch, 0.1 under
flush, the strap behind it.

## Rulings, line by line

| Ruling | Met / partly / not met | Evidence |
|---|---|---|
| 10.15 height: 133.0 or less with the design glass, printed tolerances at their worst | met | 132.80 recomputed (`rh_calc.txt` A); 133.53 with the most unfavourable glass, stated |
| 10.15 nothing added to the stack | met | tray pads 1.7 + plate 1.0 replace r3's bosses 1.2 + plate 1.5 |
| 10.15 no nylon cantilever under 2.0 carrying a service load | not met | latch bar 1.6 carries the twist in bending (finding 1); foot 1.5 carries the lift (finding 3) |
| 10.15 12 MPa in a shock, 3 MPa long | partly | stops 5.7 / 11.4 MPa at 5 N m (recomputed); latch root about 300 MPa (finding 1); foot 13.2 MPa (finding 3) |
| 10.15 root radii 0.5 or more; no wall under the process minimum | partly | radii stated (HEAD-M25); slot lips 0.57 unruled (finding 7) |
| 10.15 parts it deletes are listed | met | R4_head 10.1, light-port C1 |
| 10.16 item 1 no fibre (aerogel disc replaced) | met | closed-cell silicone sponge 0.8; pack +0.4 to 0.5 K (est.), recomputed series path |
| 10.18 item 1 no visible fastener | met in design | M3 and M2 screws inside the head; HEAD-M23 ray cast still to be run on the model |
| 10.18 item 3 inserts, no trapped nuts; clamp on metal | met | M3 into inserts with steel spacers on brass; M2 into inserts; r3 nut slots deleted |
| 10.18 items 4, 5 exact parts, stainless where wet | met | 92125A052, 91292A112, 93475A210, 94459A120/A130 as in `fasteners.py`; 92125A052 dimensions are ISO, not read on the page (UNCONFIRMED) |
| 10.19 item 1 lock: hidden, hard stop, nail latch, 5 N m both ways, lift cannot pull the cap off | not met | latch slips at 0.29 to 0.50 N m greasy (finding 1); release closed by the foot (finding 2) |
| 10.19 item 2 button: 12 to 16, dish 0.5 to 0.8, 2 to 4 N, no play, no rattle, gap 0.5 or less | partly | dia 12, 0.5 deep, sealed; force 1.65 to 2.04 N with the 1.6 N switch (finding 5) |
| 10.19 item 2 firmware 0.6 s / 2 s | met | R4_head 10.5 |
| 10.19 item 3 lit chamfer, three groups, back dark, no top slits, 2 to 1, no leak, cheap, clamped, bench test | partly | all drawn; 2.0 to 1 is the chamber only (finding 6); thin lip leak UNCONFIRMED |
| 10.19 item 4 port: snug, shroud 0.2 or less, no view of board, tethered, flush, nail, 12.35 x 6.5 plug | partly | 13.2 x 7.3 = plug + 0.425 a side; shroud 0.15; 54 of 92 750 lines meet the board's underside (ruled: marker); brow fit (finding 8) |
| 10.19 item 5 head heat 0.3 W | met | LEDs 0.10 W held, recomputed 4 x 0.565 lm x 2.6 % = 199 cd/m2 |
| 10.20 / 10.31 item 7 board colour | partly | white mask ruled; tray still has its floor in the text; white mask with JLCPCB assembly at no extra lead time UNCONFIRMED |
| 10.23 item 1 M2 insert boss 5.6; M3 boss 7.0 | partly | M3: 2.24 to the collar's edge (met); M2 at the post flat 0.82 to the hole, 0.62 beyond the knurl (OD 3.7 est.): ruled in 10.31 item 6 with a trial |
| 10.23 item 2 screws from the listed families | met | |
| 10.26 item 3 parts above the board cleared by 0.3, smallest distance | met for rigid parts | L1 0.50, U3 0.70, LEDs 0.50, tray 0.34 (definitions); TPU face over Q2/Q6 (finding 5) |
| 10.28 item 1 no head movement at 20 N | not met | cap radial play 0.3 to 0.6 on the base (finding 9) |
| 10.28 item 5 finger room | met | drum top z 26.8 at r 35 to 40 on both grip sides (measured); lobes front and back |
| 10.28 item 6 BP numbers | not met | finding 10 |
| 10.31 item 1 foot, 0.5 shadow line, overlap 0.8 at worst, bearing stated, 0.8 skin | not met | foot not in the text (finding 2); 0.85 centred, 0.55 to 0.68 off-centre (finding 9); bearing 8.9 mm2 per key stated |
| 10.31 item 2 12 degrees counter-clockwise, nail latch | partly | turn and direction right; latch fails (finding 1) |
| 10.31 item 3 TPU insert, about 3 N, JLC3DP flexible if offered | partly | about 1.8 N with the 1.6 N switch (finding 5); JLC3DP cannot print it (finding 13) |
| 10.31 item 4 0.6 s hold, 45 min auto-off | partly | auto-off missing (finding 10) |
| 10.31 item 5 fewest pads; 0.3 unloaded, 0.1 under 30 N | met in principle | 100 pads give 0.32 or more; all 100 can be joined to the hoop by 1.5 mm spokes between the parts (`rh_spokes.txt`); the closing revision may thin them |
| 10.31 item 6 height 132.80; lobes z 30.8; post flats; fits 0.3 to 0.4 | met | recomputed; lobes leave 1.2 under the 5.0 hole |
| 10.31 item 8 white tray and segments, baffles, graded window, bench test gate | partly | see finding 6 |
| 10.31 item 9 band 0.75 | met | |

## Manufacturing and fasteners

- **MJF (R1 6.1).** Thin places: skin 0.8 and band 0.75 (ruled), slot lips 0.57 (not ruled, finding 7), post wall
  0.82 (ruled). Fits 0.3 to 0.4 where R1 asks 0.6 for moving parts (ruled for P1, sanding remedies in R4_head 10.4).
  Pockets open inward: powder can escape. The head has no machined part: R9 / JLCCNC is not touched by it.
- **Home prints.** Tray and segments in white PETG (one bead 0.4, layer 0.15): printable. PETG near 70 C is close to its
  softening; finding 12. TPU parts: finding 13.
- **Fasteners (R13, `fasteners.py`).** M3 insert 94459A130: hole 4.0 x 5.0, boss 7.0, tip 92160A227: matches. M2 insert
  94459A120: hole 3.3 x 4.7 matches; its OD (3.7) and pack size are UNCONFIRMED in R13. M3 x 8 socket head 91292A112:
  3.64 mm in the 4.3 mm insert, tip at z 33.36 (the r3 model's screw ends at z 33.36: confirmed). M2 x 6 flat head
  92125A052: 4.0 x 1.2, key 1.3 (ISO data, not the page). Torques: finding 12.

## Walking through the steps

- **H0 to H2** (inserts, base on the collar, sponge, plate): basic tools (iron with the two tips, 2.5 mm key,
  scissors). In order.
- **H3, H4** (wires, pack, board): the 1.2 mm slide is missing (finding 10), and the brow can stop it (finding 8).
- **H5** (button from above, segments from inside the cup): can be done by hand; the segments now carry load (finding 7).
- **H6** (cap on, turn, click): works; the release for service does not (finding 2).
- **Service (pack change):** needs the 1.3 mm key (finding 12) and the board slid forward 1.2 before lifting. With the
  latch fixed and a release that reaches the tab, nothing else blocks it. The button and segments stay in the cap.

## The founder's complaints, coming back in another form?

- "**Tabs ... absolutely gonna break**" (the lower lid's tabs): the head's latch is a long thin printed bar that bends
  under the twist (finding 1). Same failure type in a new place.
- "**Button ... make sure it feels good**": with the 1.6 N switch the soft membrane gives a light 1.7 N click (finding 5).
  It does not wobble and it is smaller (visible disc 24.8 against r3's 47.4).
- "**LEDs ... like the V2 light-up chamfer**": the band is 2.0 mm on the chamfer face; V2's halo is 3.5 in plan (about
  4.9 on the face), all round. Three 2 mm arcs may read thinner than the founder expects (same as the hands review).
- "**USB ... you can see inside the PCB**": closed by the shroud and the brow, but the brow's fit can reopen a slit
  (finding 8), and with the white mask any slit shows white.
- "**Parts structurally sound**": the cap is no longer a closed cup (finding 7) and the foot is thin (finding 3).

## Confirmed by recomputation

- Height: 132.80 mm worst with the design glass; 133.53 with the most unfavourable glass.
- 5 N m = 130.5 N at r 38.3; stop faces 5.7 MPa (four share) and 11.4 MPa (two); tooth bearing 10.0 MPa.
- Latch bar stiffness 1.18 N/mm at E 1700 (cantilever formula); escape analysis differs (finding 1).
- TPU ring with a rigid centre r 6: 4.22 N/mm at E 45 (my solver reproduces the definition's 4.2 exactly); the drawn
  section is the problem, not the arithmetic.
- Plate sag with spans of 31 mm: 1.45 mm under 30 N (P a2 / 16 pi D, E 1000, nu 0.4): four pads are not enough.
- All 100 plate pads can be reached by spokes 1.5 wide with 0.3 to every part (`rh_spokes.txt`).
- Brightness 199 cd/m2 at 2.5 mA (Lambertian, 2.6 % of 4 x 0.565 lm over 94 mm2).
- M2 insert at the post's flat: 37.4 - 34.93 - 1.65 = 0.82 mm of nylon to the hole.
- M3 screw stack: 4.36 under the head, 3.64 mm in the insert, tip z 33.36 (also on the r3 model).
- Overlap 1.15 nominal; one-way fitting of the cap (keys 5.5 degrees off 180-degree symmetry = 3.7 mm at r 38.3, more
  than the 0.3 of channel play).

## Verdict

**Needs redesign of the cap's latch and of the closure's lower 2 mm with its release** (findings 1 to 3: guided tooth;
lips, keys and backing ring raised 2.0 under ruling 10.31 item 1; foot 2.0 thick). **Everything else: ready after the
listed fixes.** The rest of the closure (keys in pockets, 12 degree turn, hard stops), the TPU button, the tray with its pads, the window
segments and the port shroud are sound in concept and can be modelled once findings 4 to 9 are written into the
closing revision.

**For the lead to rule:** the latch release (nail slot through the foot, or a small screwdriver in the shadow line:
finding 2); the foot at 2.0 mm going 0.5 lower (finding 3); the 2.5 N switch grade in the board's parts list (finding
5); evenness stated as chamber times LED spread, with an arrival check (finding 6); the slot lips under the MJF wall
(finding 7); whether a 1.3 mm hex key goes on the purchase list (finding 12).
