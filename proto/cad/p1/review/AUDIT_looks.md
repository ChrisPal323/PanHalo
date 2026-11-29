# P1 appearance audit (looks), 29 November 2026

This is an audit only: **no model file was changed.** It records how the P1 model looks today, part by part, so that the
fix job (brief 10.14) can correct every fault in one pass. Each finding has an id (L-1, L-2, ...), its half (upper: drum,
neck, head, fan, boards; lower: glass, rim, hub, nut, cartridge, basket; assembly: export, names, colours), the place,
the picture that shows it and a fix that keeps the function.

**Model audited.** The modules as they stand after the review job (28 Nov, about 20:50), built with `assembly.build()`
(66 parts, all valid), and the exported `out/P1_assembly_r2.step` (28 Nov 20:27, 66 named parts, the same set).

**How the pictures were made.** 53 pictures in `review/audit_png/`, drawn with `renders_simple.draw` (flat shading,
orthographic, no ray tracing). Colours are the parts' true colours as ordered (black MJF nylon, black or clear
anodised aluminium, bright stainless, frosted polycarbonate). Silicone colours are shown red, as in the model; their real
colours are **unconfirmed** (finding L-9). Two pictures (A06, H10) use the colours and see-through settings of the
exported STEP instead, to show what the founder saw. The glass is drawn see-through. Every picture was looked at.

**Frame.** mm. z = 0 at the glass top at the hole edge; the pan rim seats at z -73.0; the head top is z 54.6.
Angles from +x, counter-clockwise seen from above; +y (90 deg) is the USB side; **the cook's side is 252 deg** (where the
model puts the LOCK arrow; this is a CAD convention, not a measured fact). r is the distance from the axis.

---

## 1. In plain words

The four things the founder named are all real, and the pictures show them clearly:

1. **Drum top M-T01, under the collar:** four nut bosses hang below the collar, are sliced flat where they meet the
   collar's edge, and have hex pockets open underneath with the nuts showing in them (N01, N02, N05, H03). Each pocket's
   outer corner is only 0.70 mm from the sliced face, under the 1.0 mm wall rule for MJF nylon.
2. **The head's top ring M-G02** is pale cream frosted polycarbonate on a black body, so the head reads as two parts
   (A01, H01). In the exported STEP it is white at 80 % opacity, so in a viewer it looks see-through and shows the
   green-coded board, its LEDs and purple screws underneath (A06, H10).
3. **The USB-C opening** is a square notch 13.7 mm wide cut straight up through the top of the head wall, with sharp
   corners; through it you see the socket set 2 mm back, the battery and red wires (H03, H04, H11).
4. **The rim** is a flat top ring held 8.5 mm above a wide flat brim on twelve round posts, with an open slot all the
   way round (A01, R01, R02, A07).

The audit found ten more faults of the same kind. The most visible:

- **The LOCK text on the drum top reads upside down from the cook's side** (D02, D03). The LOCK text on the cartridge
  cap is upside down too and mostly hidden under the clamp nut (U06, K05).
- **The exported STEP has wrong colours**: the black anodised hub, nut and cartridge cap come out pale grey; steel and
  clear-anodised parts come out black; every bought part, including the 16 screws you can see, is purple; the pleat
  pack is see-through blue; the black head board is green (A06, H10).
- **Red silicone shows through the glass** in a wide ring round the drum, in six dashes round the cartridge and in bands
  inside the rim, if those silicones really are red (U01, U03, R03).
- Edges: the head uses 45 deg chamfers and sharp edges, the drum uses round edges; the exhaust seam lips, the head's top
  edge, the button cap and the collar's lower edge have no edge break.

**What would most improve the look** without changing height, air path or assembly (section 3): make the head one
black puck with a glowing slit halo and a proper covered USB port; close the rim into one band; and make the colours
around the puck quiet (true colours in the STEP, no bright red or bright metal seen through the glass or the exhaust slot).

---

## 2. Findings

Severity: **blocker** = the founder named it or it makes the product look unfinished; **major** = clearly visible to
anyone; **minor** = visible on a close look or only in the files.

