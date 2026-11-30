# P1 puck (upper lid): the made parts

Revision 4, 29 November 2026: the appearance corrections of brief 10.14 and of the two audits (`review/AUDIT_looks.md` L-n,
`review/AUDIT_geometry.md` G-n) on the simplified design of brief 10.12 (revision 3). One note per made part: what it is,
process, material, colour, finish, quantity, critical sizes, how it is held, what the CAD checked. Sizes come from `params.py`
(the upper lid's new values are in `P["up14"]`) and `docs/P1_architecture_r2.md` (arch); the CAD readings P-2 to P-14 are in
INTERFACES.md. Estimates are marked (est.). Order sheets: one per part in `order/`; the whole list: `PART_LIST.md`.
Pictures before and after: `review/after_png/puck_before_*.png` and `puck_after_*.png`.

**What changed in revision 4, in plain words.**
- **The head is one black puck.** The see-through polycarbonate ring is gone. The whole visible head is now one printed black
  cup, the head cap M-G02, with a rounded top edge. Under it, hidden, the head base M-G01 carries the floor, the posts and the
  pack. Between the cap and the base's rounded foot runs one thin, even dark line (0.5 mm); the same 0.5 line runs round the
  button.
- **Light comes through 18 narrow slits** in the cap's top, one over each LED, in three groups of six (right, left and front;
  the back, where the USB port is, stays plain). Under the slits three small translucent arcs (M-G06) spread the light so that
  each slit glows along its length; they are hidden, pressed into pockets in the cap, keyed so they go in only one way. The four
  cap screws are black, flush, and sit in the same rhythm as the slits.
- **The USB-C port is a clean rounded slot** wholly in the cap, centred on the socket, big enough for any standard plug, with a
  soft black TPU plug (M-G07) that sits flush, is held by a strap so it cannot be lost, and comes out with a fingernail.
- **The drum top's collar is a clean ring** with two smooth lobes front and back. The four nuts for the head screws now slide in
  from inside the neck and are hidden; nothing is cut off, no pocket is open, nothing hangs below. LOCK and its arrow are
  engraved and read the right way from the cook's side.

## Height (brief 10.1, 10.10 item 5, 10.14 item 6)

| | Seat plane to the head top |
|---|---|
| Nominal, from the model (head cap M-G02 top z 54.60) | **127.60 mm** (limit 133.0), unchanged |
| Worst case, every tolerance that adds height | **133.226 mm**: 0.25 over revision 3 (132.976), 0.226 over the limit: **OPEN, P-14** |
| Worst case with the design glass 3.0-3.2 | 132.50 mm |

Why: the definition's ring was machined (+0.05 in the worst stack); the cap ruled by brief 10.14 is printed (MJF +-0.3). The
nominal stack is unchanged: floor 37.0-38.5, plate 39.0-39.5, pack 39.56-50.06 (the Jauch pack at its listed 10.5), board
50.9-51.9, cap bosses 51.9-53.1, cap top plate 53.1-54.6, button cap 53.4-54.4. The choices for the lead are in INTERFACES P-14.

## Parts

### M-FW01 lower drum (JLC3DP MJF PA12 black, as printed; order 2)
Skirt, deck, bellmouth (throat r 26.0), seam floor with the lower lip **rounded R0.3** (L-10; was a sharp 60 deg edge), 3 bayonet
hooks with centring teeth and detents, 3 seat ribs, guard recess r 37.0 with 6 pips, 3 snap hooks for the inlet sleeve (**leg
1.1 thick, 0.6 clear of the land, catch 0.6 tall with a 0.4 lead-in**, G-6), 4 column stubs dia 8 with holes 5.3 for the steel
sleeves. Held by the bayonet on the hub's lugs (30 deg clockwise) and 4 x M3 x 12 through the sleeves into the drum top. 26.5 g.

### M-F01 inlet guard (JLCCNC laser-cut 304, 0.5; order 3)
Disc dia 73.3 with 511 holes dia 2.4 on a 2.9 hex pitch inside r 35.5 (P-6), open area 23.1 cm2. 7.6 g. Unchanged.

