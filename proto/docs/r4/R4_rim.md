# P1 round r4: the rim with its twelve screws hidden (design definition)

Design definition for the model engineer and the reviewer. **30 November 2026.** Nothing here has been built or quoted.

- It details one ruling: `PROTO_BRIEF.md` **10.18 item 2** (the twelve rim screws come from below into bosses of the top ring; heads flush under the bonded pan silicone). It keeps everything brief 10.9 and 10.14 item 4 closed for the rim.
- Frame as the lower-lid definition (`proto/docs/P1_r2_lid_group.md`): r from the lid's axis, z up, mm. **z = 0 is the glass's outer surface at r 46.0.** The pans sit on the seat plane z -73.0. Angles counter-clockwise from +x seen from above. "Clockwise" always means seen from above with the lid the right way up.
- Every number below is recomputed by `python3 proto/docs/r4/lid/rim_r4_check.py` (about 2 minutes). It builds the r4 seat ring, top ring and the bought screw as solids on the r3 model's own profiles (the model modules are imported, not changed) and prints 45 rows: **38 ok, 0 failed, 7 for information**. Results: `lid/rim_r4_numbers.json`. Pictures: `lid/rim_r4_sections.png` (looked at; described in section 2).
- Tags: **(est.)** an estimate; **UNCONFIRMED** nobody has checked it; [R13] `proto/research/R13_fasteners_inserts.md`; [R1], [R9] the JLC research; [lid x] the lower-lid definition, section x.

---

## In plain words

**What this is.** The rim is the metal band round the glass that sits on the pan. In r3 you could see twelve screw heads in its top face. This file moves them underneath, where the red pan silicone covers them.

**What you need to know.**

1. **The screws go in from below.** Twelve stainless M3 x 8 mm flat-head screws (McMaster-Carr 92125A128, one pack of 100). Their heads sit in countersinks in the underside of the seat ring, 0.2 mm under the surface. The pan silicone S1 is bonded on afterwards and covers them. From above, from the side and from below you see no fastener.
2. **The top ring gets twelve small bosses underneath.** Each is 4.8 mm across and 7.0 mm long and has a blind M3 thread. They hang into the hidden channel between the seat ring's two walls. The top ring's upper face has no hole at all.
3. **The seat ring changes only inside that hidden channel.** At each screw the channel's floor is raised by 1.25 mm (a "pad"), so there is 2.45 mm of metal for the countersink. Beside each pad a small full-height web is left standing (a "stop web").
4. **You cannot put the top ring on wrong.** Lay it on, turn it clockwise until it stops (30 degrees at most): the twelve threads are then over the twelve holes.
5. **The clamp is still metal on metal.** The top ring rests on both walls and on the twelve webs, exactly as in r3. The bosses never touch the pads (0.23 mm of air; 0.18 at the least).
6. **Nothing that holds the glass changed.** The web, the two lips, the wall the tube leans on, the wall height (8.48 mm), the top ring's opening (278.0 mm), its thickness, the gaskets, the tube and the pan range are the same solids as in r3. The script compares them: 0.000 mm3 of difference.
7. **The rim is about 1 g lighter than r3** (limit: no more than 15 g heavier).
8. **The price of hiding the screws:** the pan silicone must be bonded **after** the rim is closed, and to open the rim later you peel that silicone off and bond a new ring (the bought sheet gives four rings). So the rim is closed only after a dry trial fit, and S1 can be laid in loose for the first cold checks.

**What is not confirmed.** The McMaster page of the screw was not opened from this machine [R13]. JLCCNC has not been asked about the blind threads (6.5 mm of full thread in a hole 7.3 mm deep) or about threads after anodising. See section 10.

---

## 1. What changes and what does not

| Item | r3 (as modelled) | r4 | Why |
|---|---|---|---|
| Screw | 12 x M3 x 10 countersunk ISO 10642 A2, from above, heads in the top ring | **12 x M3 x 0.5 x 8 flat head, hex 2.0, 18-8 stainless, McMaster 92125A128, from below**, heads in the seat ring's underside | Brief 10.18 items 2 and 4 |
| Screw circle | dia 296.00 (r 148.00) | **dia 296.30 (r 148.15)**, still at 15 + 30k deg | The middle of the channel between the walls (r 145.5 to 150.8): the boss then has the same 0.25 mm of room on both sides |
| Thread | M3-6H tapped right through the seat ring (web and band) | **M3-6H blind in twelve bosses of the top ring** | The top face stays unbroken |
| Countersink | In the top ring's top face, 90 deg to dia 6.5 | **In the seat ring's underside (z -71.0): 90 deg to dia 6.8 +0.1 / 0**, through hole dia 3.4 | Heads hidden under S1 and never proud |
| Metal under the head | 2.0 (the top ring) | **2.45: web 1.2 + pad 1.25**, only inside the channel | A 1.2 mm web cannot take an M3 countersink (the cone alone is 1.7 deep) |
| Web between two pockets | 6.5 wide at mid-channel, full height, carries the thread | **Stop web 2.5 wide at mid-channel, full height**, on the clockwise side of each boss | It no longer carries a thread. It ties the two walls, carries the top ring, and stops the ring where the holes line up |
| Top ring M-D05 | Flat ring with 12 countersunk holes | **Flat ring with an unbroken top face and 12 bosses dia 4.8 x 7.0 underneath** | Brief 10.18 item 2 |
| Hard stop of the clamp | Tops of the gland wall, the 12 webs and the outer wall, z -61.32, 8.48 +-0.05 above the web | **The same faces, the same height** | "The clamp still closes metal on metal" |
| Pan silicone S1 | Bonded to the bare seat ring first (step 2) | **Bonded last, over the screw heads**, with the lid upside down | The heads are under it |