| Id | Half | Severity | Part | Fault, in one line | Pictures |
|---|---|---|---|---|---|
| L-1 | upper | blocker | M-T01 drum top (collar) | Four nut bosses sliced at the collar edge, hex pockets open below, nuts visible, 0.70 wall | N01 N02 N04 N05 H03 D01 |
| L-2 | upper | blocker | M-G02 top ring, M-G03 button cap, M-G01 shell, BP-59 screws | Pale (and in the STEP see-through) top ring; head reads as two parts; bright screws; uneven shadow lines | A01 A06 H01 H02 H07 H08 H09 H10 |
| L-3 | upper | blocker | M-G01 head shell (USB-C) | Square notch open to the top edge, sharp corners, interior and wires visible, socket 2 mm back | A03 H03 H04 H05 H11 |
| L-4 | lower | blocker | M-D02 seat ring, M-D05 top ring | Rim reads as a plate on twelve posts with an open slot all round | A01 A07 R01 R02 R05 R06 |
| L-5 | upper | major | M-T01 drum top (LOCK text) | LOCK text upside down from the cook's side; raised black on black is hard to read | D01 D02 D03 N03 |
| L-6 | lower | minor | M-C01 cartridge cap (LOCK text) | Engraved LOCK upside down for its viewer and mostly hidden under the nut's lip | K05 U05 U06 U07 |
| L-7 | assembly | major | `export.py`, out/P1_assembly_r2.step | Colours set by half, not by part: black parts grey, steel black, bought parts purple, pleat pack see-through | A06 H10 |
| L-8 | assembly | minor | `export.py` names | Index suffixes, two parts named "top-ring", internal group names | (STEP file) |
| L-9 | lower | major | G2, S4, G1, S2, S3 (silicones) | Red silicone seen through the glass round the puck and inside the rim; real colours unconfirmed | A01 U01 U03 K04 R03 F01 |
| L-10 | upper | minor | M-G01, M-G02, M-G03, M-T01, M-FW01 | Mixed edge language (chamfers on the head, rounds on the drum); several outer edges with no break | H01 H07 N01 D05 |
| L-11 | upper | minor | M-FW03 hub cup, M-FW05 clamp ring | Bright clear-anodised metal seen straight through the exhaust seam | D04 |
| L-12 | upper | minor | M-G03 button cap / M-G02 ring | The 0.6 gap round the button opens a line of sight into the head through the board's tab slots | H02 |
| L-13 | assembly | minor | `renders_simple.py` colours | Package renders show the black-mask head board green, bought parts purple, aerogel red | renders/P1_upper_exploded.png |
| L-14 | lower | minor | M-C01 cap, M-C02 nozzle ring, M-H02 nut (seen through the glass) | Busy band of ribs, ears, keys and pads round the puck under the glass | A07 U01 U02 K05 |

### L-1 (upper, blocker) Drum top M-T01: cut-off collar bosses and open nut pockets

- **Place.** Four bosses dia 9.0 centred at (+-16.0, +-26.5): r 30.96 at 58.9, 121.1, 238.9 and 301.1 deg. Each runs
  from z 32.5 up into the collar and is intersected with the collar's outer cylinder r 35.0, so a flat sliver 4.2 wide
  x 2.5 tall (z 32.5 to 35.0) stands flush with the collar edge and hangs below the collar's underside cone (cone z 33.0
  at r 28 to z 35.0 at r 35; the boss bottom is 1.35 below the cone at the boss centre).
- **Pockets.** Hex AF 5.8 x 2.9 deep, open downward at z 32.5; the M3 nut (BP-18 collar-nuts, z 32.8 to 35.2) sits 0.3
  inside and shows from below. The hex is drawn corner-outward at 60 / 120 deg, so its outer corner is at r 34.30: **0.70 mm
  of wall to the sliced face** at the boss bottom (MJF rule 1.0 minimum; R1 6.1).
- **Seen from** the finger gap under the head, from the side and from below (N01 side elevation, N05 low angle at 59
  deg, N02 collar alone from below, N04 section through the boss at x = 16, H03 the two bosses either side of the USB, D01).
- **Hidden and right:** the four dia 3.5 holes in the collar top are covered by the head floor (N03); the column-head nut
  slots at r 51.2 are inside the drum (N06).
