# P1 round r4: the rim with its twelve screws hidden (design definition)

**Revision B, closed. 30 November 2026.** Design definition for the model engineer. Nothing here has been built or quoted.

**What changed from revision A** (after three independent reviews; every finding and its decision is in `R4_rim_closing.md`):

| # | Change | Why |
|---|---|---|
| 1 | **The boss is a stadium (a slot shape) 4.8 x 7.0 mm with the screw at its middle**, not a round boss dia 4.8. Root radius **R0.5** (was R0.2 at most) | Twice the metal beside the thread, twice the bending strength. Brief 10.15 asks R0.5 on loaded corners |
| 2 | The seat ring's bay starts 1.10 mm earlier (the stop web moved with it). **The top edges of each bay are broken 0.5 x 45** | Room for the longer boss and for its root radius |
| 3 | **Position tolerances** on both drawings: both screw circles dia 296.30 +-0.05, channel faces +-0.05, countersink on its hole within 0.05, boss width 0 / -0.05 | Without them a boss could touch a wall, and a countersunk head could bend a boss sideways |
| 4 | **The blind thread note is rewritten**: depth measured from the plate, a flat-bottomed hole is allowed, plug and taper taps are forbidden | The old note contradicted itself by 0.1 mm and left only 0.8 mm for the tap's lead |
| 5 | **The pan silicone S1 must be opaque, and two sheets are bought** | The sheet on the purchase list is transparent (the heads would show) and gives one ring, not four |
| 6 | **Tightening: long arm of the key in the screw, turn by the short arm (about 0.5 N m)** | The other grip can reach 1.5 N m and break a screw in a blind boss |
| 7 | Assembly checks that work: a bank card instead of the ruler, a paper strip instead of "no light", the tube and glass looked at the right way up before S1 is bonded, a tape tick so the ring is laid on in the right place | The old checks could not see the fault they were for |
| 8 | Sealant: a closed ring round each screw head instead of the middle bead | Water from the band must not reach the unbonded strip under S1 |
| 9 | The script takes the screw from `bought/fasteners.py`; thread strip load corrected from 6,900 N to 4,600 N; strength rows added | Brief 10.23; the lead's note C1 |

- It details one ruling: `PROTO_BRIEF.md` **10.18 item 2** (the twelve rim screws come from below into bosses of the top ring; heads flush under the bonded pan silicone). It keeps everything brief 10.9 and 10.14 item 4 closed for the rim. It follows 10.23 (fasteners).
- Frame as the lower-lid definition (`proto/docs/P1_r2_lid_group.md`): r from the lid's axis, z up, mm. **z = 0 is the glass's outer surface at r 46.0.** The pans sit on the seat plane z -73.0. Angles counter-clockwise from +x seen from above. "Clockwise" always means seen from above with the lid the right way up.
- Every number below is recomputed by `python3 proto/docs/r4/lid/rim_r4_check.py` (about 2 minutes). It builds the r4 seat ring, top ring and the bought screw as solids on the r3 model's own profiles (the model modules are imported, not changed), writes both rings as STEP and reads them back, and prints 66 rows: **54 ok, 0 failed, 12 for information**. Results: `lid/rim_r4_numbers.json`. Pictures: `lid/rim_r4_sections.png` (looked at; described in section 2).
- Tags: **(est.)** an estimate; **UNCONFIRMED** nobody has checked it; [R13] `proto/research/R13_fasteners_inserts.md`; [R1], [R9] the JLC research; [lid x] the lower-lid definition, section x.

---

## In plain words

**What this is.** The rim is the metal band round the glass that sits on the pan. In r3 you could see twelve screw heads in its top face. This file moves them underneath, where the pan silicone covers them.

**What you need to know.**

1. **The screws go in from below.** Twelve stainless M3 x 8 mm flat-head screws (McMaster-Carr 92125A128, one pack of 100). Their heads sit in countersinks in the underside of the seat ring, 0.2 mm under the surface. The pan silicone S1 is bonded on afterwards and covers them. From above, from the side and from below you see no fastener.
2. **The pan silicone must be opaque** (red as in the model, or black). The sheet on the purchase list today is transparent: the heads would show through it. That line must change.
3. **The top ring gets twelve bosses underneath.** Each is a small block 4.8 mm wide, 7.0 mm long and 7.0 mm high with rounded ends, and has a blind M3 thread in its middle. They hang into the hidden channel between the seat ring's two walls. The top ring's upper face has no hole at all.
4. **The seat ring changes only inside that hidden channel.** At each screw the channel's floor is raised by 1.25 mm (a "pad"), so there is 2.45 mm of metal for the countersink. Beside each pad a small full-height web is left standing (a "stop web").
5. **You cannot put the top ring on wrong.** Lay it on, turn it clockwise until it stops: the twelve threads are then over the twelve holes.
6. **The clamp is still metal on metal.** The top ring rests on both walls and on the twelve webs, exactly as in r3. The bosses never touch the pads (0.23 mm of air; 0.18 at the least).
7. **Nothing that holds the glass changed.** The web, the two lips, the wall the tube leans on, the wall height (8.48 mm), the top ring's opening (278.0 mm), its thickness, the gaskets, the tube and the pan range are the same solids as in r3. The script compares them: 0.000 mm3 of difference.
8. **The rim is 1.3 g heavier than r3** (limit: 15 g).
9. **How strong it is.** A screw tightened as the guide says pulls with 0.3 to 1.1 kN. The thread in the boss strips at 4.6 kN, the boss carries the pull at 51 MPa (aluminium yields at 276 MPa), and what tries to open the joint is 49 N a screw at most. Section 4.3.
10. **The price of hiding the screws:** the pan silicone must be bonded **after** the rim is closed, and to open the rim later you peel that silicone off and bond a new ring. **One sheet of 500 x 500 mm gives one ring, so two sheets are bought: the second is the spare.** The rim is closed only after a dry trial fit.

**What is not confirmed.** The McMaster page of the screw was not opened from this machine [R13]. JLCCNC has not been asked about the blind threads, the tolerances of +-0.05 or the price. No opaque food-grade 2 mm sheet has been found yet (no web search was possible). See section 8.5.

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
| Top ring M-D05 | Flat ring with 12 countersunk holes | **Flat ring with an unbroken top face and 12 stadium bosses 4.8 x 7.0 x 7.0 high underneath, root R0.5** | Brief 10.18 item 2; 10.15 (root radius) |
| Hard stop of the clamp | Tops of the gland wall, the 12 webs and the outer wall, z -61.32, 8.48 +-0.05 above the web | **The same faces, the same height.** Beside each boss the walls' inner top edges are broken 0.5 instead of 0.2 | "The clamp still closes metal on metal" |
| Pan silicone S1 | Bonded to the bare seat ring first (step 2) | **Bonded last, over the screw heads**, with the lid upside down. **Opaque.** | The heads are under it |