### M-F02 inlet sleeve (MJF PA12 black; order 3)
Flange r 35.8-38.5 stepped to z 9.0 under the guard (P-3), tube to its foot z 5.9 with the sponge ring (r 35.5-37.0)
on the well rim (brief 10.8). Snaps under the drum's three hooks. 1.2 g. Unchanged.

### M-S01 column sleeve (JLCCNC turning, SUS304, no finish; order 6, 4 used)
Dia 5.0 x 9.00 +-0.05, bore 3.2. The column screws clamp steel only (brief 10.10 item 7, P-2). 0.83 g each. Unchanged.

### M-T01 drum top with the neck (MJF PA12 black; order 2)
Crowned skin 1.5 (clean), **R2 at the neck's foot** (was R5: finger room, G-26), cap band and seam roof with the **upper seam lip
rounded R0.3** (L-10), 4 column heads with M3 nut slots (floor z 18.8, end wall 1.03), column stubs embedded 0.3 in the skin all
round (G-13), neck dia 56 x 10, 4 pilasters, key 3.0, opening dia 52.4 with 3 crush ribs. 26.7 g.
- **Collar (L-1, G-2, brief 10.14 item 3):** one clean ring r 35.2, 1.2 thick on the grip sides (underside z 35.8), running into
  two smooth lobes front and back (bottom z 31.8, flat over |x| <= 20.5, S-blends to |x| = 27.5). R0.5 along the whole lower outer
  edge and R1.0 at the neck, each in one chain; R0.4 on the top edge. Seen from outside or from below: a ring and two lobes, no
  hole, pocket or cut-off boss.
- **Collar nuts (BP-18, 4 x M3):** each slides in from inside the neck's bore along y into a closed slot 5.8 across flats
  (z 33.0-35.7) and clicks past two 0.3 bumps, so it stays put before its screw is in. Least nylon round a slot: 1.20 (floor
  1.20, roof 1.3, outside 1.2 or more). The slot mouths face into the neck's bore: covered by the head floor above and the hat
  below once assembled. The M3 x 8 screws from the head floor engage as before (puck_checks P2).
