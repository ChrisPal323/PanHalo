# Round r4: the head. The lead's baseline design (30 November 2026)

This is the starting design for the head's definition. It comes from the lead's own study of the r3 head, the board and
brief 10.19. Two engineers detail it at the same time: one the mechanics (`R4_head.md`), one the light and the USB port
(`R4_head_light_port.md`). **Start from these numbers. Change one only where a calculation or a measurement on the
model shows that it must change, and write down why.** Everything here is to be verified; nothing has been built.

Frame: the lid frame of `proto/cad/p1/params.py`: r from the axis, z up, mm; z = 0 is the glass's outer surface at
r 46; angles counter-clockwise from +x seen from above; +y (90 degrees) is the back with the USB-C port, -y (270) faces
the cook.

## 1. Facts the design stands on (measured on the r3 model and the board files; check them)

- Head: dia 80 (r 40.0), underside z 37.0 (on the collar of the drum top M-T01: a ring of r 35.2 with two lobes front
  and back), top z 54.6. **The top stays at z 54.6** (127.6 mm above the seat plane): with the design glass the worst
  case is 132.5 mm, inside the limit, so the 0.3 mm that brief 10.15 would allow is not taken: the space above the
  board is too precious.
- Board M-E01: dia 74.6 (r 37.3), underside z 50.9, top face z 51.9. **Only 2.7 mm from the board's top face to the
  head's top.** Four plain holes dia 2.4 at (+-24.7, +-24.7) (r 34.9 at 45, 135, 225, 315 degrees). Three slots through
  the board, 3.4 x 3.4, at r 23.1 to 26.5, at 90, 210 and 330 degrees (unused in r4 unless you need them).
- On the board's top face (brief 10.26 item 3): switch SW1 1.50 tall at the centre (body about 5.1 x 5.1; TS-1187A
  class: travel about 0.2 to 0.25 mm, 1.6 or 2.5 N); inductor L1 1.20 tall at (x -10.5, y 22.7); eighteen 0603 LEDs,
  0.8 nominal and 1.10 at most, on r 36.1; small transistors and chips up to 1.10. Everything of the head above the
  board clears each by 0.3 mm or more. The coloured board model is `proto/cad/p1/boards.py` + `board_models.py`.
- LEDs: three groups of six at an even 12 degree pitch (7.6 mm), centred on 0 (right), 180 (left) and 270 (front)
  degrees: in each group white at -30, -6, +6 and +30 degrees from its centre, amber at -18, red at +18. The gaps in a
  white segment are therefore at the amber and the red LED (15 mm between white LEDs there). Top-emitting. White
  ballast resistors stand just inboard of each LED (r about 33 to 34.5). The board's solder mask is black.