**Unchanged, checked solid against solid (script section B):** the web (1.2 thick, r 123.0 to 164.5, one plane, top z -69.8); both edge lips and the recess for S1; the gland wall (r 144.3 to 145.5, inner face dia 288.6 +-0.1, Ra 1.6) and its height; the outer wall (r 150.8 to 152.0), its outside dia 304.00 +-0.05, the R2.0 root, the 0.3 x 45 joint V, the brim edge radii; the twelve breather slots (3.0 x 0.3 at 0 + 30k deg); the top ring's bore dia 278.0 +0.2 / 0 with its R0.5 lower edge, its thickness 2.0, its outside and edges; S1, S2, the edge tube S3 and its gland; the glass's clearances (top ring to glass 2.05 mm on the solids, as r3). The pan band (r 125 to 162 on S1) and the seat plane are untouched: **the pan range 10 to 12.5 in does not change.** The height does not change (the top ring's top face stays at z -59.32).

---

## 2. The section, in numbers

Stack at a screw, from the seat plane up (nominal, 3.0 mm glass):

| z | What |
|---|---|
| -73.00 to -71.00 | Pan silicone S1 (2.0), bonded in the recess, over the heads |
| -71.00 | Seat ring's underside (the recess floor). Countersink mouth dia 6.8 |
| -70.80 | Top of the screw's head (0.20 under the surface; 0.07 to 0.26 with every tolerance of the bought screw and the drawing) |
| -71.00 to -69.30 | Countersink cone, 90 deg, dia 6.8 down to dia 3.4 (1.70 deep) |
| -69.30 to -68.55 | Plain hole dia 3.4 in the pad (0.75 long) |
| -69.80 | Web top = floor of the lightening pockets |
| -68.55 | **Pad top** (1.25 above the web top) |
| -68.55 to -68.32 | **Air between pad and boss: 0.23** (0.18 to 0.48 with the tolerances) |
| -68.32 | **Boss end** (7.00 below the top ring's underside) |
| -68.32 to -61.82 | Full M3-6H thread in the boss (6.5 at least; lead-in 0.4 x 45 at the mouth) |
| -62.80 | Screw tip (8.0 long from the head's top). Thread engaged 4.62 mm (4.02 at the least) |
| -61.82 to -61.02 | Room for the tap's lead: 0.80 (0.70 with a short boss). With the allowed flat-bottomed hole: 1.40 |
| -61.02 | End of the tap drill's full diameter (0.30 inside the plate, at most); its point ends at z -60.27 |
| -61.32 | **Hard stop: wall tops = web tops = top ring's underside** (8.48 +-0.05 above the web top) |
| -61.32 to -61.82 | Root radius R0.5 round each boss; the bay's top edges are broken 0.5 x 45 to clear it (0.20 between them) |
| -59.32 | Top ring's top face: unbroken. 0.95 of solid metal over the drill's point (0.90 with a 1.95 plate), 1.70 over its full diameter |

Across the channel at a screw (radii): gland wall r 144.3 to 145.5; boss r 145.75 to 150.55 (4.8 wide on r 148.15); outer wall r 150.8 to 152.0. **0.25 mm between the boss and each wall** (0.10 at the least with the drawing's tolerances).

Along the channel at a screw (mm along the circle r 148.15, measured from the screw's axis; + is counter-clockwise; 1 mm = 0.38674 deg):

| From | To | What |
|---|---|---|
| -6.25 | -3.75 | **Stop web**, 2.5 thick at mid-channel, full height (it widens towards both walls, because both its faces are a cutter's round ends R2.65) |
| -3.75 | +4.00 | **Bay**: the channel at full width with its floor on the **pad** (z -68.55). Its clockwise end is a round end R2.65 centred 1.10 before the screw's axis (-0.4254 deg). Top edges broken 0.5 x 45 |
| -3.50 | +3.50 | **The boss in the bay**: round ends R2.40 centred at -1.10 and +1.10, the thread at 0. 0.25 to the stop web, 0.25 to each wall |
| +4.00 | +71.32 | **Lightening pocket**, floor z -69.8, round ends R2.65 (centres at +6.65 after one screw and 8.90 before the next: 2.572 deg and 3.442 deg). Length between end centres 62.02 mm. The breather slot is at its middle. Top edges broken 0.2, as r3 |

The picture `lid/rim_r4_sections.png` shows five cuts through the solids: (1) through a screw: the boss hangs between the two walls, the screw comes up through pad and web, S1 lies under the head; (2) through a pocket: the r3 section, unchanged; (3) developed along the screw circle, seen from outside: stop web on the left of the boss, the boss 7.0 long with the screw in its middle, pad under it, pocket floors left and right; (4) a plan cut at z -65: the stadium boss in the bay, 0.25 from both walls and from the stop web; (5) the boss root enlarged: R0.5 at the root, the two broken wall edges, and the flat lands that are left (0.5 and 0.4 mm).

---

## 3. The parts

General for both rings (as r3, [lid 2.1], [R9]): JLCCNC machining, aluminium **6061-T651 plate**; a 2D drawing goes with the STEP; tapped holes are modelled at tap-drill size; sizes without a tolerance ISO 2768-m; break outside edges 0.2 to 0.3; **"Anodise only (Type II), NO bead blasting. Colour: clear. Coating 8 to 15 um."** JLCCNC states +-0.1 and +-0.02 mm as possible "by geometry" [R9]; the +-0.05 used here has not been quoted: UNCONFIRMED.

### 3.1 Seat ring M-D02 (changed)

Section through the band, unchanged from r3 (corner points r, z in order): (123.0, -72.0), (124.2, -72.0), (124.2, -71.0), (163.3, -71.0), (163.3, -72.0), (164.5, -72.0) R0.7, (164.5, -69.8) R1.0, (152.0, -69.8) root R2.0, (152.0, -61.62), (151.7, -61.32), (144.3, -61.32), (144.3, -69.8), (123.0, -69.8). Inside corners of the section under the gaskets R0.2, as r3.

| Feature | Dimension | Tolerance, reason |
|---|---|---|
| Datum A | The band's outside, dia 304.00 | +-0.05, as r3 |
| Channel between the walls | r 145.5 to 150.8 (5.30 wide), mid circle r 148.15. **Faces dia 291.00 and dia 301.60** | **Each +-0.05, concentric with A within 0.05.** Cut in the same set-up as the holes and bays |
| **12 screw holes** | **dia 3.4** through the pad and web, on **dia 296.30** at 15 + 30k deg | dia +0.1 / 0; **circle dia 296.30 +-0.05; each hole within dia 0.05 of its true place.** Drilled from above in the same set-up as the channel and the bays |
| **12 countersinks** | From the underside (z -71.0): **90 deg, dia 6.8 at the face**, down to the dia 3.4 hole | **dia 6.8 +0.1 / 0; angle 90 +-1 deg; concentric with its hole within 0.05** (the part is picked up on the holes after it is turned over). Section 4.1 |
| **12 pads** | Floor of the channel raised to **z -68.55 (1.25 above the web top)** from the stop web to 4.0 mm past the screw's axis; floor radius R0.5 as the pockets | **1.25 0 / -0.10** above the web top: it may only be lower, so the boss can never land on it |
| **12 bays** | The channel at full width over each pad. Clockwise round end R2.65 **centred 1.10 mm before the screw's axis on the screw circle** (at 15 + 30k - 0.4254 deg) | Round end within dia 0.05 of its true place. **Top edges of each bay (both walls and the stop web's bay face): 0.5 x 45, +0.1 / 0** |
| **12 stop webs** | Full height, **2.5 thick at mid-channel**, between the pocket's round end and the bay's round end; top in the plane of the wall tops | 2.5 +-0.2 |
| 12 lightening pockets | 5.3 wide, floor z -69.8, round ends R2.65, floor R0.5, top edge break 0.2; from 6.65 mm after one screw's axis to 8.90 mm before the next (end centres) | As r3 except the two end positions. Depth 8.48 = 1.6 x the width (rule: 4 x at most) |
| Hard stop | Tops of the gland wall, the 12 stop webs and the outer wall in one plane, **8.48 +-0.05 above the web top** | Unchanged; one facing cut |
| Thread | **None** | The seat ring has no tapped hole any more |
| Flatness | Underside flat within 0.3 **restrained**: pressed on a flat plate by 12 loads of 10 N on the stop webs (ISO 10579-NR); free state not specified | As r3, with "webs" for "bosses" |

- **Hard-stop land beside each boss (script section C):** 0.5 mm flat on the gland wall and 0.4 mm on the outer wall (elsewhere 0.8 and 0.7), plus the stop web's top. (The script measures 0.55 and 0.41: it counts the rounded corner of the gland wall's top.) Bearing there at the largest screw tension: 47 MPa (est.).
- **Walls round the new features (script section E):** countersink (at dia 6.9) to the nearest pocket 1.44 mm; to the gland's floor corner under S2 and the tube 1.13 mm; to the brim's top outside the band 2.68 mm; rule 0.8 [R1 6.3]. No wall under 0.8.
- **Machine access:** set-up 1 from above (web top, both walls, bays with pads and their 0.5 edge break, pockets, the 12 dia 3.4 holes, breather slots, contours); set-up 2 from below (the 1.0 deep recess between the lips and the 12 countersinks, picked up on the holes). No undercut. Cutter in the channel: dia 5 or smaller, 8.48 deep. Stock 340 x 340 x 12, as r3.
- **Material, finish:** 6061-T651 plate, clear anodise Type II, NO bead blasting. Rack marks in the recess only.
- **Mass: 185.2 g** (r3: 189.2 g).
- **Held by:** the twelve screws to the top ring; S1 bonded underneath.

### 3.2 Top ring M-D05 (changed)

Section of the plate, unchanged from r3 (r, z): (139.0, -61.32) R0.5, (151.7, -61.32), (152.0, -61.02), (152.0, -59.32) R0.3, (139.6, -59.32), (139.0, -59.92). Bore dia 278.0 +0.2 / 0, outside dia 304.00 +-0.05 (datum A), thickness 2.00 +-0.05.

| Feature | Dimension | Tolerance, reason |
|---|---|---|
| **Top face** | **Unbroken: no hole, no mark** | The seen face. "Cosmetic face: no witness of the holes below" |
| **12 bosses** | On the underside. **Stadium (slot) shape: 4.80 across the channel, 7.00 along the screw circle, round ends R2.40** centred 1.10 mm either side of the screw's axis; **7.00 high** (end at z -68.32); on **dia 296.30** at 15 + 30k deg; end chamfer 0.3 x 45; **root radius R0.5 all round** | Width **4.80 0 / -0.05**; height **7.00 0 / -0.10** (it may only be shorter); length 7.00 +-0.10; **circle dia 296.30 +-0.05, concentric with A within 0.05; each boss within dia 0.05 of its true place; root R0.5 +0.1 / 0** |
| **12 blind threads** | **M3-6H** from the boss ends, at the middle of each boss. **Full thread 6.5 deep at least.** Tap drill dia 2.5 with a 118 deg point: its full diameter ends **0.30 inside the plate at most** (7.30 from the end of a 7.00 boss). Lead-in 0.4 x 45 | Thread concentric with its boss within dia 0.05. **Allowed instead: a flat-bottomed hole dia 2.5 ending 0.90 inside the plate at most** (7.90 from the boss end). **In every case 0.85 of solid metal at least under the top face.** Thread mill, or bottoming tap with a lead of 2 threads or less; taper and plug taps not acceptable. To gauge after anodising |
| Underside round the bosses | Flat, z -61.32: it rests on the wall and web tops | Flat within 0.5 in the free state, as r3 (the twelve screws pull it flat: 2.0 thick; 0.03 to 0.08 mm may stay open between two screws, est.) |
| Bore, edges, outside | As r3 | As r3 |

- **Boss wall round the thread:** across the channel 0.90 mm nominal, **0.80 at the least** (boss 4.75, thread major diameter 3.10, thread 0.025 off-centre); along the channel 1.95 mm. Rule 0.8.
- **Why a stadium and not a larger round boss:** the channel is 5.30 wide, so a round boss cannot be larger than 4.8. Along the channel there is room. The screw sits at the middle, so its pull is not off-centre.
- **Machine access:** from plate **320 x 320 x 10**. Set-up 1, underside up: face, leave the 12 bosses standing (7.0 of material comes off round them; a cutter with a 0.5 corner radius makes the root), drill and thread the 12 blind holes, lower edges, outside. Set-up 2, top up: face to 2.00, upper edges. No undercut.
- **Material, finish:** 6061-T651 plate, clear anodise Type II, NO bead blasting. Rack marks on the bosses or the bore only.
- **Mass: 68.7 g** (r3: 62.3 g).
- **Held by:** the twelve screws; located by its bosses in the channel (0.25 all round) until the screws centre it.

### 3.3 Rim screws BP-17 (changed)

**12 x McMaster-Carr 92125A128**: 18-8 stainless steel hex drive flat head screw, M3 x 0.5 mm, **8 mm long overall**, 90 degree head **dia 6.0 x 1.7 high**, 2.0 mm hex key; pack of 100 [R13 2.3: read from a search snippet of McMaster's table; **page not opened: UNCONFIRMED**]. Order 1 pack. Mass 0.56 g each, 6.7 g for twelve. In the model the solid comes from `bought/fasteners.py` (`solid("92125A128", x, y, z_head_top, up=True)`), as brief 10.23 rules.

- **Only this screw goes into the top ring.** The countersink is sized for its head (dia 6.0). A socket-head M3 x 8 run into a bare boss reaches the thin metal under the seen face and can push a bump into it (est.).
- **Why stainless:** the rim sees steam, dish water and up to about 115 C on induction (200 C or more on gas). Black-oxide steel rusts there [R13]. The heads are hidden, so colour does not matter.
- **Why 8 mm and not 10 mm** (R13 proposed 10 mm for 6 mm of thread): the screw's tip would end at z -60.8, inside the 2.0 mm top ring, 1.5 mm under the seen face. A blind hole cannot be tapped there. With 8 mm the tip ends at z -62.8 and the thread engaged is 4.6 mm (1.5 times the diameter).
- **Strength class: UNCONFIRMED.** If the screw is A2-70 it breaks at 3.5 kN; if it is the "70,000 psi" that McMaster's tables print for 18-8, at 2.4 kN. Both are far above the 1.1 kN the guide's grip can reach. Read the tensile strength on the page.
- **Grease:** a trace of the food-grade PTFE grease BP-51 on the first threads (stainless in aluminium seizes when hot and wet). None on the heads.

### 3.4 Pan silicone S1 (same shape, new requirement, new step)

The same ring (2.0 mm sheet, dia 249 / 326, template A). It is bonded after the rim is closed, over the heads (section 6).

- **It must be opaque: solid silicone sheet, food grade, 2.0 mm thick, rated 200 C or more, red (as modelled) or black.** Through a transparent sheet the twelve heads, the paper squares and the sealant would show from below, which breaks brief 10.18 item 1 ("under the rim").
- **Two sheets of at least 350 x 350 mm are bought** (two of 500 x 500 x 2 mm, or one of at least 330 x 660 mm). One ring is 326 mm across, so a 500 x 500 sheet gives **one** ring (script section I). The second sheet is the spare ring for the day the rim is opened. Keep it flat in its bag and cut nothing else from it.
- **Check on arrival:** lay the sheet on a printed page. The print must not show through it.
- Purchase line 12 today names a transparent 500 x 500 sheet (quantity 1). **It must change to an opaque food-grade sheet, quantity 2.** No such listing has been confirmed: no web search was possible. UNCONFIRMED; it is on the list for the lead.
- Under each head S1 bridges a hollow 6.8 mm across and 0.07 to 0.26 mm deep. A 12 in pan's rim (r 149) sits on this circle; 2 mm of solid silicone does not sag into a hollow that small under 14 N of lid (est.; both reviews agree).

---

## 4. Why these numbers

### 4.1 The countersink: dia 6.8, for the bought head

A head that stood proud would make a bump in S1 exactly where a 12 in pan seals. The height of a 90 degree head in a 90 degree countersink is half the difference between the countersink's diameter and the head cone's sharp diameter at its top (thread diameter + 2 x head height).

| Case, head McMaster 92125A128 (6.0 x 1.7) | Head under the surface |
|---|---|
| Everything nominal, countersink dia 6.8 | **0.20** |
| Countersink dia 6.9 | 0.25 |
| Countersink angle 89 to 91 deg, head angle 88 to 92 deg, at their worst | 0.12 |
| The same, and the head 0.05 off-centre in its countersink (it rides up by what it is off-centre) | **0.07** |
| Range with everything | **0.07 to 0.26: never proud, and inside the 0 to 0.3 of brief 10.23 item 5** |

- The countersink is right for this screw only. The largest head ISO 10642 allows (sharp diameter 6.72) sits 0.04 under when everything is nominal and up to 0.10 proud at the worst. So: **only 92125A128**, and the card check of section 6 finds a wrong screw.
- R13's note (countersink dia 6.3) would leave the McMaster head 0.05 proud: not used.
- `fasteners.csk_seat("92125A128", 0.2)` returns 6.40, because it leaves out the 0.2 mm flat band of the head. **The model uses 6.8 written as a number.** The owner of `fasteners.py` should correct that function (closing file, for the lead).

### 4.2 The pad: 1.25, the least that carries the countersink

The cone is 1.70 deep. With 0.75 of plain hole above it the metal must be 2.45 thick: web 1.2 + pad 1.25. A thicker pad would only shorten the thread.

### 4.3 The boss and its thread (the lead's note C1)

**Geometry and fits.**
- Boss end to pad: 8.48 - 7.00 - 1.25 = **0.23**. With the wall at 8.48 +-0.05, the boss at 7.00 0 / -0.10 and the pad at 1.25 0 / -0.10: **0.18 to 0.48**. The ring therefore always closes on the walls, never on a pad.
- Thread engaged (lead-in 0.4 and the screw's 0.5 point not counted): **4.62 nominal; 4.02 at the least** (short screw, head sitting high, short boss).
- The screw can never bottom: tip to the end of the full thread **0.98 nominal, 0.34 at the least** (long screw, head sitting deep).
- Root radius R0.5 against the bay's 0.5 x 45 edges: **0.20 apart** nominal. Worst case (root R0.6, boss 0.15 out of place): still 0.02 apart, and the ring still drops flat on the walls (script section C, on the solids).

**Screw tension from the guide's grip** (long arm in the screw, turn by the short arm: 0.4 to 0.6 N m, target 0.5). Thread friction and the friction of the 90 degree head on its cone are counted:

| Torque, friction | Screw tension |
|---|---|
| 0.4 N m, dry (friction 0.25) | 309 N |
| 0.5 N m, friction 0.15 | 617 N |
| 0.6 N m, well greased (friction 0.10) | **1,059 N (the largest)** |

**Strength at that largest tension** (6061-T651: yield 276 MPa, shear 207 MPa; est., handbook values):

| What | Value | Against |
|---|---|---|
| What tries to open the joint: the tube under the ring / a flat drop of the lid | 15.5 N / 49 N per screw | Least tension 309 N: 6 times or more |
| Thread strip load of the boss at 4.02 mm (shear area 22.3 mm2) | **4,616 N** | 4.4 times the largest tension. The screw breaks first: 1.31 times an A2-70 screw (3,521 N), 1.90 times a 70 ksi screw (2,429 N). (Revision A's 6,900 N used too large a shear area) |
| Boss in tension beside the thread: net area 20.9 mm2 (the round boss of revision A: 9.8) | **51 MPa** | Yield 276 |
| Peak at the root radius R0.5 (stress concentration 1.75, est.) | 89 MPa | Yield 276. At R0.2 it would have been about 2.3 times the nominal stress |
| Hoop stress in the boss's thin sides | 40 MPa | Yield 276 |
| Shear round the boss root in the 2.0 plate | 27 MPa | Shear yield about 160 |
| Bearing on the hard stop beside the boss (22.6 mm2) | 47 MPa | Yield 276 |
| **The two screw circles differ by 0.05 mm on the radius** (the most the drawings allow). A countersunk head is a wedge: it then pushes each boss sideways with 245 N | 62 MPa of bending at the root; 113 MPa with the tension; **198 MPa peak** | Yield 276. This is why both circles carry +-0.05 |
| A boss bent sideways by its screw: first yield | 1,084 N across the channel, 1,606 N along it | Revision A's round boss: 530 N |

**On a gas flame** (rim 160 to 200 C; 245 C at the upper bound of r3's estimate):
- The aluminium grows more than the steel screw, so the clamp gets tighter: about +0.2 to +0.3 kN (est.). Largest hot tension 1,339 N.
- The boss then carries 64 MPa and the hard stop 59 MPa. 6061 that has been at 204 C for a very long time (10,000 h) still yields at 103 MPa: it holds.
- The thread strips at about 1,900 N at 204 C and about 1,050 N at 245 C (est., long-time values). So at the very top of the gas range the thread would creep until the tension falls to what it can carry. Cold again, 500 N or more is left (est.), ten times what tries to open the joint. Nothing breaks and nothing opens. This is one reason for the gentle grip. **Not measured: UNCONFIRMED.** After the first cooking on gas, the paper-strip check of step 7b+ is done again on the cold lid.

**The blind thread: is it a normal job?** A thread 6.5 mm deep in M3 is 2.2 diameters: ordinary. What is tight is the room behind it. With a pointed drill to 7.30 there are 0.80 mm (1.6 thread pitches) for the tap's lead: that needs a thread mill or a true bottoming tap. So the drawing also allows a **flat-bottomed hole to 7.90**: then there are 1.40 mm (2.8 pitches), which a normal blind-hole machine tap can do. The metal under the seen face stays 0.90 mm or more with the pointed drill and 1.05 mm or more with the flat bottom. JLCCNC has not been asked: UNCONFIRMED (drawing note in section 7; the check on arrival in 6.1 finds a short thread before anything is assembled).

### 4.4 The stop web: the ring cannot be fitted in a wrong place

Twelve hidden threads must meet twelve holes. With a plain channel you would have to find the place by looking through a screw hole. With the stop web you turn the ring clockwise until the twelve bosses touch the twelve webs. The script turns the boss on the solids: it meets the web after **0.25 mm** of travel past its place. The dia 3.4 hole lets the screw start there, and the countersunk heads then pull the ring back to the middle. Once the screws have centred the ring, every boss is 0.18 to 0.33 mm clear of its stop web (tolerances included): no boss is pinched.

Turned the wrong way, the ring runs 67 mm until a boss meets the back of the next web. It feels like the right stop, but no thread shows in the holes and no screw starts, so the mistake cannot be finished. The tape tick of section 6.1 makes it unlikely in the first place.

The stop webs also keep what r3's webs did: they tie the two thin walls together every 30 degrees and carry the top ring.

### 4.5 Mass and stiffness

| | r3 | r4 |
|---|---|---|
| Seat ring M-D02 | 189.2 g | **185.2 g** |
| Top ring M-D05 | 62.3 g | **68.7 g** |
| 12 screws | 7.8 g | **6.7 g** |
| **Rim metal and screws** | 259.4 g | **260.6 g: 1.3 g heavier** (limit +15 g) |

| Stiffness (est., thin-rectangle sections as `lid_rim.rim_numbers`) | r3 | r4 |
|---|---|---|
| Seat ring alone, out-of-plane bending, I | 494 mm4 | **479 mm4 (-3 %)**: the full-height web is 2.5 instead of 6.5 wide; the pad adds almost nothing. (The physics review measured 502 to 489 on cut faces: -2.6 %) |
| Screwed-up rim, bending, I (web, two walls, top ring) | 1,903 mm4 | **1,903 mm4** (unchanged section) |
| Screwed-up rim, twisting | Closed cell through the clamped joint and 12 screws | The same cell, the same 12 screws |
| Top ring between two screws (77.6 mm) if the tube pushes up 0.2 N/mm | 0.03 mm | **0.03 mm** (limit 0.15) |

### 4.6 A lid dropped on its rim (the lead's note C1)

- **Flat drop:** each thread sees 49 N at most. Nothing.
- **Drop on the band's edge from 0.9 m** (est., physics review): the aluminium edge dents 0.45 to 0.8 mm; the part of the blow that crosses the joint is of the order of 10 kN.
- **What the joint carries sideways before the first boss yields:** friction of the clamp plus twelve bosses: **about 18 kN** (est.; revision A's round bosses: 10 kN; r3's screws in shear: about 25 kN).
- **If it is exceeded:** the ring slips 0.25 mm, then the bosses lean on the walls over their whole height and the walls carry the rest. The bosses would be bent by a few hundredths of a millimetre. The screws still hold and the clamp is unchanged.
- The weak points in a drop stay those of r3: the 12.5 mm brim of 1.2 mm web and the glass's edge. Rule unchanged: **carry the lid by its head.**

---

## 5. Tolerances and fits by process

| Fit | Nominal | Worst case | How it is held |
|---|---|---|---|
| Boss in the channel, per side | 0.25 | **0.10** = 0.25 - 0.025 (channel face) - 0.025 (boss circle) - 0.025 (boss place) - 0.025 (hole place) - 0.05 (countersink on its hole; the screws centre the ring on the countersinks). The boss width 0 / -0.05 only helps | Channel faces dia 291.00 and 301.60 +-0.05; both circles dia 296.30 +-0.05; each feature within dia 0.05 of its place; countersink on its hole within 0.05 |
| The two screw circles against each other, on the radius | 0 | 0.05 | Both circles dia 296.30 +-0.05 (section 4.3: 198 MPa peak in the boss at 0.05) |
| Boss to its stop web, ring centred by the screws | 0.25 | 0.18 to 0.33 | Bay's round end and boss within dia 0.05 of their places |
| Boss end to pad | 0.23 | 0.18 to 0.48 | Wall 8.48 +-0.05; boss and pad toleranced one-sided |
| Root radius to the bay's broken edges | 0.20 (script) | 0.02 (root R0.6, boss 0.15 out of place) | Root R0.5 +0.1 / 0; bay edges 0.5 x 45 +0.1 / 0 |
| Boss wall round the thread | 0.90 | 0.80 | Boss width 4.80 0 / -0.05; thread in its boss within dia 0.05 |
| Screw in its hole | dia 3.4 for M3 | 0.2 per side | Clearance hole in machined aluminium (`fits.py` class X) |
| Head under the surface | 0.20 | 0.07 to 0.26 | Section 4.1 |
| Step between the top ring's outside and the band's outside | 0 | about 0.15 (est.): inside the 0.6 mm joint V | Both outsides dia 304.00 +-0.05; circles concentric with them within 0.05 |
| Clamp height | 8.48 | +-0.05 | Unchanged |
| Anodising | 8 to 15 um | On the threads: the shop gauges them after coating | [R9] |

---

## 6. Assembly: the new order

The rim is closed with the lid **upside down**, because the screws go in from below. Everything is first stacked the right way up, exactly as in r3, so gravity puts each part in its place.

**What keeps the glass, S2 and the tube in place while the lid is turned over:**
- **The tube S3** is wedged between the glass's edge, the gland wall and the gasket S2 as soon as it is pressed in (r3 step 6). Once the top ring lies on the walls it is in a closed cell and cannot leave.
- **The glass** is pressed onto S2 by the tube (about 85 N, est. [lid 4.1]) and cannot pass the top ring (opening 278 mm, glass 281 mm).
- **S2** is pinched between the glass's edge and the web.
- **The top ring** is the only loose part. Its twelve bosses in the channel stop it sliding or turning back; **four strips of tape** hold it down during the turn-over. Upside down in the bowl it carries only its own 69 g: the glass lies in the bowl, and the seat ring lies on the glass.

**One rule for every time the two rings are put together:** *the ring that is on top is turned clockwise, as you look down on it, until it stops. Like closing a jar.* It is the same rule whichever ring is on top (checked: turning the lid over swaps the rings and the direction together).

**The grip for every rim screw:** *put the long arm of the 2.0 mm key in the screw and turn by the short arm with thumb and forefinger. Stop when a firm push on the short arm no longer turns it.* That is 0.4 to 0.6 N m. **Never use the long arm as the lever:** it reaches 1.5 N m, and a stainless screw broken in a blind boss cannot be taken out at home.

### 6.1 Checks on arrival, before anything is assembled (no measuring tool)

| # | What | Pass |
|---|---|---|
| 1 | **Top ring alone, bosses up.** Look at the top face | No hole, no mark, no dimple over the twelve bosses |
| 2 | Run **one rim screw (only a flat-head 92125A128)** by hand into each of the twelve bosses until its head touches the boss end | The head touches the boss end at every boss. **A gap under the head means that thread is too short:** the part goes back to the shop |
| 3 | A screw that turns stiffly from the first turns (anodising in the thread): run it in and out twice with a trace of grease BP-51 | It then runs by hand. If not: the part goes back. Do not force it and do not use a hardened screw as a tap. You have no tap; re-tapping is the shop's job (drawing note) |
| 4 | **Dry fit of the two bare rings, upside down.** Lay the top ring face down on a towel, bosses up. Lower the seat ring onto it, walls down, so that the bosses drop into the channel. Turn the seat ring clockwise until it stops | It drops flat onto the top ring and stops within 30 degrees |
| 5 | Fit all twelve screws from above by hand; tighten with the grip above | Each runs in freely to its seat (about 9 turns) and ends in the middle of its countersink |
| 6 | **Paper strip:** try to push a strip of ordinary printer paper (0.1 mm) into the joint line from outside, all round | **It does not enter anywhere.** A hairline of light at the twelve small vents is normal |
| 7 | **Bank card:** stand the long edge of a bank card on the recess floor along the screw circle, over each head, a torch behind it. Then draw a fingernail across the head | **The card does not rock and no light shows under it on either side of the head. The nail does not catch.** (A ruler is no use here: it rests on the two lips, 1.2 mm above the heads) |
| 8 | Run a fingernail across the joint line outside | Ring and band feel like one surface (a step of 0.15 mm at most) |
| 9 | **Tape tick:** stick one short strip of masking tape across the joint line on the outside of the band and cut it along the joint with the knife | One half stays on each ring: they show where the top ring sits |
| 10 | Take the twelve screws out again; lift the rings apart | - |
| 11 | **The two pan-silicone sheets:** lay each on a printed page | The print does not show through. Each is flat, 2 mm thick, and a 350 mm circle fits on it |

Checks 2, 3, 5, 6 and 7 belong in the order guide's "complain to the shop within its time limit" list.

### 6.2 Steps (they replace steps 2 and 7 of [lid 11.2]; steps 3 to 6 stay)

| Step | What | Check |
|---|---|---|
| 2 | **S1 is only cut now, not bonded,** from the first of the two opaque sheets. (For the first cold fit checks it can be laid loose in the recess.) | Size as [lid 2.2] |
| 3 to 6 | As r3: join the tube; seat ring on the table, walls up; S2 on the web out to the wall; glass on S2; tube pressed down into the groove all round | As r3 |
| 7 | **Top ring on,** bosses down between the walls, **with the top ring's half of the tape tick 1 to 3 mm to the right of the band's half, as you face it.** Turn the ring clockwise (its near side moves to the left) until it stops: the two halves then line up. (Do not slide it a long way over the tube: it could drag the tube.) **Torch at the slit between ring and glass: the tube lies evenly all round under the ring; the ring's edge is an even 1 to 2.5 mm from the glass.** Then stick four strips of masking tape, each about 80 mm, a quarter turn apart, each **midway between two screw places**: from the ring's top face, down the band, round the brim's edge, onto the underside | The ring lies on the band all round. Seen from the side: no gap |
| 7a | **Turn the lid over:** hands at 3 and 9 o'clock, thumbs on the top ring, fingers under the brim. Set the dome down in the bowl stand (a bowl or pot 20 to 26 cm across with a folded towel) | It sits steady. Look through one screw hole with the torch: the thread hole is in the middle. (If you see bare metal, the ring was turned the wrong way or has crept: turn the lid back and repeat step 7) |
| 7b | A trace of grease BP-51 on the first threads of each screw (none on the head). **Twelve flat-head screws 92125A128, nothing else.** Start **all twelve** by hand for three turns or more before any is tightened, and do not hold the ring against its stop: it moves back a quarter of a millimetre as the screws pull in. Tighten in a star pattern in two rounds, with the grip above. Pull the four tape strips and the tick off | **Bank card and fingernail over every head** (check 7 of 6.1). **No gap in the joint line** |
| 7b+ | **Turn the closed rim the right way up onto the table** (it is screwed: nothing is loose). Torch at the slit: the tube lies evenly under the ring all round and is not pinched; ring to glass an even 1 to 2.5 mm. Push the glass sideways with a thumb. Paper strip at the joint line. Turn it back into the bowl | Tube even, glass does not move, the paper does not enter. **This is the last moment the tube can be put right without losing the pan silicone** |
| 7c | **Bond S1 over the heads.** Wipe the recess, the heads and S1 with isopropyl alcohol. Lay a **12 mm square of baking paper** on each head and put a small dot of RTV108 on top of each square. RTV108, about 8 to 10 g in all: **one bead 5 mm outside the inner lip, one bead 5 mm inside the outer lip, and a closed ring about 20 mm across round each paper square** (no sealant on the heads). Lay S1 in. Roll it down along both beads with a bottle. Then a board **at least 340 mm across in every direction** and **4 to 5 kg** on it. Bond a 30 mm offcut of the same sheet on the anodised test piece (section 7; if the shop sent none, skip this) | After 24 h the weight comes off and work goes on with the hub. **No heat for 72 h.** S1 stands 1.0 proud of the lips. After 72 h: try to lift S1's outer edge with a fingernail at three places: it does not lift |

Notes for the guide:
- The paper squares keep the sealant out of the hex sockets, so the screws can be undone later. The dot on top sticks each square to S1, not to the screw. The ring of sealant round each square closes the screw's hole off from the rest of the recess: water that gets into the band cannot creep under S1. For gas tests use squares of PTFE plumber's tape instead (baking paper browns above about 220 C; est.).
- If no tape is at hand, three screws can be started from below first: slide the lid until the rim overhangs the table's edge by 30 mm at a screw place, press the ring down there and start that screw with the key; do the same a third of a turn on, twice. Then turn the lid over.
- The tools are the ones r3 already names: 2.0 mm hex key, the bowl stand, board and weight, isopropyl alcohol, RTV108, grease BP-51, masking tape, baking paper; and from the house a bank card, a torch, a bottle, a strip of printer paper. No new tool.

### 6.3 Opening the rim later (new)

Needed only to change a broken glass, the tube or S2. **It uses up the pan silicone: the spare ring is cut from the second sheet. When the spare is used, order a new sheet.**

1. Cartridge and basket off. To change the glass or S2 the hub and its nut come off first (the reverse of [lid 11.2] steps 8 to 11). To change only the tube, the glass and hub can stay.
2. **Whole glass:** lid upside down in the bowl stand. **Broken glass:** gloves on; lay the rim face down on a folded towel (top ring down).
3. Lift S1's outer edge with a plastic spatula and peel it off all round. Expect it to tear.
4. Rub the old sealant off the recess with a plastic scraper and a cloth with isopropyl alcohol. No steel tool on the anodising.
5. Pick the twelve paper squares off. Undo the twelve screws.
6. **Whole glass:** hold ring and band together, turn the lid the right way up onto the table, lift the top ring off. **Broken glass:** lift the seat ring up and off; pick the edge pieces and the tube out; vacuum the groove and the channel.
7. Close it again as steps 3 to 7c, with the **new S1 from the second sheet** and 72 h of cure.

### 6.4 Use and cleaning (for the cook's page)

- Carry the lid by its head, not by the rim.
- The band is a closed, vented hollow. Water gets into it through the twelve small vents in the joint line when the lid is washed. **After washing, hold the lid upside down for five seconds:** the vents are then the lowest point and the water runs out. What stays boils off at the next use. The hollow is outside the food zone.
- The rim (anodised aluminium) is washed by hand; it does not go in the dishwasher, as r3.
- After the first cooking on a gas flame, when the lid is cold: the paper strip must still not enter the joint line.

---

## 7. JLCCNC: set-ups and drawing notes

**M-D02 seat ring (drawing issue C).**
1. "Anodise only (Type II), NO bead blasting. Colour: clear. Coating 8 to 15 um. Walls 1.2 x 8.48 high: keep flat." (as r3)
2. "NO THREADS in this part."
3. "Datum A: axis of the outside dia 304.00 +-0.05. Channel faces dia 291.00 +-0.05 and dia 301.60 +-0.05, concentric with A within 0.05."
4. "12 x dia 3.4 +0.1 / 0 THRU on dia 296.30 +-0.05 at 15 deg + 12 x 30 deg, each within dia 0.05 of its true position, circle concentric with A within 0.05. Same set-up as the channel and the 12 bays."
5. "12 x countersink 90 deg +-1 deg to dia 6.8 +0.1 / 0 from the underside (recess side), each concentric with its dia 3.4 hole within 0.05: pick the part up on the holes after turning it over."
6. "12 bays: full channel width; round end R2.65 centred on dia 296.30 at 14.5746 deg + 12 x 30 deg (1.10 before each hole), within dia 0.05; floor (pad) raised 1.25 0 / -0.10 above the web top, from the stop web to 4.0 past the hole's axis. TOP EDGES OF EACH BAY 0.5 x 45 deg, +0.1 / 0 (other channel edges 0.2)."
7. "Tops of the gland wall, the 12 stop webs and the outer wall in one plane, 8.48 +-0.05 above the web top (one facing cut)."
8. "Underside flat within 0.3 restrained: pressed on a flat plate by 12 loads of 10 N on the stop webs (ISO 10579-NR)."
9. Gland wall inner face dia 288.6 +-0.1, Ra 1.6; breather slots 3.0 x 0.3 intended (as r3).
10. "This part and M-D05 are a pair. Before shipping: M-D05 must drop into the channel with its 12 bosses and turn to the stop."

**M-D05 top ring (drawing issue C).**
1. "Anodise only (Type II), NO bead blasting. Colour: clear. Coating 8 to 15 um. Rinse the 12 blind holes well after anodising."
2. "TOP FACE IS THE SEEN FACE: no holes, no marks, no witness of the blind holes below. Even machined finish, Ra 1.6 or better."
3. "Datum A: axis of the outside dia 304.00 +-0.05."
4. "12 bosses on the underside, slot shape: 4.80 0 / -0.05 wide (radial) x 7.00 +-0.10 long (along the circle), round ends R2.40, 7.00 0 / -0.10 high; centred on dia 296.30 +-0.05 at 15 deg + 12 x 30 deg, each within dia 0.05 of its true position, circle concentric with A within 0.05. ROOT RADIUS R0.5 +0.1 / 0 ALL ROUND EVERY BOSS. End chamfer 0.3 x 45."
5. "12 x M3-6H blind from the boss ends, at the centre of each boss (within dia 0.05). FULL THREAD 6.5 MIN from the boss end. Tap drill dia 2.5, 118 deg point: its full diameter may pass the underside face of the plate by 0.30 MAX. If the tap needs more room, the hole may instead be finished FLAT-BOTTOMED dia 2.5, passing the underside face by 0.90 MAX. In every case 0.85 MIN of solid metal must remain under the top face. Thread mill, or bottoming tap with a lead of 2 threads or less. TAPER AND PLUG TAPS ARE NOT ACCEPTABLE. Lead-in 0.4 x 45. Please confirm the method in the quote."
6. "Threads to gauge after anodising: plug the threads, or re-tap. Acceptance: an M3 x 8 flat-head screw (head dia 6.0 x 1.7) must run in by hand until its head touches the boss end, at every boss."
7. Bore dia 278.0 +0.2 / 0, lower inner edge R0.5; thickness 2.00 +-0.05; flat within 0.5 (as r3). "Rough both faces before finishing either, to keep the ring flat."
8. "Rack marks on the bosses or in the bore only."

**Order remarks to add.**
- Stock for the top ring is now 10 mm plate (was 2 mm of a thicker plate); price estimate for two: about USD 90 to 190 (r3: 60 to 130; est., UNCONFIRMED until quoted). The seat ring loses its twelve tapped holes and gains twelve countersinks: price about as r3 (est.).
- "Please add one anodised offcut of the same plate, about 40 x 40 mm, from the same anodising batch" (the test piece for the sealant, step 7c). If the shop cannot, the fingernail test of step 7c is the check.
- Ask in the quote: the thread method of note 5; whether threads are plugged for anodising; the +-0.05 tolerances; the flatness of the top ring.

---

## 8. Closing sections

### 8.1 Parts new, changed, deleted

| Part | Status | What |
|---|---|---|
| **M-D02** seat ring | **changed** | No threads. 12 holes dia 3.4 on dia 296.30 with countersinks dia 6.8 from below; 12 pads (floor +1.25); 12 bays with their top edges broken 0.5; 12 stop webs 2.5 in place of the 6.5 webs; pocket ends moved. 185.2 g |
| **M-D05** top ring | **changed** | Unbroken top face; 12 stadium bosses 4.8 x 7.0 x 7.0 high, root R0.5, with blind M3-6H at their middle; no countersinks. 68.7 g |
| **BP-17** rim screws | **changed** | 12 x McMaster 92125A128 (M3 x 8 flat head, 18-8), from below, modelled from `bought/fasteners.py`. Replaces 12 x M3 x 10 ISO 10642 from the assortment kit |
| S1 pan silicone | same shape, **new requirement, new step** | **Opaque** sheet; **two sheets bought** (one spare ring); bonded last, over the heads; a consumable when the rim is opened. `part_style.py` names the sheet that is bought, in its true colour |
| S2, S3, M-D01 | unchanged | - |
| New part numbers | **none** | The rim needs no new part. (Baking paper, masking tape, a bank card and printer paper are household items.) |
| Deleted | **none** | The twelve tapped holes of the seat ring are deleted as features |

Purchase list: **two lines change.** BP-17: the rim screws leave the M3 assortment kit and become McMaster 92125A128, 1 pack of 100. Line 12: an opaque food-grade 2 mm sheet, quantity 2.

### 8.2 Parameter block (paste into `proto/cad/p1/params_r4_rim.py`; exact and final)

```python
KEY = "r4_rim"

R4 = dict(
    revision="B",                    # [R4_rim, revision B, closed 30 Nov 2026]
    screw_r=148.15,                  # [R4_rim 1] screw circle dia 296.30: the mid circle of the channel between the gland wall (r 145.5) and the outer wall (r 150.8), so the boss has 0.25 on both sides
    screw_pn="92125A128",            # [R13 2.3; brief 10.23] McMaster-Carr part number (page not opened from this machine: UNCONFIRMED); pack of 100, buy 1. The solid is bought.fasteners.solid(screw_pn, x, y, z_head_top, up=True): do not draw a screw here
    screw=("M3", 8.0),               # [R4_rim 3.3] 12 x 18-8 flat head hex drive, 8 long overall, from below. Not 10: its tip would end inside the 2.0 top ring
    head=(6.0, 1.7, 2.0),            # [R13 2.3, McMaster table] head dia, head height, hex key: must equal fasteners.get(screw_pn) (assert it)
    csk=(6.8, 0.1, 90.0, 1.0),       # [R4_rim 4.1] countersink in the seat ring's underside: dia at the face, its + tolerance, angle, angle +- tolerance. WRITTEN AS A NUMBER: fasteners.csk_seat() returns 6.40 for 0.2 under flush (it leaves out the head's 0.2 band). Head 0.20 under nominal, 0.07 to 0.26 with every tolerance
    hole_d=3.4,                      # [fits.py class X] through hole for M3 in machined aluminium, +0.1 / 0
    pad_h=1.25,                      # [R4_rim 4.2] channel floor raised by this at each screw: 1.2 web + 1.25 = 2.45 of metal = 1.70 cone + 0.75 plain hole
    pad_tol=(-0.10, 0.0),            # [R4_rim 4.3] one-sided: the boss must never land on the pad
    bay_len=4.0,                     # [R4_rim 2] pad and bay reach this far past the screw's axis (counter-clockwise), where the pocket's round end begins (its centre is at bay_len + 2.65): 1.44 of metal between countersink and pocket
    bay_cw_end=-1.10,                # [R4_rim 2; rev B] centre of the bay's clockwise round end (R2.65), mm along the screw circle from the screw's axis (minus = clockwise = smaller angle; -0.4254 deg). It equals the centre of the boss's clockwise round end: the boss stops 0.25 past its place
    bay_break=0.5,                   # [R4_rim 3.1; rev B] 0.5 x 45 (+0.1 / 0) on the top edges of each bay's outline (both walls and the stop web's bay face): the boss's root radius clears them by 0.20. All other channel edges keep rim_pocket_break 0.2
    stop_web=2.5,                    # [R4_rim 4.4] full-height web at mid-channel on the clockwise side of each bay: from 3.75 to 6.25 mm before the screw's axis. Replaces rim_web_min 6.5
    pocket_ends=(6.65, 8.90),        # [R4_rim 2; rev B] centres of each lightening pocket's two round ends: mm after one screw's axis (bay_len + 2.65), mm before the next (1.10 + 2 x 2.65 + stop_web). 2.572 deg and 3.442 deg
    boss=(4.8, 7.0, 7.0, 0.3, 0.5),  # [R4_rim 3.2; rev B] STADIUM boss on the top ring's underside: width across the channel, length along the screw circle (round ends R2.4 centred 1.10 either side of the screw's axis), height, end chamfer, root radius ALL ROUND (brief 10.15)
    boss_w_tol=(-0.05, 0.0),         # [R4_rim 5; rev B] width 4.80 0 / -0.05: least wall round the thread 0.80
    boss_h_tol=(-0.10, 0.0),         # [R4_rim 4.3] height one-sided
    boss_R_tol=(0.0, 0.1),           # [R4_rim 5; rev B] root radius R0.5 +0.1 / 0
    boss_pad_gap=0.23,               # [R4_rim 4.3] 8.48 - 7.00 - 1.25; 0.18 to 0.48 with the tolerances: the ring always closes on the walls (brief 10.18 item 2: metal on metal)
    thread=("M3-6H", 6.5, 7.3, 2.5, 0.4),   # [R4_rim 3.2] blind thread at the middle of the boss: full thread from the boss end (at least), depth of the 118 deg tap drill's full diameter (at most; = 0.30 inside the plate), tap drill dia (the hole is MODELLED at this size and depth, with its point), lead-in chamfer
    thread_flat_bottom=7.9,          # [R4_rim 4.3; rev B] drawing only: a flat-bottomed hole dia 2.5 is allowed to this depth from the boss end (0.90 inside the plate). Not modelled
    floor_min=0.85,                  # [R4_rim 3.2; rev B] solid metal that must stay between the hole's deepest point and the top ring's seen face (0.95 as modelled; 0.90 with a 1.95 plate)
    engage=(4.62, 4.02),             # [R4_rim 4.3] thread engaged, nominal / least: for the check, not a model input
    tol=dict(circle_d=0.05,          # [R4_rim 5; rev B] drawings: both circles dia 296.30 +-0.05 (holes and countersinks; bosses and threads)
             place_d=0.05,           # each hole, boss and bay end within dia 0.05 of its true place
             csk_on_hole=0.05,       # each countersink concentric with its hole
             channel_face_d=0.05,    # channel faces dia 291.00 and dia 301.60, each +-0.05
             thread_in_boss_d=0.05), # thread concentric with its boss
    torque_Nm=(0.5, 0.4, 0.6),       # [R4_rim 6] target, least, most: "long arm of the key in the screw, turn by the short arm" (est.). Largest screw tension 1,059 N
    s1=dict(opaque=True, sheets=2, sheet_min=(350.0, 350.0), t=2.0, rated_C=200.0),   # [R4_rim 3.4; rev B] pan silicone: opaque (red as modelled, or black), food grade; two sheets, the second is the spare ring
    s1_beads=(129.0, 158.0),         # [R4_rim 6.2 step 7c; rev B] radii of the two RTV108 beads (the middle bead of revision A is gone)
    s1_head_ring=(20.0, 12),         # [R4_rim 6.2 step 7c; rev B] a closed ring of RTV108 of this diameter round each of the 12 paper squares (not modelled)
    head_mask=("baking paper", 12.0),   # [R4_rim 6.2] a 12 mm square over each head before S1 is bonded, so the hex sockets stay clean (not modelled)
)

OVERRIDE = dict(
    boss_r=148.15,                   # [R4_rim 1] was 148.0. Screw and boss circle
    top_hole_pcd=296.30,             # [R4_rim 1] was 296.0 (= 2 x boss_r)
    rim_screw=("M3", 8.0),           # [R4_rim 3.3] was ("M3", 10.0)
    rim_web_min=2.5,                 # [R4_rim 4.4] was 6.5 (the web carried the thread); now the stop web. NOTE: lid_rim.pocket_half_angle() must not be used any more: the pocket's two ends differ (R4["pocket_ends"])
)

SUPERSEDED = {
    "boss_r (lid boss_r)": "screw circle r 148.15, the middle of the channel, so that the top ring's bosses have equal room to both walls [R4_rim 1; brief 10.18 item 2]",
    "csk": "no countersink in the top ring any more; the countersink (dia 6.8) is in the seat ring's underside [R4_rim 4.1; brief 10.18 item 2]. P['top_csk_d'] and P['top_hole_d'] are unused in r4",
}
```

How the model builds the two rings (the script's functions show it line by line):
- **Seat ring:** the r3 profile revolved; cut 12 pockets (floor z -69.8, round-end centres at +6.65 mm after screw k and 8.90 mm before screw k+1, edge break 0.2); cut 12 bays (floor z -68.55, round-end centres at -1.10 and +6.65 mm from the screw's axis, edge break 0.5); cut 12 countersinks dia 6.8 x 90 deg with dia 3.4 holes from z -71.0; cut the 12 breather slots as r3.
- **Top ring:** the r3 profile revolved, with no hole; fuse 12 stadium bosses (arc slot on r 148.15, half width 2.40, end centres at -1.10 and +1.10 mm, from z -68.32 up into the plate, end chamfer 0.3); roll R0.5 on the 48 root edges; cut 12 blind holes dia 2.5 x 7.30 with a 118 deg point and a 0.4 x 45 lead-in on the screw axes.
- **Screws:** `fasteners.solid("92125A128", x, y, -70.80, up=True)` at r 148.15, 15 + 30k deg.
- **S1:** unchanged solid; its colour and the name of the bought sheet follow the purchase list once line 12 is ruled.

### 8.3 Checks the model must pass

Rows 23 to 36 are new in revision B: one for every accepted review finding, so that it cannot come back.

| # | What is measured (on the solids unless stated) | Limit |
|---|---|---|
| 1 | Seat ring, top ring, each screw: valid, one solid; re-imported from STEP valid, no face lost, volume within 20 parts in a million | true |
| 2 | Seat ring r4 against r3 with the channel (r 145.5 to 150.8 above the web top, plus the edge breaks to 0.5), the 12 countersinks and the 12 old tapped holes removed from both: difference of volume, of surface, of centre of mass | 0.05 mm3, 0.5 mm2, 0.0001 mm |
| 3 | Top ring: its top face is one face whose only inner edge is the bore | 1 face, 1 inner wire |
| 4 | Top ring plate above z -61.32 against the r3 plate with its 12 countersinks filled, less the 12 hole ends | within 0.5 mm3 |
| 5 | Top ring on seat ring: common volume | 0.02 mm3 or less |
| 6 | Boss end to pad | 0.23 +-0.005 nominal; with the drawing tolerances 0.18 to 0.48 (stated) |
| 7 | Boss to the nearest wall or stop web, boss in its place | 0.20 or more (0.25) |
| 8 | Root radius R0.5 to the bay's broken edges, boss in its place | 0.15 or more (0.20) |
| 9 | Top ring turned clockwise on the solids until it touches: travel past its place | 0.20 to 0.30 |
| 10 | Head top under the seat ring's underside, with the head of `fasteners.py` (6.0 x 1.7) | 0.20 +-0.01 nominal; by calculation 0.07 to 0.26 over the tolerances; never proud |
| 11 | Screw against the seat ring (head 0.02 off its cone): common volume | 0.02 mm3 or less |
| 12 | Screw against the top ring: the common volume is the thread only (major dia 3.0 in the dia 2.5 hole); nothing outside the cylinder dia 3.0 | about 11 mm3; 0.02 mm3 or less outside |
| 13 | Thread engaged, nominal / least | 4.5 or more / 3.6 or more |
| 14 | Screw tip to the end of the full thread, nominal / least | 0.3 or more / 0.15 or more |
| 15 | Solid metal between the blind hole and the top face: over the full diameter / over the drill point / over the point with a 1.95 plate | 1.5 or more / 0.9 or more / 0.85 or more |
| 16 | Metal between a countersink (at dia 6.9) and: the nearest pocket; the gland's floor corner; the brim's top | 0.8 or more each |
| 17 | Boss wall round the thread, least (boss 4.75, thread major 3.10, 0.025 off-centre) | 0.80 or more |
| 18 | S1, S2, S3, glass against the r4 rings: common volume; glass to top ring distance | 0.02 mm3 or less; as r3 (2.05) |
| 19 | Rim metal and screws, r4 less r3 | +15 g or less (expected +1.3 g) |
| 20 | Hex key 2.0 from below along each screw axis, lid upside down, S1 off: free path | free |
| 21 | Looks (brief 10.18 item 1): rendered from above, from the side, from below with S1 on **and S1 drawn opaque in the colour that is bought** | no head, hole or boss visible |
| 22 | The eleven glass cases of `lid_checks.py` L1 and the 19 rows of L7 that still apply | all ok, values as r3 |
| 23 | Boss: a stadium 4.80 x 7.00 with the thread at its middle; net section beside a dia 3.10 thread | 20.5 mm2 or more (20.9) |
| 24 | Root radius on all 48 root edges of the 12 bosses | R0.5 on every one |
| 25 | Worst case on the solids: root R0.6, all bosses 0.15 out of place radially (both ways): common volume with the seat ring; root to the broken edge | 0.02 mm3 or less; more than 0 |
| 26 | At the stop (0.02 before contact): the top ring's root radius against the stop web's edge: common volume | 0.02 mm3 or less |
| 27 | Hard-stop land left on the wall tops beside a boss: gland wall / outer wall | 0.35 or more each (0.55 / 0.41 measured; 0.5 / 0.4 flat) |
| 28 | Boss to wall per side with the drawing's tolerances (calculation, section 5) | 0.10 or more |
| 29 | The model's `tol` values are the ones on the two drawings (circle +-0.05, place dia 0.05, countersink on hole 0.05, channel faces +-0.05, boss width 0 / -0.05, root R +0.1 / 0, bay break +0.1 / 0) | read on the drawings: every one present |
| 30 | The rim screws are `fasteners.solid("92125A128")`; the countersink is the number 6.8, not `csk_seat()` | true |
| 31 | Drawing M-D05 note 5 as section 7: depth from the plate's underside (0.30 / 0.90), floor 0.85, "taper and plug taps not acceptable", acceptance by the flat-head screw | read on the drawing |
| 32 | Arrival check 2 by calculation: tip of a rim screw run into a bare boss, nominal / long screw; full thread it needs | 6.45 / 6.74; 6.5 or less (6.24) |
| 33 | Thread strip load at the least engagement with the standard shear area, against the largest screw tension at 0.6 N m | 3 times or more (4.4) |
| 34 | Boss tension stress at the largest tension, cold / hot on gas | 92 MPa or less / 103 MPa or less (51 / 64) |
| 35 | Purchase list: line 12 is an opaque sheet, quantity 2; BP-17 is 92125A128, 1 pack | read on the list |
| 36 | Guide `ASSEMBLY.md`: the grip (short arm), the bank card, the paper strip, step 7b+, the tape tick, "only the flat-head rim screws", the sealant rings, the board of 340 mm and 4 to 5 kg, the spare ring, the five-second drain | every one present |

### 8.4 Changed assembly, use and service steps

Section 6: the checks on arrival (6.1); steps 2, 7, 7a, 7b, 7b+, 7c (6.2); opening the rim later (6.3); use and cleaning (6.4). The guides (`proto/guide/ASSEMBLY.md`, `CLEANING.md`) take them over; the 72 h cure of S1 now comes after the rim is closed.

### 8.5 Risks, and what is UNCONFIRMED

| # | Risk | What removes it |
|---|---|---|
| 1 | **A blind thread is too short** (the shop uses a plug tap): the screw bottoms and its head stands proud | Drawing note 5 (method named, plug taps forbidden, flat-bottomed hole allowed) and note 6 (acceptance by the screw). Arrival check 2 shows it on the bare ring, as a gap under the head. Then the part goes back. Last resort at one boss: an M3 x 6 screw (McMaster 92125A126) still engages 2.6 mm, which carries the rim's small loads (est.) |
| 2 | **Anodising makes the threads tight** | Drawing note 6. Arrival check 3. No forcing, no home re-tapping |
| 3 | **The rim can only be opened by peeling S1** | The dry fit; step 7b+ before S1 is bonded; one spare ring (the second sheet); procedure 6.3 |
| 4 | **A screw broken by too much torque** in a blind boss: it cannot be removed at home | The grip (short arm as the lever: 0.6 N m at most). The screw breaks at 2.4 kN or more; the grip gives 1.1 kN at most |
| 5 | Sealant in a hex socket | Paper squares (step 7c) |
| 6 | The top ring is not flat after machining from 10 mm plate | 2.0 thick and 13 wide: twelve screws pull it flat; "flat within 0.5" and "rough both faces first" on the drawing; the paper-strip check allows 0.1 mm |
| 7 | Water gets into the channel through the breather slots and stands round the screws | Stainless screws; the five-second drain (6.4); the sealant ring round each head keeps it from creeping under S1 |
| 8 | A boss is bent or knocked when the bare top ring is handled | 4.8 x 7.0 x 7.0 in 6061: first yield at 1.1 kN sideways. Store the ring bosses up |
| 9 | Twelve soft spots in S1 over the heads on the 12 in pan's seat line | Hollows 6.8 across and 0.26 deep at most under 2 mm of solid silicone: no leak expected (est.); the rim leak is measured in every air test anyway |
| 10 | A wrong screw (socket head, or a flat head with a larger head) | "Only 92125A128" in the guide; the bank card finds a proud head |
| 11 | On a gas flame at the top of its range the thread creeps and the clamp relaxes | Gentle grip; 500 N or more left (est.); paper-strip check after the first gas cooking |

**UNCONFIRMED:**
1. McMaster 92125A128: the page was not opened from this machine. Head 6.0 x 1.7 and the pack of 100 are from a search snippet of McMaster's table [R13]. Open the page, compare head diameter and height, and read the tensile strength. If the head is larger than dia 6.0, the countersink must be reviewed before the order.
2. JLCCNC: the blind M3-6H as note 5 (thread mill, bottoming tap or flat-bottomed hole), threads after anodising, the +-0.05 tolerances on dia 291 to 304, picking the part up on the holes for the countersinks. Ask with the quote.
3. JLCCNC's price and the flatness of the top ring made from 10 mm plate.
4. **An opaque, food-grade, 2 mm solid silicone sheet rated 200 C or more:** no listing has been confirmed. The purchase-list engineer finds it.
5. That RTV108 releases from baking paper and that the paper squares stay put while S1 is laid in: try it on the 30 mm offcut first.
6. The force with which the tube holds the glass on S2 (85 N, est. [lid 4.1]) has not been measured; the turn-over does not depend on it (the glass lies in the bowl).
7. The strength numbers of section 4.3 use handbook values and estimated stress concentration factors; no finite-element run was made. The hot values are for 10,000 h at temperature (cautious).

### 8.6 Decisions (closed)

The lead accepted the eight recommendations of revision A's section 8.6. The reviews confirmed them, with these corrections:

| # | Recommendation of revision A | State in revision B |
|---|---|---|
| 1 | M3 x 8, McMaster 92125A128 | Stands. Thread strip load corrected to 4.6 kN; the screw still breaks first |
| 2 | Countersink dia 6.8 +0.1 / 0 | Stands, for the bought head only; angle 90 +-1 deg and concentricity 0.05 added |
| 3 | Screw circle dia 296.30 | Stands, with +-0.05 on both parts |
| 4 | Stop webs | Stand; moved 1.10 mm clockwise with the longer boss |
| 5 | Tape for the turn-over | Stands; a tape tick added |
| 6 | S1 a consumable when the rim is opened | Stands. **Corrected: one ring per 500 x 500 sheet, so two sheets are bought** |
| 7 | Paper squares over the heads | Stand; a sealant ring round each replaces the middle bead |
| 8 | Purchase list: one line changes | **Corrected: two lines change** (BP-17 and line 12: opaque, quantity 2) |

What still needs the lead's word is in `R4_rim_closing.md`, section "For the lead".

---

## 9. Files

| File | What |
|---|---|
| `proto/docs/r4/R4_rim.md` | This definition, revision B, closed |
| `proto/docs/r4/R4_rim_closing.md` | Every review finding with its decision; points for the lead; what nobody has confirmed |
| `proto/docs/r4/R4_rim_review.md`, `R4_rim_review_physics.md`, `R4_rim_review_hands.md` | The three reviews of revision A |
| `proto/docs/r4/lid/rim_r4_check.py` | Builds the r4 rim (revision B) on the r3 model and prints the 66 rows |
| `proto/docs/r4/lid/rim_r4_numbers.json` | Its results |
| `proto/docs/r4/lid/rim_r4_sections.png` | Five cuts through the solids |
| `proto/docs/r4/lid/r4_lid_lib.py` | Helpers for the pictures (unchanged) |

Note for the model engineer: the script compares r4 with "r3 as `lid_rim.py` builds it today". Once `params_r4_rim.py` carries the OVERRIDE block, `lid_rim.py` no longer builds r3, and the model's own check module (the rows of 8.3) takes over from this script.