**Unchanged, checked solid against solid (script section B):** the web (1.2 thick, r 123.0 to 164.5, one plane, top z -69.8); both edge lips and the recess for S1; the gland wall (r 144.3 to 145.5, inner face dia 288.6 +-0.1, Ra 1.6) and its height; the outer wall (r 150.8 to 152.0), its outside dia 304.00 +-0.05, the R2.0 root, the 0.3 x 45 joint V, the brim edge radii; the twelve breather slots (3.0 x 0.3 at 0 + 30k deg); the top ring's bore dia 278.0 +0.2 / 0 with its R0.5 lower edge, its thickness 2.0, its outside and edges; S1, S2, the edge tube S3 and its gland; the glass's clearances (top ring to glass 2.05 mm on the solids, as r3). The pan band (r 125 to 162 on S1) and the seat plane are untouched: **the pan range 10 to 12.5 in does not change.** The height does not change (the top ring's top face stays at z -59.32).

---

## 2. The section, in numbers

Stack at a screw, from the seat plane up (nominal, 3.0 mm glass):

| z | What |
|---|---|
| -73.00 to -71.00 | Pan silicone S1 (2.0), bonded in the recess, over the heads |
| -71.00 | Seat ring's underside (the recess floor). Countersink mouth dia 6.8 |
| -70.80 | Top of the screw's head (0.20 under the surface; 0.04 to 0.50 over every head and tolerance) |
| -71.00 to -69.30 | Countersink cone, 90 deg, dia 6.8 down to dia 3.4 (1.70 deep) |
| -69.30 to -68.55 | Plain hole dia 3.4 in the pad (0.75 long) |
| -69.80 | Web top = floor of the lightening pockets |
| -68.55 | **Pad top** (1.25 above the web top) |
| -68.55 to -68.32 | **Air between pad and boss: 0.23** (0.18 to 0.48 with the tolerances) |
| -68.32 | **Boss end** (7.00 below the top ring's underside) |
| -68.32 to -61.82 | Full M3-6H thread in the boss (6.5 at least; lead-in 0.4 x 45 at the mouth) |
| -62.80 | Screw tip (8.0 long from the head's top). Thread engaged 4.6 mm (4.0 at the least) |
| -61.02 | End of the tap drill's full diameter (7.3 from the boss end, at most); its point ends at z -60.27 |
| -61.32 | **Hard stop: wall tops = web tops = top ring's underside** (8.48 +-0.05 above the web top) |
| -59.32 | Top ring's top face: unbroken. 0.95 of solid metal over the drill's point, 1.70 over its full diameter |

Across the channel at a screw (radii): gland wall r 144.3 to 145.5; boss r 145.75 to 150.55 (dia 4.8 on r 148.15); outer wall r 150.8 to 152.0. **0.25 mm between the boss and each wall.**

Along the channel at a screw (mm along the circle r 148.15, measured from the screw's axis; + is counter-clockwise):

| From | To | What |
|---|---|---|
| -5.15 | -2.65 | **Stop web**, 2.5 thick at mid-channel, full height (it widens towards both walls, because both its faces are a cutter's round ends R2.65) |
| -2.65 | +4.00 | **Bay**: the channel at full width with its floor on the **pad** (z -68.55). Its clockwise end is a round end R2.65 centred on the screw's axis: the boss (R2.4) can go 0.25 past the axis and then meets it |
| +4.00 | +72.42 | **Lightening pocket**, floor z -69.8, round ends R2.65 (centres at +6.65 and at -7.80 from the next screw: 2.572 deg after one screw, 3.017 deg before the next). Length between end centres 63.12 mm. The breather slot is at its middle |

The picture `lid/rim_r4_sections.png` shows four cuts through the solids: (1) through a screw: the boss hangs between the two walls, the screw comes up through pad and web, S1 lies under the head; (2) through a pocket: the r3 section, unchanged; (3) developed along the screw circle, seen from outside: stop web on the left of the boss, pad under it, pocket floors left and right; (4) a plan cut at z -65: the round boss in the round end of the bay, 0.25 from both walls and from the stop.

---

## 3. The parts

General for both rings (as r3, [lid 2.1], [R9]): JLCCNC machining, aluminium **6061-T651 plate**; a 2D drawing goes with the STEP; tapped holes are modelled at tap-drill size; sizes without a tolerance ISO 2768-m; break outside edges 0.2 to 0.3; **"Anodise only (Type II), NO bead blasting. Colour: clear. Coating 8 to 15 um."**

### 3.1 Seat ring M-D02 (changed)

Section through the band, unchanged from r3 (corner points r, z in order): (123.0, -72.0), (124.2, -72.0), (124.2, -71.0), (163.3, -71.0), (163.3, -72.0), (164.5, -72.0) R0.7, (164.5, -69.8) R1.0, (152.0, -69.8) root R2.0, (152.0, -61.62), (151.7, -61.32), (144.3, -61.32), (144.3, -69.8), (123.0, -69.8). Inside corners of the section under the gaskets R0.2, as r3.

| Feature | Dimension | Tolerance, reason |
|---|---|---|
| Channel between the walls | r 145.5 to 150.8 (5.30 wide), mid circle r 148.15 | 5.30 +-0.10. As r3 |
| **12 screw holes** | **dia 3.4** through the pad and web, on **dia 296.30** at 15 + 30k deg | dia +0.1 / 0. Drilled from above **in the same set-up as the bays** (position to the bay's round end within 0.1) |
| **12 countersinks** | From the underside (z -71.0): **90 deg, dia 6.8 at the face**, down to the dia 3.4 hole | **dia 6.8 +0.1 / 0**; angle 90 +-1 deg; concentric with its hole within 0.1. Sized so that no head can stand proud (section 4.1) |
| **12 pads** | Floor of the channel raised to **z -68.55 (1.25 above the web top)** from the stop web to 4.0 mm past the screw's axis; floor radius R0.5 as the pockets | **1.25 0 / -0.10** above the web top: it may only be lower, so the boss can never land on it |
| **12 stop webs** | Full height, **2.5 thick at mid-channel**, between the pocket's round end and the bay's round end; top in the plane of the wall tops | 2.5 +-0.2. The bay's round end is centred on the screw's axis within 0.1 |
| 12 lightening pockets | 5.3 wide, floor z -69.8, round ends R2.65, floor R0.5, top edge break 0.2; from 6.65 mm after one screw's axis to 7.80 mm before the next (end centres) | As r3 except the two end positions. Depth 8.48 = 1.6 x the width (rule: 4 x at most) |
| Hard stop | Tops of the gland wall, the 12 stop webs and the outer wall in one plane, **8.48 +-0.05 above the web top** | Unchanged; one facing cut |
| Thread | **None** | The seat ring has no tapped hole any more |
| Flatness | Underside flat within 0.3 **restrained**: pressed on a flat plate by 12 loads of 10 N on the stop webs (ISO 10579-NR); free state not specified | As r3, with "webs" for "bosses" |

- **Walls round the new features (script section E):** countersink (at dia 6.9) to the nearest pocket 1.44 mm; to the gland's floor corner under S2 and the tube 1.13 mm; to the brim's top outside the band 2.68 mm; rule 0.8 [R1 6.3]. No wall under 0.8.
- **Machine access:** set-up 1 from above (web top, both walls, bays with pads, pockets, the 12 dia 3.4 holes, breather slots, contours); set-up 2 from below (the 1.0 deep recess between the lips and the 12 countersinks). No undercut. Cutter in the channel: dia 5 or smaller, 8.48 deep. Stock 340 x 340 x 12, as r3.
- **Material, finish:** 6061-T651 plate, clear anodise Type II, NO bead blasting. Rack marks in the recess only.
- **Mass: 185.0 g** (r3: 189.2 g).
- **Held by:** the twelve screws to the top ring; S1 bonded underneath.

### 3.2 Top ring M-D05 (changed)

Section of the plate, unchanged from r3 (r, z): (139.0, -61.32) R0.5, (151.7, -61.32), (152.0, -61.02), (152.0, -59.32) R0.3, (139.6, -59.32), (139.0, -59.92). Bore dia 278.0 +0.2 / 0, outside dia 304.00 +-0.05, thickness 2.00.

| Feature | Dimension | Tolerance, reason |
|---|---|---|
| **Top face** | **Unbroken: no hole, no mark** | The seen face. "Cosmetic face: no witness of the holes below" |
| **12 bosses** | On the underside, **dia 4.80, 7.00 long** (end at z -68.32), on **dia 296.30** at 15 + 30k deg; end chamfer 0.3 x 45; **root radius R0.2 at most** | dia **0 / -0.10**; length **0 / -0.10** (it may only be shorter); circle +-0.10; each boss within 0.05 of its place. Root R0.2 at most, because a larger radius would ride on the walls' top edges |
| **12 blind threads** | **M3-6H** from the boss ends: **full thread 6.5 deep at least**; tap drill dia 2.5 to **7.3 deep at most** (full diameter), drill point allowed beyond; lead-in 0.4 x 45 | "To gauge after anodising: plug the threads or re-tap." Solid metal over the drill point 0.9 at least |
| Underside round the bosses | Flat, z -61.32: it rests on the wall and web tops | Flat within 0.5 in the free state, as r3 (the twelve screws pull it flat: 2.0 thick) |
| Bore, edges, outside | As r3 | As r3 |

- **Boss wall:** 0.90 mm round the thread's major diameter, 1.15 round the modelled tap drill (rule 0.8).
- **Machine access:** from plate **320 x 320 x 10**. Set-up 1, underside up: face, leave the 12 bosses standing (7.0 of material comes off round them), drill and tap the 12 blind holes, lower edges. Set-up 2, top up: face to 2.00, upper edges. No undercut.
- **Material, finish:** 6061-T651 plate, clear anodise Type II, NO bead blasting. Rack marks on the bosses or the bore only.
- **Mass: 66.3 g** (r3: 62.3 g).
- **Held by:** the twelve screws; located by its bosses in the channel (0.25 all round) until the screws centre it.

### 3.3 Rim screws BP-17 (changed)

**12 x McMaster-Carr 92125A128**: 18-8 stainless steel hex drive flat head screw, M3 x 0.5 mm, **8 mm long overall**, 90 degree head **dia 6.0 x 1.7 high**, 2.0 mm hex key; pack of 100 [R13 2.3: read from a search snippet of McMaster's table; **page not opened: UNCONFIRMED**]. Order 1 pack. Mass 0.56 g each, 6.7 g for twelve.

- **Why stainless:** the rim sees steam, dish water and up to about 115 C on induction (200 C or more on gas). Black-oxide steel rusts there [R13]. The heads are hidden, so colour does not matter.
- **Why 8 mm and not 10 mm** (R13 proposed 10 mm for 6 mm of thread): the screw's tip would end at z -60.8, inside the 2.0 mm top ring, 1.5 mm under the seen face. A blind hole cannot be tapped there. With 8 mm the tip ends at z -62.8, the thread engaged is 4.6 mm (1.5 times the diameter), and the top face keeps 0.95 mm of solid metal over the drill point.
- **Grease:** a trace of the food-grade PTFE grease BP-51 on the first threads (stainless in aluminium seizes when hot and wet). None on the heads.

### 3.4 Pan silicone S1 (same part, new step)

The same ring (2.0 mm sheet, dia 249 / 326, template A). It is bonded after the rim is closed, over the heads (section 6). Under each head it bridges a hollow 6.8 mm across and 0.04 to 0.5 mm deep. A 12 in pan's rim (r 149) sits on this circle; 2 mm of solid silicone does not sag into a hollow that small under 14 N of lid (est.).

---

## 4. Why these numbers

### 4.1 The countersink: dia 6.8, so that no head can stand proud

A head that stood proud would make a bump in S1 exactly where a 12 in pan seals. The height of a 90 degree head in a 90 degree countersink is half the difference between the countersink's diameter and the head cone's sharp diameter at its top (thread diameter + 2 x head height).

| Head | Sharp diameter at the top | In dia 6.8 | In dia 6.9 |
|---|---|---|---|
| McMaster 92125A128: 6.0 x 1.7 [R13] | 3.0 + 2 x 1.7 = 6.4 | 0.20 under | 0.25 under |
| Largest head ISO 10642 allows (6.72, 1.86 high) | 6.72 | **0.04 under** | 0.09 under |
| A small head, 5.7 x 1.45 (est.) | 5.9 | 0.45 under | **0.50 under** |

So every head is between 0.04 and 0.50 mm under the surface. R13's note (countersink dia 6.3) would leave the McMaster head 0.05 proud: not used.

### 4.2 The pad: 1.25, the least that carries the countersink

The cone is 1.70 deep. With 0.75 of plain hole above it the metal must be 2.45 thick: web 1.2 + pad 1.25. A thicker pad would only shorten the thread.

### 4.3 The boss and its thread

- Boss end to pad: 8.48 - 7.00 - 1.25 = **0.23**. With the wall at 8.48 +-0.05, the boss at 7.00 0 / -0.10 and the pad at 1.25 0 / -0.10: **0.18 to 0.48**. The ring therefore always closes on the walls, never on a pad.
- Thread engaged (lead-in 0.4 and the screw's 0.5 point not counted): **4.62 nominal; 4.02 at the least** (short screw, largest head, short boss). Strip load of the 6061 thread at 4.02 mm: about 6,900 N (shear 207 MPa, est.), against 3,520 N to break the A2-70 screw: **the screw breaks before the thread strips, 1.9 times over.** You cannot strip a boss with a hex key before the key's socket gives.
- The screw can never bottom: tip to the end of the full thread **0.98 nominal, 0.34 at the least** (long screw, small head).
- Tap lead: 0.8 mm between the full thread and the end of the drill (1.6 pitches). That needs a bottoming tap or a thread mill; the drawing says so (section 7).
- Stresses at 1,000 N of screw tension (a firm hand gives about 800 N at 0.6 N m, est.): hoop stress in the boss wall 35 MPa; shear round the boss root in the 2.0 plate 33 MPa; yield of 6061-T651 is 276 MPa.
- Heat: aluminium grows more than the stainless screw, so the clamp gets tighter when hot, not looser (about +0.4 kN at 150 K above room, est., on about 0.8 kN).

### 4.4 The stop web: the ring cannot be fitted in a wrong place

Twelve hidden threads must meet twelve holes. With a plain channel you would have to find the place by looking through a screw hole. With the stop web you turn the ring clockwise until the twelve bosses touch the twelve webs. The script turns the boss on the solids: it meets the web after **0.25 mm** of travel past the screw's axis; the dia 3.4 hole lets the screw start there, and the countersunk heads then pull the ring to the middle. Turned the wrong way, the ring runs 70 mm until a boss meets the back of the next web; no thread shows in the holes and no screw starts, so the mistake cannot be finished.

The stop webs also keep what r3's webs did: they tie the two thin walls together every 30 degrees and carry the top ring.

### 4.5 Mass and stiffness

| | r3 | r4 |
|---|---|---|
| Seat ring M-D02 | 189.2 g | **185.0 g** |
| Top ring M-D05 | 62.3 g | **66.3 g** |
| 12 screws | 7.8 g | **6.7 g** |
| **Rim metal and screws** | 259.4 g | **258.0 g: 1.4 g lighter** (limit +15 g) |

| Stiffness (est., thin-rectangle sections as `lid_rim.rim_numbers`) | r3 | r4 |
|---|---|---|
| Seat ring alone, out-of-plane bending, I | 494 mm4 | **479 mm4 (-3 %)**: the full-height web is 2.5 instead of 6.5 wide; the pad adds almost nothing |
| Screwed-up rim, bending, I (web, two walls, top ring) | 1,903 mm4 | **1,903 mm4** (unchanged section) |
| Screwed-up rim, twisting | Closed cell through the clamped joint and 12 screws, J up to 708 mm4 | The same cell, the same 12 screws |
| Top ring between two screws (77.6 mm) if the tube pushes up 0.2 N/mm | 0.03 mm | **0.03 mm** (limit 0.15) |

Rule unchanged: carry the lid by its head.

---

## 5. Tolerances and fits by process

| Fit | Nominal | Worst case | Rule used |
|---|---|---|---|
| Boss in the channel, per side | 0.25 | 0.10 (boss circle +-0.05 on the radius, walls +-0.05, boss place +-0.05; boss diameter 0 / -0.10 only helps) | Located fit of two machined parts, 0.1 to 0.2 per side (`fits.py` class L), opened to 0.25 because twelve bosses must enter at once |
| Boss end to pad | 0.23 | 0.18 to 0.48 | Critical dimensions +-0.05 on the drawing (class C); boss and pad toleranced one-sided |
| Boss root radius to the walls' top edges | 0.19 (script) | The edges carry the 0.2 break of r3 | Root radius R0.2 at most |
| Screw in its hole | dia 3.4 for M3 | 0.2 per side | Clearance hole in machined aluminium (`fits.py` class X) |
| Head under the surface | 0.20 | 0.04 to 0.50 | Section 4.1 |
| Clamp height | 8.48 | +-0.05 | Unchanged |
| Anodising | 8 to 15 um | On the threads: plug or re-tap | [R9] |

---

## 6. Assembly: the new order

The rim is closed with the lid **upside down**, because the screws go in from below. Everything is first stacked the right way up, exactly as in r3, so gravity puts each part in its place.

**What keeps the glass, S2 and the tube in place while the lid is turned over:**
- **The tube S3** is wedged between the glass's edge, the gland wall and the gasket S2 as soon as it is pressed in (r3 step 6). Once the top ring lies on the walls it is in a closed cell and cannot leave.
- **The glass** is pressed onto S2 by the tube (about 85 N, est. [lid 4.1]) and cannot pass the top ring (opening 278 mm, glass 281 mm).
- **S2** is pinched between the glass's edge and the web.
- **The top ring** is the only loose part. Its twelve bosses in the channel stop it sliding or turning back; **four strips of tape** hold it down during the turn-over. Upside down in the bowl it carries only its own 66 g: the glass lies in the bowl, and the seat ring lies on the glass.

### 6.1 Check on arrival: the dry fit (new; needs no measuring tool)

| What | Pass |
|---|---|
| Lay the top ring on the bare seat ring, bosses down. Turn it clockwise until it stops | It drops onto the band and stops within 30 degrees |
| Fit all twelve screws from below by hand, the 2.0 mm key between two fingers | Each runs in freely to its seat (about 9 turns). A screw that binds: stop, do not force it (section 10, risk 2) |
| Tighten gently. Hold the rim against a lamp | **No light between the top ring and the band anywhere** |
| Lay the ruler's edge across each head | **It does not rock on any head** (all heads level or under) |
| Run a fingernail across the joint line outside | Ring and band feel like one surface |
| Take the twelve screws out again; lift the ring off | - |

### 6.2 Steps (they replace steps 2 and 7 of [lid 11.2]; steps 3 to 6 stay)

| Step | What | Check |
|---|---|---|
| 2 | **S1 is only cut now, not bonded.** (For the first cold fit checks it can be laid loose in the recess.) | Size as [lid 2.2] |
| 3 to 6 | As r3: join the tube; seat ring on the table, walls up; S2 on the web out to the wall; glass on S2; tube pressed down into the groove all round | As r3 |
| 7 | **Top ring on,** bosses down between the walls. **Turn it clockwise until it stops.** Stick four strips of masking tape, each about 80 mm, at four places a quarter turn apart, each **midway between two screw places**: from the ring's top face, down the band, round the brim's edge, onto the underside | The ring lies on the band all round. Seen from the side: no gap |
| 7a | **Turn the lid over:** hands at 3 and 9 o'clock, thumbs on the top ring, fingers under the brim. Set the dome down in the bowl stand (a bowl or pot 20 to 26 cm across with a folded towel) | It sits steady. Look through one screw hole: the thread hole is in the middle |
| 7b | A trace of grease BP-51 on the first threads of each screw (none on the head). **Twelve screws M3 x 8**, each started by hand for three turns or more. Tighten in a star pattern in two rounds: first snug, then firm with the long arm of the 2.0 mm key between thumb and two fingers (about 0.6 N m). Pull the tape off | **Every head level with the surface or under it** (ruler's edge). **No gap in the joint line** all round. Look down through the glass with a torch: the tube lies evenly all round under the ring; the ring's edge is an even 1 to 2.5 mm from the glass. The glass does not move when pushed sideways |
| 7c | **Bond S1 over the heads.** Wipe the recess, the heads and S1 with isopropyl alcohol. Lay a **12 mm square of baking paper** on each head and put a small dot of RTV108 on top of each square. RTV108 in **three beads, about 8 to 10 g**: one 5 mm inside the outer lip, one 5 mm outside the inner lip, one midway between the inner bead and the screws. Lay S1 in; press it under the board and a 2 kg weight. Bond a 30 mm offcut on scrap aluminium at the same time | After 24 h the weight comes off and work goes on with the hub. **No heat for 72 h.** S1 stands 1.0 proud of the lips. The offcut does not peel by hand |

Notes for the guide:
- The paper squares keep the sealant out of the hex sockets, so the screws can be undone later. The dot on top sticks each square to S1, not to the screw. For gas tests use squares of PTFE plumber's tape instead (baking paper browns above about 220 C; est.).
- If no tape is at hand, three screws can be started from below first: slide the lid until the rim overhangs the table's edge by 30 mm at a screw place, press the ring down there and start that screw with the key; do the same a third of a turn on, twice. Then turn the lid over.
- The tools are the ones r3 already names: 2.0 mm hex key, the bowl stand, board and weight, isopropyl alcohol, RTV108, grease BP-51, masking tape, baking paper. No new tool.

### 6.3 Opening the rim later (new)

Needed only to change a broken glass, the tube or S2.

1. Cartridge and basket off. Lid upside down in the bowl stand.
2. Lift S1's outer edge with a plastic spatula and peel it off all round. Expect it to tear: it is replaced.
3. Rub the old sealant off the recess with a plastic scraper and a cloth with isopropyl alcohol. No steel tool on the anodising.
4. Pick the twelve paper squares off. Undo the twelve screws.
5. Hold ring and band together, turn the lid the right way up onto the table, lift the top ring off.
6. Close it again as steps 7 to 7c, with a **new S1** cut from the same sheet (purchase line 12 gives four rings from the 36 x 36 in sheet) and 72 h of cure.

---

## 7. JLCCNC: set-ups and drawing notes

**M-D02 seat ring (drawing issue C).**
1. "Anodise only (Type II), NO bead blasting. Colour: clear. Coating 8 to 15 um. Walls 1.2 x 8.48 high: keep flat." (as r3)
2. "NO THREADS in this part."
3. "12 x dia 3.4 +0.1 / 0 THRU on dia 296.30 at 15 deg + 12 x 30 deg, drilled in the same set-up as the 12 bays."
4. "12 x countersink 90 deg to dia 6.8 +0.1 / 0 from the underside (recess side), concentric with the dia 3.4 holes within 0.1."
5. "12 pads: channel floor raised 1.25 0 / -0.10 above the web top, from the stop web to 4.0 past the hole's axis."
6. "Tops of the gland wall, the 12 stop webs and the outer wall in one plane, 8.48 +-0.05 above the web top (one facing cut)."
7. "Underside flat within 0.3 restrained: pressed on a flat plate by 12 loads of 10 N on the stop webs (ISO 10579-NR)."
8. Gland wall inner face dia 288.6 +-0.1, Ra 1.6; band outside dia 304.00 +-0.05; breather slots 3.0 x 0.3 intended (as r3).

**M-D05 top ring (drawing issue C).**
1. "Anodise only (Type II), NO bead blasting. Colour: clear. Coating 8 to 15 um."
2. "TOP FACE IS THE SEEN FACE: no holes, no marks, no witness of the blind holes below. Even machined finish, Ra 1.6 or better."
3. "12 bosses dia 4.80 0 / -0.10 x 7.00 0 / -0.10 on dia 296.30 +-0.10 at 15 deg + 12 x 30 deg; root radius R0.2 MAX; end chamfer 0.3 x 45."
4. "12 x M3-6H blind from the boss ends: FULL THREAD 6.5 MIN; tap drill dia 2.5, depth 7.3 MAX to the full diameter, drill point allowed; at least 0.9 of solid metal must remain under the top face. Use a bottoming tap or a thread mill. Please confirm in the quote."
5. "Threads to gauge after anodising: plug the threads, or re-tap. An M3 screw must run in by hand over 6 mm."
6. Bore dia 278.0 +0.2 / 0, lower inner edge R0.5; outside dia 304.00 +-0.05; thickness 2.00 +-0.05; flat within 0.5 (as r3).
7. "Rack marks on the bosses or in the bore only."

**Order remarks to add:** stock for the top ring is now 10 mm plate (was 2 mm of a thicker plate); price estimate for two: about USD 90 to 190 (r3: 60 to 130; est., UNCONFIRMED until quoted). The seat ring loses its twelve tapped holes and gains twelve countersinks: price about as r3 (est.).

---

## 8. Closing sections

### 8.1 Parts new, changed, deleted

| Part | Status | What |
|---|---|---|
| **M-D02** seat ring | **changed** | No threads. 12 holes dia 3.4 on dia 296.30 with countersinks dia 6.8 from below; 12 pads (floor +1.25); 12 stop webs 2.5 in place of the 6.5 webs; pocket ends moved. 185.0 g |
| **M-D05** top ring | **changed** | Unbroken top face; 12 bosses dia 4.8 x 7.0 with blind M3-6H; no countersinks. 66.3 g |
| **BP-17** rim screws | **changed** | 12 x McMaster 92125A128 (M3 x 8 flat head, 18-8), from below. Replaces 12 x M3 x 10 ISO 10642 from the assortment kit |
| S1 pan silicone | same part, **new step** | Bonded last, over the heads; a consumable when the rim is opened |
| S2, S3, M-D01 | unchanged | - |
| New part numbers | **none** | The rim needs no new part. (Baking paper and masking tape are household items.) |
| Deleted | **none** | The twelve tapped holes of the seat ring are deleted as features |

### 8.2 Parameter block (paste into `proto/cad/p1/params_r4_rim.py`)

```python
KEY = "r4_rim"

R4 = dict(
    screw_r=148.15,                  # [R4_rim 1] screw circle dia 296.30: the mid circle of the channel between the gland wall (r 145.5) and the outer wall (r 150.8), so the boss has 0.25 on both sides
    screw=("M3", 8.0),               # [R4_rim 3.3; R13 2.3] 12 x McMaster 92125A128, 18-8 flat head hex drive, 8 long overall, from below. Not 10: its tip would end inside the 2.0 top ring
    screw_pn="92125A128",            # [R13 2.3] McMaster-Carr part number (page not opened from this machine: UNCONFIRMED); pack of 100, buy 1
    head=(6.0, 1.7, 2.0),            # [R13 2.3, McMaster table] head dia, head height, hex key. Model the head with these, not fits.M3.csk_head (5.81 x 1.86)
    head_iso_max=(6.72, 1.86),       # [ISO 10642] largest head any M3 flat head may have (sharp dia at its top, height): the countersink is sized so that even this one is not proud
    csk=(6.8, 0.1, 90.0),            # [R4_rim 4.1] countersink in the seat ring's underside: dia at the face, its + tolerance, angle. McMaster head 0.20 under, ISO largest 0.04 under, small head 0.50 under
    hole_d=3.4,                      # [fits.py class X] through hole for M3 in machined aluminium, +0.1 / 0
    pad_h=1.25,                      # [R4_rim 4.2] channel floor raised by this at each screw: 1.2 web + 1.25 = 2.45 of metal = 1.70 cone + 0.75 plain hole. Tolerance 0 / -0.10
    pad_tol=(-0.10, 0.0),            # [R4_rim 4.3] one-sided: the boss must never land on the pad
    bay_len=4.0,                     # [R4_rim 2] pad and bay reach this far past the screw's axis (counter-clockwise), where the pocket's round end begins: 1.44 of metal between countersink and pocket
    bay_end_on_axis=True,            # [R4_rim 4.4] the bay's clockwise round end (R2.65) is centred on the screw's axis: the boss (R2.4) stops 0.25 past the axis
    stop_web=2.5,                    # [R4_rim 4.4] full-height web at mid-channel on the clockwise side of each bay; ties the walls, carries the top ring, stops the ring where the holes line up. Replaces rim_web_min 6.5
    boss=(4.8, 7.0, 0.3, 0.2),       # [R4_rim 3.2] boss on the top ring's underside: dia (0 / -0.10), length (0 / -0.10), end chamfer, root radius AT MOST (a larger one rides on the walls' top edges)
    boss_tol=(-0.10, 0.0),           # [R4_rim 4.3] one-sided on diameter and length
    boss_pad_gap=0.23,               # [R4_rim 4.3] 8.48 - 7.00 - 1.25; 0.18 to 0.48 with the tolerances: the ring always closes on the walls (brief 10.18 item 2: metal on metal)
    thread=("M3-6H", 6.5, 7.3, 2.5, 0.4),   # [R4_rim 3.2] blind thread in the boss: full thread from the boss end (at least), tap drill depth to full diameter (at most), tap drill dia (the hole is modelled at this size), lead-in chamfer
    top_floor_min=0.9,               # [R4_rim 2] solid metal that must stay between the drill point and the top ring's seen face (0.95 as modelled)
    engage=(4.62, 4.02),             # [R4_rim 4.3] thread engaged, nominal / least: for the check, not a model input
    torque_Nm=0.6,                   # [R4_rim 6.2] "firm with the long arm of the key between thumb and two fingers" (est.)
    s1_beads=(129.0, 138.0, 158.0),  # [R4_rim 6.2 step 7c] radii of the three RTV108 beads: the middle one moved in from r 144, off the screw circle
    head_mask=("baking paper", 12.0),   # [R4_rim 6.2] a 12 mm square over each head before S1 is bonded, so the hex sockets stay clean (not modelled)
)

OVERRIDE = dict(
    boss_r=148.15,                   # [R4_rim 1] was 148.0. Screw and boss circle
    top_hole_pcd=296.30,             # [R4_rim 1] was 296.0 (= 2 x boss_r)
    rim_screw=("M3", 8.0),           # [R4_rim 3.3] was ("M3", 10.0)
    rim_web_min=2.5,                 # [R4_rim 4.4] was 6.5 (the web carried the thread); now the stop web. NOTE: lid_rim.pocket_half_angle() must not be used any more: the pocket's two ends differ (2.572 deg after a screw, 3.017 deg before the next)
)

SUPERSEDED = {
    "boss_r (lid boss_r)": "screw circle r 148.15, the middle of the channel, so that the top ring's bosses have equal room to both walls [R4_rim 1; brief 10.18 item 2]",
    "csk": "no countersink in the top ring any more; the countersink (dia 6.8) is in the seat ring's underside [R4_rim 4.1; brief 10.18 item 2]. P['top_csk_d'] and P['top_hole_d'] are unused in r4",
}
```

### 8.3 Checks the model must pass

| # | What is measured (on the solids unless stated) | Limit |
|---|---|---|
| 1 | Seat ring, top ring, each screw: valid, one solid; re-imported from STEP valid | true |
| 2 | Seat ring r4 against r3 with the channel (r 145.5 to 150.8 above the web top, plus the 0.2 edge breaks), the 12 countersinks and the 12 old tapped holes removed from both: difference of volume, of surface, of centre of mass | 0.05 mm3, 0.5 mm2, 0.0001 mm |
| 3 | Top ring: its top face is one face whose only inner edge is the bore | 1 face, 1 inner wire |
| 4 | Top ring plate above z -61.32 against the r3 plate with its 12 countersinks filled, less the 12 hole ends | within 0.5 mm3 |
| 5 | Top ring on seat ring: common volume | 0.02 mm3 or less |
| 6 | Boss end to pad | 0.23 +-0.005 nominal; with the drawing tolerances 0.18 to 0.48 (stated) |
| 7 | Boss to the nearest wall or web, boss on the screw's axis | 0.20 or more |
| 8 | Boss root radius to the walls' top edges | 0.15 or more |
| 9 | Top ring turned clockwise on the solids until it touches: travel past the screw's axis | 0.20 to 0.30 |
| 10 | Head top under the seat ring's underside, with the modelled head 6.0 x 1.7; and by calculation for the ISO largest head and the countersink at dia 6.9 | 0.20 nominal; never proud; 0.60 at most |
| 11 | Screw against the seat ring (head 0.02 off its cone): common volume | 0.02 mm3 or less |
| 12 | Screw against the top ring: the common volume is the thread only (major dia 3.0 in the dia 2.5 hole) | about 10.7 mm3; nothing outside the boss |
| 13 | Thread engaged, nominal / least | 4.5 or more / 3.6 or more |
| 14 | Screw tip to the end of the full thread, nominal / least | 0.3 or more / 0.15 or more |
| 15 | Solid metal between the blind hole and the top face: over the full diameter / over the drill point | 1.5 or more / 0.9 or more |
| 16 | Metal between a countersink (at dia 6.9) and: the nearest pocket; the gland's floor corner; the brim's top | 0.8 or more each |
| 17 | Boss wall round the major diameter 3.0 | 0.8 or more |
| 18 | S1, S2, S3, glass against the r4 rings: common volume; glass to top ring distance | 0.02 mm3 or less; as r3 (2.05) |
| 19 | Rim metal and screws, r4 less r3 | +15 g or less (expected -1.4 g) |
| 20 | Hex key 2.0 from below along each screw axis, lid upside down, S1 off: free path | free |
| 21 | Looks (brief 10.18 item 1): rendered from above, from the side, from below with S1 on | no head, hole or boss visible |
| 22 | The eleven glass cases of `lid_checks.py` L1 and the 19 rows of L7 that still apply | all ok, values as r3 |

### 8.4 Changed assembly steps

Section 6: the dry fit on arrival (6.1); steps 2, 7, 7a, 7b, 7c (6.2); opening the rim later (6.3). The guide (`proto/guide/ASSEMBLY.md`) takes them over; the 72 h cure of S1 now comes after the rim is closed.

### 8.5 Risks, and what is UNCONFIRMED

| # | Risk | What removes it |
|---|---|---|
| 1 | **A blind thread is too short** (the shop uses a taper tap): the screw bottoms and its head stands proud | The drawing's note 4; the dry fit (6.1) shows it before anything is bonded. Then: an M3 x 6 screw (McMaster 92125A126) at that boss still engages 2.6 mm, which carries the rim's small loads (about 20 N a screw, est.) |
| 2 | **Anodising makes the threads tight** | Drawing note 5 (plug or re-tap). The dry fit shows it. Do not force a stainless screw into a tight anodised thread |
| 3 | **The rim can only be opened by peeling S1** | The dry fit; S1 laid loose for the first cold checks; three spare rings in the sheet; procedure 6.3 |
| 4 | Sealant in a hex socket | Paper squares (step 7c) |
| 5 | The top ring is not flat after machining from 10 mm plate | 2.0 thick and 13 wide: twelve screws pull it flat; "flat within 0.5" on the drawing |
| 6 | Water gets into the channel through the breather slots and stands round the screws | As r3 (the channel was already vented this way). Stainless screws; it boils off at the next use |
| 7 | A boss is bent or knocked when the bare top ring is handled | Dia 4.8 x 7.0 in 6061: stout. Store the ring bosses up |
| 8 | Twelve soft spots in S1 over the heads on the 12 in pan's seat line | Hollows 6.8 across and 0.5 deep at most under 2 mm of solid silicone: no leak expected (est.); the rim leak is measured in every air test anyway |

**UNCONFIRMED:**
1. McMaster 92125A128: the page was not opened from this machine. Head 6.0 x 1.7 and the pack of 100 are from a search snippet of McMaster's table [R13]. Open the page and download its STEP before the model is final; the countersink covers any M3 flat head up to the ISO maximum.
2. JLCCNC: a blind M3-6H with 6.5 of full thread in a hole 7.3 deep (bottoming tap or thread mill), and whether threads are plugged for anodising. Ask with the quote.
3. JLCCNC's price and the flatness of the top ring made from 10 mm plate.
4. That RTV108 releases from baking paper and that the paper squares stay put while S1 is laid in: try it on the 30 mm offcut first.
5. The force with which the tube holds the glass on S2 (85 N, est. [lid 4.1]) has not been measured; the turn-over does not depend on it (the glass lies in the bowl).

### 8.6 Questions for the lead

1. **Screw length 8 mm, not R13's 10 mm.** A 10 mm screw ends inside the 2.0 mm top ring. *Recommendation: M3 x 8, McMaster 92125A128; 4.6 mm of thread is 1.5 diameters and the screw breaks before the thread strips.*
2. **Countersink dia 6.8, not R13's 6.3.** At 6.3 the McMaster head stands 0.05 proud under S1. *Recommendation: 6.8 +0.1 / 0; every head 0.04 to 0.50 under.*
3. **Screw circle moved from dia 296.0 to 296.30.** It is not a size that holds the glass, the tube or the pan range. *Recommendation: accept.*
4. **Stop webs** (turn the ring until it stops) instead of a plain channel. They cost twelve small steps in the pocket milling. *Recommendation: keep; they make step 7 foolproof and keep the walls tied.*
5. **Tape for the turn-over** against printed clips or starting three screws from below. *Recommendation: tape; no new part. The three-screw way is given as a note.*
6. **S1 becomes a consumable when the rim is opened,** and its 72 h cure moves after the closing of the rim. *Recommendation: accept; it is the direct consequence of ruling 10.18 item 2. The order should say that the 2 mm sheet gives four rings.*
7. **Baking paper squares** over the heads (PTFE tape for gas tests). *Recommendation: accept; household items, not on the purchase list.*
8. **The assembly guide's tool list** gains nothing; the purchase list changes one line: the rim screws leave the M3 assortment kit and become McMaster 92125A128 (1 pack of 100).

---

## 9. Files

| File | What |
|---|---|
| `proto/docs/r4/R4_rim.md` | This definition |
| `proto/docs/r4/lid/rim_r4_check.py` | Builds the r4 rim on the r3 model and prints the 45 rows |
| `proto/docs/r4/lid/rim_r4_numbers.json` | Its results |
| `proto/docs/r4/lid/rim_r4_sections.png` | Four cuts through the solids |
| `proto/docs/r4/lid/r4_lid_lib.py` | Helpers for the pictures |
