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
  the back, where the USB port is, stays plain). Under the slits three small translucent arcs (M-G08, white nylon) spread the light so that
  each slit glows along its length; they are hidden, pressed into pockets in the cap, keyed so they go in only one way. The four
  cap screws are black, flush, and sit in the same rhythm as the slits.
- **The USB-C port is a clean rounded slot** wholly in the cap, centred on the socket, big enough for any standard plug, with a
  soft black TPU plug (M-G07) that sits flush, is held by a strap so it cannot be lost, and comes out with a fingernail.
- **The drum top's neck is one clean round neck** under the head (brief 10.54 item 3): a plain cylinder dia 70.4, the same all
  round, with one round at its foot; the four M3 inserts for the head are set from its top and hidden under the head. LOCK and its
  arrow are engraved and read the right way from the cook's side; the index triangle is gone (10.54 item 4).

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

### M-FW01 lower drum (MJF PA12 (PCBWay) black, as printed; order 2) - round r4 (twist-lock package, R4_joint rev B, brief 10.28, 10.32, 10.37)
**What it is:** the drum's lower half: skirt, deck, bellmouth (throat r 26.0), seam floor with its R0.3 lip (r3 outside, unchanged), and
the female half of the twist-lock. **Claws (one per hub block, at 90 (key), 205, 330 deg):** an opening (lug width + 4 deg), a lead
shelf with a 0.8 lead-in, a **foot 3.0 thick** (z 2.3-5.3) that the lug sits on (the hard seat), a **stop block** 8 deg (7.9 at r 56.5)
from z 5.3 up into the deck whose face meets the lug's stop flank from **r 54.2** outward (contact 9.4 mm2 per block), a thick wall
2.5 with a 45 deg lead-in, a ring beam under the deck (underside z 8.7, 0.4 over the lug tops) and a rail in each closed arc.
Rounds: foot root R1.0, R1.0 under the beam at each stop block, **R1.0 upright where each stop face meets the thick wall** (r4
corrections F7). **Three plunger bosses** dia 6.4 at r 47.6 (face z 4.5, 0.8 over the track) with deck pads dia 11; through hole
dia 3.5: the ball plunger BP-72 cuts its own M4 thread. **Three rigid catches 1.0 thick** (z 7.45-8.45, legs r 39.8-40.9) hold the
pilot sleeve. **Four column stubs** (dia 9.4 to z 14.2, cone to dia 8.4 at z 15.1, dia 8.4 to the joint face z 17.0) with pockets
dia 7.0 from the deck's underside to z 14.5 (screw head and sleeve flange) and **barrel holes dia 5.60 with three crush ribs** (class
R: 1.0 wide, tips on dia 4.60, 0.5 x 45 lead-in) that grip the steel sleeves' barrels: the two drum halves locate on four steel
barrels with no play (r4 corrections F1). 32.0 g (r3 26.4).
**Process and finish:** MJF PA12 black, as printed. The three foot tops are functional: no support marks, no filler, flat within 0.1.
Holes dia 3.5 and 5.6 and pockets free of powder; the crush ribs are not sanded. **Critical sizes:** foot 3.0 (z 2.3-5.3), ring beam
underside z 8.7, thick wall r 59.0, stop face from r 54.2, boss face z 4.50, rib tips dia 4.60, pocket floor to joint face 2.50
+0/-0.2. **How it is held:** on the hub by the twist-lock (30 deg clockwise; the plungers click into the detent); to the drum top by
four M3 x 8 socket head screws 91292A112 (from below, heads 0.1 under the deck) through the flanged sleeves M-S01 into brass inserts.
**What was checked:** `r4_checks_joint.py` (J2, J4, J5-J12, J17, J19-J22, JC-F1, JC-F3, JC-F5a, JC-F7), the sweep (lowered at 30 deg,
turned 30 to 0 deg in 1 deg steps, 0 overlap), keying (reachable at 28-32 deg only), STEP round trip.