- **Finger room under the head (grip sides +x, -x):** 8 high or more from the head's edge (r 40) in to r 28.5 = **11.5 of the
  12 mm deep** (the last 0.5 at the neck's face are its R2 foot and R1 root rounds); 10.2 high under the head's rim. Front and
  back the lobes come down to z 31.8 (the grip sides are where the fingers go).
- **LOCK and arrow (L-5, G-3):** engraved 0.45 deep (1.05 of skin left), single-line letters with 0.8 strokes (the letter shapes
  of the cartridge cap's LOCK), 4.0 tall, 1.1 apart, at 270 deg on r 46: they read left to right from the cook's side with
  their tops towards the head; the arrow under the word points clockwise, the way the drum turns to lock. Fill them with a white
  paint marker if wanted (black on black is quiet).

### M-T02 hat (JLCCNC turning and milling, 6061-T6, black anodise Type II, NO bead blasting; order 2)
One file: seat cut for the motor's published height 13.5 (seat z 28.30, ceiling 1.95). Flange dia 51.8 -0.05/-0.10,
3 posts M3, **holes flat-bottomed 4.2 deep with 3.7 of full thread, 0.9 left to the flange underside** (G-7), lead slot, centre
relief dia 7, motor countersinks dia 4.4 on dia 12. Shim room for M2 washers as before. 10.5 g.

### M-FW03 hub cup (JLCCNC, 6061-T6, **black** anodise; order 2)
Bore dia 1.50 H7, spigot dia 30.0 to z 23.2 (P-7), flange with 3 x M2 through, 2 countersinks from below. The dia 9 x 0.3 recess
now reaches the bore: no 0.01 tube (G-4); the H7 length is the 0.9 of floor under it. The 0.65 webs between the bore and the two
bell-screw holes are set by the motor (screw spacing 5.0, shaft 1.5) and stated on the drawing. Black so that nothing bright
shows through the exhaust seam (L-11). 5.8 g.

### M-FW05 wheel clamp ring (JLCCNC, 6061-T6, **black** anodise; order 2)
Ring r 14.2-19.3 x 1.0 (bore dia 28.4, G-8: 0.8 inner land at the countersinks) with 3 solid pins dia 2.8 x 0.95 and 3
countersinks for M2 x 4 (P-7). The 0.3 outer land stays (the wheel's back plate begins at r 19.5) and is stated on the drawing.
Black (L-11). 1.4 g.

### M-FW02 fan wheel (MJF PA12 black, printed on its back plate; order 2)
11 backward-curved blades 1.2 thick, tip r 40.0 (trimmed: nothing past the OD), exit 8.5; each blade in two pieces on one camber
line, the lower one starting with its own round nose 0.2 outside the shroud lip's inner face and its foot 0.35 in the shroud
(G-9: no fin, knife edge, sliver or crack). Shroud lip trimmed R 2.70 (P-8): 1.30 to the bellmouth nominal, 0.30 at the worst
stack; eye 14.17 cm2. 9.4 g.

### M-G01 head base (MJF PA12 black; order 2) (was the head shell)
Dia 80 foot (z 37.0-38.5, **R1.3 on its bottom edge**, L-10), floor 1.5 with the dia 54 x 0.5 recess cut first so that the
ribs, stops and bosses stand on its floor (**one body**, G-1, G-10), two kidney slots, 4 floor bosses dia 8 with the M-S02 steel
spacers, pack pocket 55.0 x 35.5 centred x +6.5 for the Jauch pack (ribs, end stops; the +x ribs run into the lip), 4 posts
**dia 8** with M2 nut slots (walls 1.0 or more, G-10), a lip r 37.1-38.2 to z 39.2 inside the cap's skirt (0.3 clear, 0.36 under the pack: it closes
the shadow line to light and sight), and the USB-C port's inner surround: two cheeks beside the socket, a web under it and a 1.1 face plate round the
socket's mouth (0.3 clear, a slot for the cover's strap), so that only black nylon and the socket's face show in the open port. 9.1 g.

### M-G02 head cap (MJF PA12 black; order 2) (replaces the polycarbonate top ring)
One printed cup, the whole visible head: top plate z 53.1-54.6 with 18 light slits, side wall r 38.5-40.0 down to z 39.0 (the
0.5 shadow line above the base's foot), **R2.0 on the outer top edge**, R0.3 at the bore (r 24.2: 0.5 round the button cap) and
the skirt's edge. Four seat bosses dia 7 on the board (one load path, as the ring's: P-11) with countersinks for the black M2
screws; three pockets r 34-38 under the slits (ceiling z 53.6: 1.0 of nylon over them under the R2 round) each with three crush
ribs and a corner key for the light arcs; the USB-C opening. 9.5 g.

**Slits against the LEDs** (LED positions from `pcb/head_board/reports/board_dump.json`; puck_checks P5):

| Group | LEDs (angle) | Slits (angle) | LED centre to slit centre along / across | Light path |
|---|---|---|---|---|
| right | D1 330, D2 342, D3 354, D4 6, D5 18, D6 30 | the same | 0.00 / 0.23 | LED 0.8 tall, 0.40 air, 0.45 diffuser, 0.05, slit 1.0 |
| left | D7 150, D8 162, D9 174, D10 186, D11 198, D12 210 | the same | 0.00 / 0.23 | as above |
| front (cook) | D13 240, **D14 249**, D15 264, D16 276, D17 288, D18 300 | 240, **252**, 264, 276, 288, 300 | 0.00 / 0.23; **D14: 1.89** / 0.23 | as above; D14's window is 4.7 long |

Every slit is 1.2 wide x 5.0 long (round ends) on r 36.33 (r 35.73-36.93); every LED (0603, tangential, at r 36.1) lies under its
slit's full-width part (1.9 each side of the centre). D14 was moved to 249 deg on the board (DESIGN C-9) and sits at the end of
the regular slit at 252: it lights its slit from one end (est.: a little brighter at that end). Screws at 45, 135, 225, 315 deg,
15 deg from the end slits of each group.

### M-G06 light arcs (new; JLC3DP SLA translucent resin, or natural PETG printed at home; 3 per lid, order 6)
Three identical diffusers, 3.5 wide (r 34.45-37.95) x 0.85 thick (z 52.70-53.55) x 72 deg, one per LED group. Six windows in
the underside over the LEDs leave **0.45 of diffuser over each LED** (and 0.40 of air over the LED's top); 0.85 between. Two
feet (2 x 2) stand 0.1 over the board so the arc cannot sit on an LED. One corner cut at 45 deg meets a key in the pocket: the
arc goes in one way only. Held by three crush ribs in its pocket (0.15) before the cap goes on, then trapped between the cap
(0.05 above) and the board (0.1 below its feet): **clamped in place, not glued.** What it does to the light (est.): a bare slit over
an LED shows a bright point; the 0.45 resin over the LED and 0.85 beside it spread that point along the slit's 5 mm, so each slit
reads as a glowing dash; it also closes the slits from inside, so no grease, steam or water gets to the board. Resin scatters
more than PETG; PETG gives brighter, slightly spottier slits (the order sheet says how to soften it). 0.15 g each.

### M-G07 USB-C cover (new; TPU 95A black, printed at home or by JLC3DP FDM; order 3)
A soft stopper that fills the stadium opening (drawn 0.03 small a side; printed 0.1 large a side so that its own grip keeps it
in), its face following the head's cylinder 0.1 under flush (never proud); a fingernail scallop 6 x 1 x 0.8 in its lower edge;
a strap 4 x 0.45 x 11 from its lower inner edge to a toggle bar 16 x 2 x 1.2 that lies behind the cap's wall under the opening
(the bar is wider than the opening: the cover cannot be lost). Open, it hangs on its strap below the port and **a plug of the
largest overmould (12.35 x 6.5) goes into the socket with nothing in the way** (the strap lies in the 0.5 under the plug).
Print: flat, the outer face up, no supports (settings in its order sheet). 0.25 g. Fit it last; pull it out before the cap is
lifted off.

### M-G03 button cap (MJF PA12 black; order 3)
Dia 47.4 x 1.0 (z 53.4-54.4) on the switch, 3 tabs 2.2 wide reaching r 25.9 under the cap (0.5 free), travel and stops unchanged;
the tab legs inside r 23.6 (G-12); R0.3 on its top edge. 1.8 g. The ruler check of REVIEW R-8 now reads "across the head cap".

### M-S02 head-floor spacer (JLCCNC turning, SUS304, no finish; order 6, 4 used)
Dia 5.0 x 2.95 +-0.05, bore 3.2: in the floor bosses on the collar top. 0.27 g each. Unchanged.

### M-G05 spreader plate (JLCCNC laser-cut 5052, 0.5; order 2)
A strip 34.8 wide of a dia 73.6 disc (between the pocket ribs), corners R1.0, two notches from the long edges round the -x end
stops and an open notch round the +x stop. No web under 0.5 (G-5: the old plate hung on 0.01-0.36 webs at its boss holes, post
notches and rib slots). 3.2 g.

## Bought parts placed in the upper lid
Motor FlyFishRC Flash 2004 1800KV with its 3 leads into the fan board's push-in terminal (BP-50); the Jauch LP103450JH pack
with its two 70 mm wires into the head board's push-in terminal J2 (BP-52); one six-wire PicoBlade cable 100 mm (BP-54);
two 22 AWG supply wires 140 mm (BP-55); sponge seal ring and pilaster pads (BP-42); guard ring, head ring and floor washers
(BP-57); aerogel disc (BP-56); thermal pad (BP-30); M3 screws, nuts and washers (BP-16, BP-18); M2 screws and nuts (BP-59): **the
four cap screws M2 x 8 countersunk are black** (black-oxide or black-coated A2; purchase list line for BP-59).

## Boards (released STEP files placed by their outline notes in `boards.py`)
Head board M-E01 and fan board M-E02, not laid out again (brief 10.14 item 6).

**Round r4 (brief 10.20; `board_models.py`, `board_artwork.py`; table `proto/docs/r4/R4_board_models.md`).**
- What they are: bought assembled boards (JLCPCB, files in `proto/pcb/`; nothing in the fabrication files changes). In the model each
  board is a named group: the board (FR-4 1.0, head black mask, fan green mask) and one body per placed part (121 head, 59 fan) in
  its real colours, at the placement file's centre, turned so that its leads land on the footprint's pads in the KiCad board file.
  Parts not placed in the simplified build are not drawn; their bare gold pads are (read from the released solder-mask gerbers:
  82 openings on the head board, 87 on the fan board, plus the fan board's bare ring and hole pads), inlaid 0.035 deep so the
  board's outside does not change. White print is not drawn (file size: lead to rule).
- Critical sizes: head board underside z 50.90, top z 51.90; fan board 30.60 / 31.60; outlines dia 74.6 and 50 (unchanged).
  Tallest top-face parts of the head board, largest heights: SW1 1.50 (centre), L1 1.20 (x -10.5, y 22.7), LEDs 1.10 (allowance,
  UNCONFIRMED), SC-70 transistors 1.10, VSON Q1 / Q2 1.05, U2 / U3 1.00. The head above them must clear each by 0.2 or more.
- How held: head board on the head base's four posts (M2 screws), fan board on the hat over its thermal pad (three M3 screws);
  both unchanged in this package.
- Checked: `python3 r4_checks_boards.py` (rows BRD-01 to BRD-60), STEP round trip (0 FAILED), the r4 board STEPs read back with
  names and colours; independent check `proto/docs/r4/boards_check.md` and corrections `proto/docs/r4/HANDOVER_boards.md`.
- Open for the head package: L1 touches the r3 cap (0.000) and SW1's frame, Q1, Q8, Q10, Q13 and the 18 LEDs are 0.0 to 0.165
  from the r3 cap or light arcs at their largest heights (rows BRD-60).

## Wiring (paths along their routes, est.; `harness.py`, checked in `puck_checks.py` P3)
Six-wire cable 17 mm + 62 mm lift slack of 100; supply wires + slack and strip of 140; pack wires against the pack's 70 mm.
Unchanged by revision 4 (the head base keeps the shell's floor, slots and posts).

## Left as they are, with the reason
- **L-12, partly:** the shadow line round the button is now 0.5 and even, but looking straight down it you can still see, at the
  three tabs, 0.6 x 0.5 of the board's slot beside each tab. A shield would have to sit under the shadow line; the board's top
  face there is full of parts and the button needs 0.25 of travel down and 0.5 of free travel up, so nothing of nylon 1.0 thick
  fits between (est.: a dark speck, from directly above only).
- **G-8, partly:** the clamp ring's outer land at the countersinks is 0.3 (the ring cannot grow: the wheel's back plate begins at
  r 19.5); stated on its drawing as accepted.
- Older small features the audits did not list, left because they are hidden and harmless: a 0.39-0.47 slit between each column
  head's outer face and the seam roof's lip in M-T01 (it may fuse in printing); 0.5 between the guard pips and the recess wall in
  M-FW01; the kidney slots' narrow ends in M-G01; the wheel's 0.4 balance ticks.
- The worst-case height (P-14): for the lead.

## Checks (revision 4)
`python3 review/upper_rows_of_checks.py` (the upper-lid rows of checks.py on the upper lid with the boards and wiring, and
puck_checks P1-P6) writes `out/checks_upper_lid_rows.txt`; `python3 review/puck_selfcheck.py` repeats the geometry audit's own
measurements per part (`review/after_out/puck_selfcheck.json`). Results are summarised in STATUS.md and INTERFACES.md.