- USB-C socket J4: under the board at the back, shell 8.94 wide x 3.26 tall, z 47.6 to 50.9, mouth at y 38.0 (2 mm
  inside the head's surface). A plug's body is up to 12.35 x 6.5 mm.
- Pack, pocket, wires, floor slots, the steel floor spacers M-S02: as r3 (`proto/cad/p1/PARTS_PUCK.md`).
- Fasteners and inserts: only from `proto/cad/p1/bought/fasteners.py` (brief 10.23): M3 insert 94459A130 (4.3 long,
  4.0 hole 5.0 deep, boss 7.0), M2 insert 94459A120 (4.0 long, 3.3 hole 4.7 deep, boss 5.6), M2 x 6 flat head
  92125A052 (head 4.0 x 1.2), M2 x 6 socket head 91292A831 (head 3.8 x 2.0), M3 low head 92855A307 (6 mm, head
  5.5 x 2.0), M3 socket head 91292A111 / A112.

## 2. The parts

| No. | Part | Baseline |
|---|---|---|
| M-G01 | Head base (black MJF PA12), hidden | Floor disc r 38.2, z 37.0 to 38.5, with **four notches in its rim** (each about 16 mm long, r 35.9 to 38.2) that let the cap's lugs pass. Four posts dia 8 under the board's holes, each with an **M2 insert 94459A120** set from the top. Pack pocket, ribs and floor slots as r3. The lower part of the USB port's shroud. One **printed latch** for the cap. Held on the collar by four M3 screws from inside the head into **M3 inserts 94459A130 in the collar's lobes** (the slide-in nuts go) |
| M-E01 + M-G06 | Head board and **light tray** (white printed part), fixed together | Four **M2 x 6 flat-head screws 92125A052** through countersunk lugs of the tray (lug about 1.3 thick on the board, so the head is flush) and through the board into the posts' inserts: 3.7 mm of thread in the insert. The tray is stationary: it locates on the board's four holes |
| M-G06 | Light tray | In each LED group's arc (about +-36 degrees): a thin white floor on the board (0.4) with windows for the LEDs and resistors, an inner wall at about r 33, end walls, and if the optics need it a low baffle between the LEDs and the window. The three chambers are joined into one ring part by a thin hoop and the four screw lugs. It also carries **three or four small pads that support the cap's top plate** between r 15 and r 28, standing on part-free places of the board |
| M-G02 | Head cap (black MJF PA12): one cup, the whole visible head | Top plate z 53.6 to 54.6 (1.0 thick). Side wall r 38.5 to 40.0 **down to the head's underside z 37.0** (the r3 shadow line at z 39 goes). A **45 degree chamfer of 2.2 mm** on the top outer edge, from (r 40.0, z 52.4) to (r 37.8, z 54.6). **Three windows through the chamfer**, one over each LED group (about +-35 degrees), with solid black bridges between them: the cap stays one piece. **Four lugs at its lower edge** (about r 36.0 to 38.5, z 35.5 to 37.0, 14 mm long): the cap goes on from above, the lugs pass the base's notches, and a turn of about 20 degrees brings them under the base's floor (2.0 mm of overlap or more), against a hard stop; the latch then holds it. The underside of the top plate over the light chambers is lined with the aluminium foil tape of the purchase list (the chamber's roof). The plug opening of the USB port at 90 degrees. **The button is part of the cap** (below) |
| M-G08 | Window ring (translucent printed part) | The three chamfer windows as one part on a thin hidden hoop, pressed into the cap from inside and keyed to it; it turns with the cap. Its outer face is the lit chamfer; its inner face is the outer wall of the light chamber. Wall thickness graded along each segment to even out the glow |
| - | **Button: a dished diaphragm in the cap's top plate, no separate part** | A dish of dia 14, 0.6 deep, in the centre of the top face: its floor is the button. Round it, on the underside, the plate is thinned to about 0.5 over r 7 to 12: that ring flexes. A small pad under the dish's centre rests 0.1 above the switch. Seamless top face: nothing can get in, wobble, rattle or fall out; a flat object cannot reach the dish's floor. To be compared with a separate button on a printed flexure under a hole in the cap (brief 10.19 item 2), with the stack over the switch in numbers |
| M-G07 | USB cover (TPU), tethered to the cap | As r3 in principle; the opening, the shroud and the cover are the light-and-port engineer's |
| BP | Insulation under the pack | Closed-cell silicone sponge disc, 0.8 mm (purchase line 24), instead of the aerogel disc |
| deleted | Button cap M-G03 (if the diaphragm works), the four black M2 x 8 cap screws, four M2 nuts, four M3 collar nuts, the three light arcs (replaced by M-G06 and M-G08), the aerogel disc | |

## 3. What each engineer must settle

**Mechanics (`R4_head.md`):** the closure in every detail (lugs, notches, hard stop, latch; which way it turns compared
with the drum's lock, which is clockwise to lock; 5 N m in both directions; the 45 N lift with shock through the cap's
lugs; a 30 N pinch that ovalises the cup; MJF tolerances; no rattle); how the cap's inside clears every part on the
board and the tray while it turns; the top plate's support (a 30 N press anywhere must not bring it onto a part); the
button (diaphragm against flexure button: force 2 to 6 N in all, pre-travel 0.05 to 0.3 mm, never held down, always
clicks, with the printing tolerance of the thin ring; what a 30 N poke does); the inserts and their installation
order; the insulation and the pack's temperature; the stack and the height, nominal and worst; the assembly and
service steps; its parts' parameter block and checks.

**Light and port (`R4_head_light_port.md`):** the tray's and the window ring's sections; material and process for each
(the tray white: JLC3DP white nylon or home-printed white PETG; the window translucent: JLC3DP translucent resin,
white nylon thin, or home-printed natural PETG); a Monte Carlo estimate of the brightness along a lit segment and the
window grading that evens it (target about 2 to 1 or better, no visible point of light); daylight brightness at the
board's LED currents; amber and red through the same window; light leaks; the look unlit (three pale arcs on a black
head: make it deliberate); the bench test with a phone torch; how the chamfer and the port meet at the back; the USB
port's opening, the closed shroud round the socket's shell (the board with its socket comes down into the base from
above: show how the shroud closes over it), the cover and its tether on a cap that turns, and a ray-cast proof that
no line of sight from outside reaches the board, the battery or the inside; its parts' parameter block and checks.

**The envelope between the two** (so that both can work at once): the light zone is r 33.0 to 38.4, z 51.9 to 53.6,
within +-37 degrees of 0, 180 and 270 degrees, plus the chamfer corner (r 37.3 to 40.0, z 52.4 to 54.6) in the same
arcs: the light-and-port engineer owns what is inside it; the port zone is |x| 9 or less, y 28 to 40, z 44 to 53.6:
also the light-and-port engineer's. The mechanics engineer owns everything else and keeps the cap's lugs, stop, latch
and the top plate's supports out of both zones. Where one needs a change in the other's zone, each writes it under
"Requests to the other definition"; the closing revision settles them.