- **Fix (keeps the clamp and the steel spacers M-S02).**
  1. Close the pockets at the bottom (floor 1.0) and let each nut go in through a **radial slot from the neck bore**
     (slot 5.9 wide across the nut's flats, z 33.0 to 35.6, open at the bore r 26.0, roof 1.4 or more under the collar top
     z 37.0). The nut slides outward to the screw axis; a 0.15 crush bump at the slot mouth stops it falling back. The slot
     faces into the neck and is covered by the fan board and the head once assembled. The nuts go in before the fan
     board (check the assembly page order; est.).
  2. Make each boss **whole and smooth**: no surface may be cut by the collar cylinder. Preferred: carry the collar's
     outer face down as **two smooth lobes**, one over each pair of bosses (about 50 to 130 deg and 230 to 310 deg),
     bottom flat at z 32.0 (1.0 floor under the nut slot), blended into the cone with R2 at the lobe ends and R0.5 on the lower edge, at least
     1.2 of wall round each pocket and slot. The grip sides (about 0 and 180 deg, also 162 and 342 deg) keep today's cone,
     so the finger room there does not change.
  3. Alternative for the cleanest ring: the same skirt all the way round. It costs finger height under the collar: today
     6.1 (r 28) to 8.2 (r 35) under the cone, about 5.2 with a full skirt at z 32.0 (calc from params). Under the head's
     overhang (r 35 to 40) the room stays 10.2 high either way.
  4. Do not use thread-forming screws into the bosses instead of nuts unless the head base is shown to stay well below the
     nylon's creep range (not known; est.).
- **Numbers for the fix job:** finger room today: 12.0 deep from the head edge (r 40) to the neck (r 28); 10.2 high under
  the head (r 35 to 40); 6.1 to 8.2 high under the collar cone (calc).

### L-2 (upper, blocker) The head's top: pale ring, two-part look, bright screws, uneven lines

- **Place.** Top ring M-G02 r 24.3 to 40.0, z 53.1 to 54.6, clear polycarbonate bead-blasted (frosted): reads pale cream
  on the black shell (A01, A03, H01, D01). In the STEP it is (0.95, 0.95, 0.95) at 80 % opacity: see-through, with the
  head board below it coded green (its real mask is black), its 18 LEDs and four purple M2 screws (A06, H10).
- **Lines.** Shell top to ring underside: 0.30 (z 52.8 to 53.1), a horizontal shadow line. Ring bore to button cap
  (dia 47.4): 0.60 radial, with the cap top 0.20 below the ring top (H02, H07, H09). Two different gap widths.
- **Screws.** Four M2 countersunk A2 screws (BP-59 top-ring-screws) at (+-24.7, +-24.7), r 34.93 at 45, 135, 225, 315
  deg, bright on the top face (H01, H08).
- **Edges.** Ring: 0.8 x 45 deg chamfer on the outer top edge only; inner top edge and outer bottom edge sharp. Shell:
  top outer edge (r 40.0, z 52.8) sharp; bottom outer edge 1.0 x 45 deg. Button cap: all edges sharp.