### M-F04 plunger plugs (MJF PA12 (PCBWay) black; order 6, 3 used) - new in r4
A plug in the top of each plunger hole hides the plunger's end from the exhaust seam: pin core dia 3.4 x 1.2 with **three crush
ribs to dia 4.2** pressed into the hole's threaded top (0.35 per side into the crests), head dia 5.2 x 1.0 on the boss top; a touch
of RTV108 under the head once the plunger's setting is final. A pick takes it out. 5.0 from the wheel's swept circle. Checked: JC-F4.

### M-X10 practice block (MJF PA12 (PCBWay) black; order 2) - new in r4 (brief 10.37 item 8)
20 x 15 x 10 with two holes dia 4.0 x 5.0 for the M3 inserts 94459A130, two dia 3.3 x 4.7 for the M2 inserts 94459A120 and one dia
3.5 through hole for the ball plunger 85015A46: the founder's first try of the soldering iron and of the plunger's self-cut thread,
before the real parts. Not in the assembly (`puck_drum.practice_block()`). 2.7 g.

### M-F01 inlet guard (laser-cut (PCBWay) 304, 0.5; order 3)
Disc dia 73.3 with 511 holes dia 2.4 on a 2.9 hex pitch inside r 35.5 (P-6), open area 23.1 cm2. 7.6 g. Unchanged.

### M-F02 pilot sleeve (CNC turning (PCBWay), 6061-T6, black anodise Type II, NO bead blasting; order 2) - round r4 (was the printed inlet sleeve)
**What it is:** a turned ring that locates the drum sideways on the hub (brief 10.32 item 5): its bore dia **72.60 +0.05/0** (Ra 1.6,
after anodising) slides over the hub's register dia 72.50 0/-0.05 (0.05 to 0.10 radial, measured 0.050 on the model). Tube r 35.8-
**37.1 (skirt 0.80)** down to z 1.9; flange r 35.8-39.5 with a **rim 0.80** (r 38.7-39.5) round the drum's land; **three notches 6.6
wide to r 38.0 with R1.0 inside corners** (they pass the drum's catches; the sleeve is then turned 60 deg and hangs on them). Bedded
in RTV108 on the drum's land (the bed holds it in use; the rim centres it cold at assembly). 6.7 g. **Critical sizes:** bore 72.60
+0.05/0 concentric with the flange within 0.05; walls 0.80 (CNC aluminium minimum). **Checked:** J18a-g, JC-F5b, JC-JP4 (no
knife edge), round trip. First-fit check for the guide: after the cure the sleeve cannot be moved by hand.

### M-S01 column sleeve (CNC turning (PCBWay), SUS304, no finish; order 6, 4 used) - round r4
Flanged: barrel dia **5.00 0/-0.05** x 2.90, flange dia 6.6 x **0.80 +-0.03**, bore 3.2, overall **3.70 +-0.03**, ends square,
deburred. Its flange lies on 0.40 of RTV108 under the pocket floor (z 14.5), its barrel is gripped by the lower drum's crush ribs and
its top bears on the insert's face at z 17.0: the column screw clamps steel on brass only, even with the nylon printed 0.3 long. 0.43 g each.

### M-T01 drum top with the neck (MJF PA12 black; order 2) - round r4, neck after brief 10.54
Crowned skin 1.5 (the r3 crown, clean), cap band and seam roof with the upper seam lip R0.3, 4 pilasters, key 3.0, opening dia
52.4 with 3 crush ribs, the r3 0.30 relief over the fan wheel (r 26.2-40.8, flat z 25.56: **inside as r3**, brief 10.36; unchanged
by 10.54, row JK-7 0.000 mm3). r4: **four plain round columns dia 8.4** down to the joint face z 17.0 (0.3 chamfer) with blind
holes dia 4.0 x 5.0 for the M3 heat-set inserts BP-70 (94459A130, set flush with the column ends) and dia 3.4 on to z 23.5 for the
screw's tip. Nothing above z 37.0 changes. 29.26 g (was 29.21). Checked: J20-J22, J25, JK-1 to JK-11, round trip.
- **The neck (brief 10.54 item 3; replaces the collar ring with two lobes of 10.14 item 3):** ONE plain round neck dia 70.4 (r
  35.2) from the crown up to the collar's top z 37.0, the same all round: R0.4 on the top edge, ONE R3.5 foot round into the crown
  (it reaches r 38.7, under the head's foot r 40). No lobe, no S-blend, no step and no groove (row JK-1: r 35.200 at 108 places,
  JK-2: only the cylinder and the two rounds). Hollowed for printing: the inner tube r 26.0-28.0 as before (bore dia 52.0, the
  wires' way), an outer wall 2.2 (r 33.0-35.2), and between them a trench **open at the top** (the head's base covers it), floor
  z 27.6 = 2.04 over the inside surface, R1.0 floor corners. No closed cavity (one shell).
- **Collar inserts (BP-70, 4 x M3 94459A130; R4_head.md rev B section 7, brief 10.31 item 6):** set from the collar's top (z 37.0)
  into blind holes dia 4.0 x 5.0 at (+-16.0, +-26.5), as before. Each hole sits in a solid round block (r 4.2 about its axis) that
  joins the inner tube and the outer wall from z 30.8 to the top: 2.2 of nylon round each hole, 1.20 under it; the trench runs on
  under each block. R0.5 where a block meets the walls and on its lower edge. The head's base is screwed into them from above.
- **The head's seat:** the base M-G01 rests on the collar's top face z 37.0 on the inner tube's top, the outer wall's top and the
  four blocks, all round (814 mm2 measured); the steel spacers M-S02 stand on the inserts' faces.
- **Finger room under the head:** the head's foot (r 40, underside z 36.5) stands 4.8 outside the neck; 9.66 high at r 38 and
  9.74 at r 40 (row JK-10). The fingers lift on the foot's ledge and the ribbed side, the same all round.
- **The raised skin patch of 10.42 item 1 is removed** (the neck's foot is now at r 35.2): outside the neck the top is the r3
  crown down to the foot round; skin 1.20-1.21 from r 38.7 to r 40.8 (over the relief), 1.50 beyond. Skin stress under 50 N at
  the head's top 0.7 / 5.9 / 11.3 MPa (est., the check's strip model, strips held at r 43 / 51 / 61), limit 12.
- **The index triangle is deleted** (brief 10.54 item 4). As committed before it was not engraved: its cutter stayed in the part as
  a second shell, a triangular prism 2.0 proud at 60 deg (the "triangle artifact"). The upper lid is set down at one angle only;
  LOCK and its arrow show the turn.
- **LOCK and arrow (L-5, G-3):** engraved 0.45 deep (1.05 of skin left), single-line letters with 0.8 strokes (the letter shapes
  of the cartridge cap's LOCK), 4.0 tall, 1.1 apart, at 270 deg on r 46: they read left to right from the cook's side with
  their tops towards the head; the arrow under the word points clockwise, the way the drum turns to lock. Fill them with a white
  paint marker if wanted (black on black is quiet).

### M-T02 hat (CNC turning (PCBWay) and milling, 6061-T6, black anodise Type II, NO bead blasting; order 2)
One file: seat cut for the motor's published height 13.5 (seat z 28.30, ceiling 1.95). Flange dia 51.8 -0.05/-0.10,
3 posts M3, **holes flat-bottomed 4.2 deep with 3.7 of full thread, 0.9 left to the flange underside** (G-7), lead slot, centre
relief dia 7, motor countersinks dia 4.4 on dia 12. Shim room for M2 washers as before. 10.5 g.

### M-FW03 hub cup (CNC (PCBWay), 6061-T6, **black** anodise; order 2)
Bore dia 1.50 H7, spigot dia 30.0 to z 23.2 (P-7), flange with 3 x M2 through, 2 countersinks from below. The dia 9 x 0.3 recess
now reaches the bore: no 0.01 tube (G-4); the H7 length is the 0.9 of floor under it. The 0.65 webs between the bore and the two
bell-screw holes are set by the motor (screw spacing 5.0, shaft 1.5) and stated on the drawing. Black so that nothing bright
shows through the exhaust seam (L-11). 5.8 g.

### M-FW05 wheel clamp ring (CNC (PCBWay), 6061-T6, **black** anodise; order 2)
Ring r 14.2-19.3 x 1.0 (bore dia 28.4, G-8: 0.8 inner land at the countersinks) with 3 solid pins dia 2.8 x 0.95 and 3
countersinks for M2 x 4 (P-7). The 0.3 outer land stays (the wheel's back plate begins at r 19.5) and is stated on the drawing.
Black (L-11). 1.4 g.

### M-FW02 fan wheel (MJF PA12 black, printed on its back plate; order 2)
11 backward-curved blades 1.2 thick, tip r 40.0 (trimmed: nothing past the OD), exit 8.5; each blade in two pieces on one camber
line, the lower one starting with its own round nose 0.2 outside the shroud lip's inner face and its foot 0.35 in the shroud
(G-9: no fin, knife edge, sliver or crack). Shroud lip trimmed R 2.70 (P-8): 1.30 to the bellmouth nominal, 0.30 at the worst
stack; eye 14.17 cm2. 9.4 g.

### Head, round r4 (30 November 2026; R4_head.md and R4_head_light_port.md rev B; brief 10.31, 10.35, 10.38, 10.40; package "head": `puck_head.py`, `params_r4_head.py` P["r4_head"], checks `r4_checks_head.py`)
The head reads as one black unit with no screw, nut or slit in sight. The hidden base M-G01 is screwed to the drum top's collar; fingers
lift on its foot. The cap M-G02 drops on in one position only and turns 12 deg counter-clockwise; four keys of the base hook into coned pockets
of the cap (overlap 1.15) and the latch bolt M-G09 snaps into the cap's slot (the hard stop both ways). To open it (only to change the pack),
push the 1.3 mm hex key (or an opened paper clip) into the dia 2.0 pinhole on the cook's left and turn the cap clockwise. All values measured
on the solids (`out/r4_checks_head.txt`); "(est.)" = estimate.

#### M-G01 head base (MJF PA12 (PCBWay) black; order 2: one spare for a spoiled insert, brief 10.35 item 7)
Foot dia 80 x 2.0 (z 36.5-38.5, R1.0 under its outer edge) with a capillary groove r 38.5-39.0 x 0.5 under the cap's wall: the lip outside it
is 1.0 (HG-5). Floor 1.5 with the dia 54 recess for the sponge disc, two kidney slots, four floor bosses on the collar with the M-S02 spacers,
pack ribs and stops. Rim wall 1.0 (z to 44.5, r 38.2; r 37.4 where a pad passes; open over the pack's end -33 to +33 deg, where a black skirt
r 37.2-38.2 to z 39.3 fills the shadow line: F13). Four keys (54.5, 131, 229, 305.5 deg; not symmetric: the cap goes on one way only) to
r 38.85, undersides a 20 deg cone on a 0.05 mm/deg helix, **R0.5 at their root**. Latch guide r 34.0-37.4, 168-192 deg: a pocket 5.3 wide
with R0.5 bottom corners, open at the top and the back; its back face is the bolt's outward stop (3.4 thick: HG-1); its outer face cut back
to r 36.9 where the key's tip passes when the cap is turned open (F2). Spring tongue printed with it: 1.2 x 8 x 20 free, 0.6 from the guide
(HG-6), rooted in the rim wall, 0.4 preload on the bolt (0.17 to 0.3 N, est.). Four posts dia 8 cut to r 37.4 with M2 insert holes 3.3 x 4.7
(0.82 of nylon at their flats: ruled 10.31 item 6). USB-C shroud: block solid back to its web (no sealed hollow: HG-2), a window that follows
the socket's stadium shell 0.15 off all round and 0.05 under the brow, cheeks, web and two fins up to z 50.85 (F3), band 0.75 (ruled) with a
revolved 0.3 lead-in under the brow (no fin: HG-3). **Four crush lands** (brief 10.44 item 2) on the stepped wall behind the cap's pads, each
1.0 x 0.40 proud (r 37.8: 0.10 into the pad's face), z 39.5-44.5, 30 deg lead-in: the pads ride on in the last 1.95 deg; side play 0.00 (HEAD-F9a-d). 12.8 g.

#### M-G09 latch bolt (new; MJF PA12 (PCBWay) black; order 2)
A plain block 5.0 wide x 9.5 high (z 40.4-49.9), r 33.0 to its tip r 39.0 (0.2 short of the slot's floor), 1.0 x 45 deg chamfer on the tip's
top edge (the cap's pad pushes it in when the cap is lowered), 0.3 x 45 on its bottom long edges, and a lug under its inner end (r 33.0-34.0,
to z 38.6) that stops on the guide's back face. Flanks 0.15 from the guide and from the cap's slot. Put in from above before the board; the
board keeps it in. 0.29 g.

#### M-G02 head cap (MJF PA12 (PCBWay) black; order 2)
One cup: plate 1.0 (z 53.6-54.6) with the button's conical hole (r 11.6 to 12.4), 45 deg x 2.2 chamfer with three window slots (+-35 deg at
0, 180, 270 deg; the back over the port stays dark), wall r 38.5-40.0 down to z 39.0 (an even 0.5 shadow line over the foot), four pads with
coned helical pockets (skin 0.8 outside: ruled 10.31 item 1; the lip's top relieved from r 37.55 to 38.10 so that the key's root round
clears it: bearing 0.75 x 8 = 6.0 mm2 a key; pocket corner R0.2, the most the key tip's 0.35 leaves), the latch pad with the bolt's slot
5.3 wide and **the dia 2.0 release pinhole** at its centre (z 45.15), USB-C opening 13.2 x 7.3 with strap notch and anchor recess, one
even ring of 113 **raised grip ribs** 0.25 x 0.7 every 3 deg (z 40-51; open only over the port, plain disc dia 4 round the pinhole; brief 10.44
item 3: dia 80.5 over the ribs; the grooves in patches are gone). The three snap lips of r3 under the plate are deleted (HG-4). 9.3 g.

#### M-G03 button (MJF TPU 88A, dyed black, ordered; brief 10.54 item 2, 10.56 item 1; order 3)
Sealed insert pressed into the cap's cone from above: face dia 12 at z 54.1 (0.5 under the top). **Stiff centre r 0-3.9, 0.55** thick (its
underside 53.55 is 0.15 over the switch: the face and the switch fix it; it covers the switch's 5.1 x 5.1 body). **Flexing membrane 0.6**,
free from r 3.9 to the skirt r 10.8 (6.9 wide; brief 10.56: 0.8 cannot clear part Q2 when pressed): under the face its top is the face
(underside 53.5); at the face's edge r 6.0 it steps up 0.35 (top 54.45, underside 53.85 from r 6.65; 0.6 through the step). Skirt 0.8
(r 10.8-11.6) with a **retaining bead 0.4 proud and 0.6 tall at its root** (z 53.0-53.6) under the plate hole's lower edge; no bead over
Q4, Q5, Q7 (20-62.5 and 226-258.5 deg: it would be 0.3), the skirt ends at z 53.3 there: 0.40 over the three transistors at home and
through the 12 deg turn with the cap (brief 10.58 item 2; the bead holds on 285 deg).
Click force about **2.9 N** (est.: membrane 3.3 N/mm, TPU 88A E 85 MPa, outer edge clamped, inner edge on a rigid centre, over 0.15 + 0.25 of
travel, plus the switch's 1.6 N; 1.9 N if the centre bends like the membrane; was 12 N; row HEAD-S5). Pressed 0.5, the centre and the
membrane clear every board part by 0.16 or more (Q2; row HEAD-S9). RTV108 film in the seat at final assembly. 0.42 g.

#### M-G06 light tray (SLS nylon 12, natural white, as sintered, ordered; brief 10.54 item 2; 1 + 1 spare)
On the board's top face: hoop r 34.5-35.3 (0.8 tall between the chambers), chamber walls and end walls (1.35 deg = 0.81 at r 34.5), a
**5.0 x 0.70 baffle** (r 36.70-37.40, brief 10.58 item 1: 0.30 inside the cap's pads as they slide down, 0.20 to the LED bodies, 0.51 to the
segments; the tray's one wall under 0.8) before each of the 18 white LEDs, floor strips 0.8, four
countersunk lugs for the M2 screws (unchanged), and **a perforated floor sheet 0.8** inside the light ring with a window 0.4 clear round each
of the 85 parts on the board's top face (row LP-21); the sheet in plan is opened by 0.8, so no web under 0.8 is left (row HEAD-FF6c). **112
pads dia 2.0** whose tops stand **0.30** under the cap's plate (was 0.20; the walls and baffles end at the same z 53.30): the cap's press stop.
Not changed, for the lead: the rim beside each countersink on the trim side (r 37.4) is about 0.46. 2.65 g.

#### M-G08 window segments (SLS nylon 12, natural white, as sintered, ordered; brief 10.54 item 2; 3 used + 3 spare)
Three identical plain bars in the cap's slots: the lit chamfer. Outer face 0.1 under the chamfer, inner face r 37.91 (0.81 wide or more
across). The crush ribs are deleted: no fit can hold over +-0.3 on both parts. Each bar is 0.35 short of each slot end (it never binds) and is
fixed with two dots of clear silicone adhesive from inside, which also fill the end gaps (lead to rule; row HEAD-S4). 0.08 g each.

#### M-G07 USB-C cover (MJF TPU 88A, dyed black, ordered; brief 10.54 item 2; order 3)
Stopper 0.05 a side inside the 13.2 x 7.3 opening (0.1 under flush), a **bead 0.6 proud** at both ends and along the bottom that snaps behind
the opening's outer lip into a counterbore of the cap (r 38.5-39.2; the lip stays 0.8), nail scallop 0.55 deep in its top edge (0.82 of TPU
behind it), tongue that fills the strap notch, **strap 0.8** and an anchor flange 8.4 x **0.64** in a recess 0.7 deep behind the wall (0.8 of
wall behind it; 0.8 cannot fit there). With +-0.15 a side on each part: the body from 0.25 squeezed to 0.35 clear, the bead overlaps the lip
by 0.35 or more (row HEAD-S6). Nothing inside r 38.5; drawn open it is one body. 0.17 g.

#### M-S02 head-floor spacer (CNC turning (PCBWay), SUS304, no finish; order 6, 4 used)
Dia 5.0 x 2.95 +-0.05, bore 3.2: in the floor bosses on the collar's inserts, so that the M3 clamp runs through steel. Unchanged.

#### M-G05 spreader plate (laser-cut (PCBWay) 5052, 0.5; order 2; drawing issue C)
A strip 34.8 wide of a dia 72.4 disc (r3: 73.6; the rim wall steps in to r 36.4 where the pads pass), corners R1.0, two end-stop notches,
cut back to x -30.5 for |y| < 9.0 where the bolt's guide stands. 3.0 g.

#### Not drawn, on purpose
The aluminium foil strips under the plate over the light chambers (cut by hand from the tape), the 0.2 edge breaks on the black lines, the
foil disc under the floor. The "SLIDE" arrow is deleted (10.38 item 4).

## Bought parts placed in the upper lid
Motor FlyFishRC Flash 2004 1800KV with its 3 leads into the fan board's push-in terminal (BP-50); the Jauch LP103450JH pack
with its two 70 mm wires into the head board's push-in terminal J2 (BP-52); one six-wire PicoBlade cable 100 mm (BP-54);
two 22 AWG supply wires 140 mm (BP-55); sponge seal ring and pilaster pads (BP-42); guard ring, head ring and floor washers
(BP-57); silicone sponge disc dia 53 x 0.8 (BP-56, replaces the aerogel: brief 10.16 item 1); thermal pad (BP-30); M3 screws, nuts and washers (BP-16, BP-18); in the head, four M2 x 6 flat heads 92125A052
through the tray and the board (BP-59) into M2 heat-set inserts 94459A120 in the base's posts (BP-71), all hidden under the cap.

## Boards (released STEP files placed by their outline notes in `boards.py`)
Head board M-E01 and fan board M-E02, not laid out again (brief 10.14 item 6).

**Round r4 (brief 10.20; `board_models.py`, `board_artwork.py`; table `proto/docs/r4/R4_board_models.md`).**
- What they are: bought assembled boards (the JLCPCB package, or the PCBWay option of `proto/pcb/PCBWAY_ORDER.md`; files in `proto/pcb/`; nothing in the fabrication files changes). In the model each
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