- **Fix: brief 10.14 ruling 1.** Facts the new cap must respect (from params and the board's outline note; boards do not change):
  - 18 LEDs on the board top at r 36.1, 0.8 tall (tops at z 52.7), in three groups of six at +-6, +-18, +-30 deg about
    0, 180 and 270 deg; none from 30 to 150 deg (the USB side). Pitch 12 deg = 7.56 mm of arc.
  - Room between the LED tops (52.7) and today's ring underside (53.1): 0.4. A hidden diffuser ring about 0.5 thick
    (est.) fits in a recess in the cap's underside over r 34 to 38.5, leaving 1.0 of nylon above it (MJF minimum wall).
  - Slits: one over each LED, centred on r 36.1, about 1.2 wide x 5 long along the circle (est.), so three arcs of six
    slits; the four screws at 45, 135, 225, 315 deg fall between the groups and can be part of the pattern.
  - Screws: black and countersunk flush (black-coated A2 or black-oxide steel; check availability; est.).
  - Shadow lines: one width for both (0.4, est.); button cap top flush with the cap or a deliberate 0.3 below.
  - Outer edge: R1.0 to R1.5 on the cap's outer top edge, R0.3 on the shell's top outer edge, so shell and cap read as
    one puck. Height 54.6, diameter 80.0 and the button travel stay.

### L-3 (upper, blocker) USB-C opening

- **Place.** Shell M-G01 at 90 deg: a box cut 13.7 wide (planes x = +-6.85, not radial) from z 45.2 up through the shell
  top z 52.8, into the 0.3 gap under the ring: a three-sided notch, square corners, no edge break (A03, H03, H04).
- **Behind it.** Socket J4 (USB4105-GF-A) under the board: x +-4.47, y 30.6 to 37.95, z 47.6 to 50.9 (centre z 49.25),
  mouth at y 38.0, which is 1.75 to 2.0 behind the shell's outer face (r 40.0) (H05, H11). Through the notch: the pack
  (blue), the red supply and pack wires, a post (H03, H04).
- **Constraint for the fix.** A plug's overmould must enter about 2 mm to seat. A stadium big enough for a typical plug
  body (about 12.4 x 6.5; unconfirmed, plugs vary) centred at z 49.25 reaches z 52.5, only 0.3 under the shell top: it
  cannot be closed inside the shell with a printable wall. So either (a) the new cap carries a short tongue down at 90
  deg that forms the stadium's top arc, with the shadow line crossing the stadium at its widest point, or (b) the shell
  rises locally (a tab about 20 wide up to the cap top) and the cap has the matching notch, so the whole stadium is in
  one part. Option (b) keeps the opening in one material and one finish; option (a) keeps the cap's outline round.
- **Also:** a printed inner surround (tunnel) from the opening to the socket face, 0.3 clear round the socket body, so
  only black shows inside; the opening's outer edge R0.5. The cover (ruling 2): TPU or silicone plug flush with the
  wall, tethered by a strap anchored inside the shell (for example a mushroom pin through a 2.5 hole below the opening;
  est.), a 0.5 fingernail lip on its lower edge; FDM TPU at home or ordered.

### L-4 (lower, blocker) Rim: plate on twelve posts

- **Place.** Top ring M-D05 r 139.0 to 152.0, z -61.32 to -59.32. Under its outer 6.5 (r 145.5 to 152.0) an open slot
  8.48 tall runs all the way round down to the web top (z -69.8); in it stand 12 bosses dia 6.5 on r 148 (r 144.75 to
  151.25) at 15 + 30k deg, with the gland wall's outer face (r 145.5) behind them. The web continues 12.5 beyond the top
  ring as a flat brim (r 152.0 to 164.5) with S1 under it (A01, A07, R01, R02, R05, R06).
- **Fix: brief 10.14 ruling 4.** An outer wall on the seat ring, r 150.8 to 152.0 (1.2 thick), from the web up to the same
  hard-stop height as the gland wall (z -61.32, 8.48 +-0.05 above the web top, cut in the same set-up), the bosses merged
  into it. The top ring then sits flush on it and the rim reads as one band 10.5 tall. Mass: +26 g for 1.2 thick, +33 g for 1.5
  (6061 at 2.70 g/cm3; calc) - within the 40 g allowed.
  - Edges: 0.3 x 45 deg on the top ring's outer lower edge and on the wall's outer top edge, so the joint is an even
    fine V-line; R1.0 fillet where the wall meets the brim (the soft root); brim edge 0.3 as now.
  - **Drain:** the space between the gland wall and the new outer wall becomes a closed annulus (r 145.5 to 150.8). Give
    it three small drain notches (about 2 wide x 1 high, est.) at the foot of the outer wall, between bosses, so washing
    water cannot stay inside.
  - Unchanged: glass seat, gland (wall inner face dia 288.6), top-ring bore 278.0, screws, pan range, every tolerance.
- **Right as it is:** the 12 rim screws (ISO 10642) at an even 30 deg pitch, heads 0.1 proud to 0.5 under flush,
  stainless on clear anodised aluminium (R05, R07); the underside: S1 covers the web, lips even (R04, A05).

### L-5 (upper, major) LOCK text on the drum top upside down

- **Place.** M-T01 skin at r 46, 252 deg, z about 26.8, raised 0.3, letters 3.0 tall, with an arrow on r 51 from 244 to
  260 deg (head at 244, pointing clockwise).
- **Fault.** `puck_top._lock_arrow` turns the text by a + 90 + 180 = 162 deg, which points the letter tops outward, toward
  the cook. From the cook's side it reads upside down (D02, D03 plan view with "up" away from the cook, N03, D01).
  Raised black on black only reads in glancing light.
- **Fix.** Turn the text 180 deg about its own centre (letter tops toward the axis); keep the arrow. Make it engraved 0.3
  deep, as ruling 3 says, bold, 3.5 to 4 tall (est.), so it reads by shadow; check it stays clear of the R5 neck fillet.

### L-6 (lower, minor) LOCK text on the cartridge cap upside down and hidden

- **Place.** M-C01 slot floor at r 56.5 to 59.5, 180 deg (z about -15.5), engraved 0.3, with an arrow at r about 54.
- **Fault.** `lid_cartridge.lock_text_tool` builds the text with its top pointing outward (the comment says "top towards
  the axis"; it is not), then turns it to 180 deg: from that side it reads upside down (U06, U07 plan with "up" toward the
  axis). The text and arrow lie under the clamp nut's lip (r 62.0), so through the glass only the tops of the letters show
  at a low angle (U05, K05).
- **Fix.** Either delete text and arrow (brief 10.12 item 2: the three sight lines show "locked"), or turn the text 180 deg
  and move it out to r 64 to 67 beside the 180 deg line (clear of the nut r 62 and the drum r 61.5; est. room).

### L-7 (assembly, major) STEP colours

`export.py color_of` colours by half (lid pale grey, puck near-black, board green), by three material words ("glass",
"silicone", "polycarbonate") and makes every bought part purple. Wrong for:

| Part | True colour (as ordered) | In the STEP |
|---|---|---|
| M-H01 hub, M-H02 nut, M-C01 cap | black anodised | pale grey (0.78, 0.80, 0.84) |
| M-C02 nozzle ring | black POM-C | pale grey |
| M-FW03 hub cup, M-FW05 clamp ring | clear anodised (bright) | near-black |
| M-S01, M-S02 sleeves and spacers, M-F01 guard | bright stainless | near-black |
| M-G05 spreader plate | bright aluminium | near-black |
| M-G02 top ring | frosted polycarbonate, opaque-looking (to be replaced by black nylon, L-2) | white at 80 % opacity: see-through |
| BP-05 pleat pack | white filter media | glass blue at 35 % opacity ("glass-fibre" matched "glass") |
| BP-17 rim screws, BP-59 screws and nuts, BP-16, BP-18 | stainless | purple (0.55, 0.35, 0.75) |
| BP-28 mesh sleeve | stainless mesh | purple |
| BP-06 carbon, BP-50 motor, BP-52 pack, BP-54 cables, BP-30 pad, BP-56 aerogel | black, dark grey, pack colour, white, grey, white | purple |
| M-E01 head board | black solder mask | green |
| silicones (S1 to S5, G1 to G8, BP-42, BP-57) | per grade, mostly unconfirmed (L-9) | all one red |

**Fix.** A per-part colour table (part number and finish), opaque for every part except the glass M-D01. Only the glass
is see-through (ruling 5). Use the same table in `renders_simple.py` (L-13).

### L-8 (assembly, minor) STEP names

Parts are named `<pn>_<name>_<index>` (for example `M-T01_drum-top_32`): the running index is noise. Two different
parts are both "top-ring" (M-D05 on the rim, M-G02 on the head). The groups are `half_lid`, `half_puck`, `half_board`
(internal words). `BP-50(lid)` (the lock screw) and `BP-50` (the motor) share a number. **Fix.** Names such as
`M-T01 drum top`, `M-D05 rim top ring`, `M-G02 head cap`; groups `lower lid`, `upper lid`, `boards`; a new file name
for the corrected assembly (for example `P1_assembly_r3.step`).

### L-9 (lower, major) Red silicone seen through the glass

- **Place.** G2 nut gasket (r 46.3 to 62.0, z -9.2 to -3.2, on the nut's cone under the glass) shows as a wide red ring
  right round the drum in every view from above (A01, U01, U03, U05). The six S4 pads on the cap ledge (r about 73)
  show as red dashes (U01, K04). G1 shows as a red line under the drum's foot (F01, F02). S2 and S3 show as red bands
  inside the rim (A01, R03).
- **Colours are unconfirmed.** S2 and G1 are cut from Zoro BULK-RS-S60CLRFDA (the "CLR" suggests clear; unconfirmed);
  S5 is a red cord (stated); the 0.8 sheet BP-45 (G2, G6, G7, G8) has a red Zoro listing (R9 item 7); S1, S3 and the
  2 x 3 tube (S4, S7) are not stated.
- **Fix.** Decide each silicone's colour from its listing and model it true. Where a silicone is seen through the glass
  (G2, S4, G1, S2, S3), prefer a clear or black grade at the same temperature rating if one is listed (check; unconfirmed),
  or accept red as a deliberate accent. Nothing here changes a size.

### L-10 (upper, minor) Edge language and unbroken outer edges

- **Place.** Head: 45 deg chamfers (shell bottom 1.0, ring top 0.8) and sharp edges (shell top outer edge r 40.0 z 52.8;
  ring inner edge; button cap). Collar: R0.4 on the top edge, its lower edge (r 35.0, z 35.0) sharp. Drum: R4 top
  edge, R5 neck fillet, R0.25 foot; the two exhaust seam lips are sharp 60 deg edges (lower drum r 61.5 z 18.45; drum top
  r 61.47 z 22.98), and a hand turning the puck to lock the bayonet may hold the drum right there (H01, H07, N01, D05, A07).
- **Fix.** One language, rounds: head bottom outer edge R1.5 instead of the 1.0 chamfer (height unchanged), cap outer
  top edge R1.0 to 1.5 (L-2), R0.3 on the shell top edge and the button cap, R0.5 on the collar's lower edge, R0.3 on both
  seam lips (MJF prints about 0.3 to 0.5 there anyway [R1 6.1]; the change to the 3.92 seam is far under 2 %; est.).

### L-11 (upper, minor) Bright metal through the exhaust seam

Looking level into the exhaust seam you see across the volute to the clear-anodised hub cup M-FW03 (r 15, z 14.8) and
clamp ring M-FW05 (D04: the light patch under the seam; identified by tracing that pixel's line of sight). **Fix.** Black
anodise M-FW03 and M-FW05 (same Type II thickness, no fit change; est.), so the seam reads as an even dark line.

### L-12 (upper, minor) Line of sight into the head round the button

The 0.6 gap round the button cap lines up with the board's three cap-tab slots (3.4 wide, r 23.1 to 26.5, at 90, 210
and 330 deg); from above you can see into the head (H02: specks of the pack and the fan board). **Fix.** With the new cap
(L-2): a narrower shadow line (0.4, est.) and a 1.0 skirt on the cap's bore edge or the button's rim that overlaps the
gap, keeping the tabs' 0.5 free travel.

### L-13 (assembly, minor) Package renders use wrong colours

`renders_simple.colour` makes every PCB green (the head board's mask is black), every bought part without a known
material purple (the pack, the motor) and aerogel red. `renders/P1_upper_exploded.png` shows a green head board and a
purple pack and motor. **Fix.** Use the per-part colour table of L-7.

### L-14 (lower, minor) Busy band under the glass round the puck

Through the clear glass, right outside the drum, you see the nozzle ring's 12 ribs, the cap's ears and keys, the pads
and the nut's lip as a busy band (A07, U01, U02, K05). It is the working machine and not a fault of any part, but it is
the busiest area of the product. **Fix (optional).** Colours first (L-9: no bright red). If more is wanted: a black
ceramic print band on the glass's outer face from the hole edge to about r 80, with three clear windows at the sight
lines (60, 180, 300 deg, r 62 to 68) so the lock can still be checked. Whether the lid factory prints on a 3 mm dome is
**unconfirmed**; it would be an RFQ option, not part of the first order.

---

## 3. The whole: proportion and line

Side elevation from the cook's side (A07), views from four sides (A01 to A04), from below (A05).

- **Rim:** a wide thin band (top ring dia 304, brim dia 329, 13.7 tall with S1). The width is right for a pan lid; the
  open slot with posts makes it look like scaffolding instead of a band (L-4).
- **Glass:** a clean dome rising about 66 to the hole; the only see-through part, as it should be.
- **Puck:** drum dia 123 x 27 tall, waist dia 56 (neck) to 70 (collar) x 10, head dia 80 x 17.6. The puck is 40 % of
  the rim's top-ring diameter, which balances well. But it reads as **three stacked pieces**: the drum, a deep pinched
  waist, and a smaller head with a pale top. The drum's dark exhaust seam (3.9 wide at z 18.5 to 23) is the strongest
  line on the puck and splits the drum into an 18 tall band and a thin crowned plate with a rounded R4 edge, while the
  head is a straight-walled cylinder with chamfers. Two languages meet at the waist, where the cut-off bosses sit (L-1).
- **Glass to puck:** the drum's skirt meets the dome with a dark gap from 0.3 at the hole edge to about 5 at the skirt edge
  (calc). This is the fresh-air intake for the air-wash and is even all round; it reads as a shadow line and is right.

**The three things that would most improve the look** (none changes the height of 127.6, the air path or the assembly):

1. **The head as one black puck** (L-2, L-3, L-12): opaque black cap with the slit halo, one even shadow line, rounded
   outer edge matching the drum's round edges (L-10), black flush screws, a stadium USB port with a flush tethered cover.
   The head is where the eye goes first and where the hand goes.
2. **The rim as one band** (L-4): an outer wall flush with the top ring, fine V joint, soft root to the brim. The rim is
   the largest visible part (dia 329); closing it turns scaffolding into a finished edge.
3. **Quiet colours round the puck** (L-7, L-9, L-11, L-13): true colours in the STEP and the renders; no bright red
   silicone or bright aluminium seen through the glass or the exhaust seam. Then the product reads as black puck, clear
   glass, satin rim, with nothing loud in between. With the collar cleaned up (L-1), the waist becomes a calm shadow
   instead of a cluttered gap.

---

## 4. Checked and right

- Glass M-D01 is the only see-through part; its hole edge is covered by the drum (A01 to A04).
- Lower drum and drum top are flush at the outside (r 61.50 and 61.47); the exhaust seam is even all round, nothing
  crosses it (A07, D04, D05).
- Drum foot gap: the fresh-air intake (architecture r2: "fresh air enters at the foot of the drum"); even all round (F01, F02).
- Column heads, their nut slots and nuts, the hat key and crush ribs, pilasters and pads: all inside the drum, hidden
  once assembled (N06, H07).
- Collar top holes and head floor bosses: covered by the head (N03). Head posts and their M2 nut slots: inside the head (H07).
- Head shell and top ring are flush at the outside (both r 40.0) (H01, H09).
- Basket from below: 116 radial slots evenly spaced, plain dish, clean (K01, A05); the cartridge's outside is even (K02).
- Rim screws: even pitch, flush within the stated band; underside covered by S1, lips even (R04, R05, R07).
- Hub lugs and drum hooks show only with the puck lifted off, as a bayonet must (U02, K02, U04); the button-head column
  screws under the drum show only then too (F03).
- No text is mirrored; the only texts are the two LOCKs (L-5, L-6).
- The STEP holds the same 66 parts as the model, every one named. The head top is at z 54.6 in the model; nothing in this
  audit raises it.

---

## 5. Pictures (review/audit_png/)

| File | What |
|---|---|
| A01_lid_front_cook_side.png | whole lid from the cook's side (252 deg), elev 18 |
| A02_lid_right.png, A03_lid_back_usb_side.png, A04_lid_left.png | whole lid from 342, 72 (USB side) and 162 deg |
| A05_lid_below.png | whole lid from below, lit from below |
| A06_lid_STEP_colours.png | whole lid in the exported STEP's colours and see-through settings |
| A07_lid_side_elev0.png | side elevation: proportion and line |
| H01, H02 | head top from the cook's side and in plan |
| H03, H04, H05, H11 | USB-C: side, close-up, section x = 0, plan section at the socket centre |
| H06 | finger gap from below |
| H07 | section y = 0 through head, neck and drum |
| H08, H09 | top-ring screw; lines between shell, ring and button cap |
| H10 | head in the STEP's colours (see-through ring, green board, purple screws) |
| N01, N02, N03, N04, N05 | collar: side, underside cut-away, top with the head off, section through a boss, boss at a low angle |
| N06, N07 | drum top alone from below |
| D01, D02, D03 | puck from the cook's side; LOCK text close-up and in plan |
| D04, D05, D06 | exhaust seam outside and in section; drum top edge |
| F01, F02, F03 | drum foot outside and in section; underside of the puck through the glass hole |
| R01 to R07 | rim outside, side elevation at a boss, inside through the glass, underside, sections at and between bosses, screw |
| U01 to U04 | hub, nut and cap through the glass, with the puck on and off |
| U05, U06, U07 | cartridge cap LOCK text: through the glass, cap alone, cap in plan |
| K01 to K05 | cartridge and basket from below, from below the side, section of the whole lid, basket close-up, cap edge through the glass |

`review/audit_looks_views.py` re-makes every picture from the model as it then stands, with the same angles, zooms
and sections (parts are picked by part number, not by position in the list), for example
`python3 review/audit_looks_views.py --out review/audit_png_after` after the fix job, to compare before and after. Views
from below are lit from below. It changes no model file and needs about 1 minute to build plus 5 to 10 minutes to draw all
views on this machine.
