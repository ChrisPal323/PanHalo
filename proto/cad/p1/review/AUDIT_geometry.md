# P1 CAD package: geometry audit by measurement

Date: 29 November 2026. Scope: every made part of `proto/cad/p1/` as it stands after the review job (28 Nov, 20:48), the 80
exported STEP files in `out/step/` and the assembly STEP `out/P1_assembly_r2.step`. Rules: R1 section 6 (JLC processes),
R9 section 0, brief 10.12 to 10.14. **This audit changed no model file.** It only measured. The fixes it proposes are for
whoever does the appearance and repair work of brief 10.14.

Script: `review/audit_geometry.py` (with `review/geom_tools.py`). Numbers: `review/audit_out/*.json`. Pictures:
`review/audit_geometry_png/` (sections in the r-z plane and flat-shaded close-ups, no ray tracing). Re-run:

    cd proto/cad/p1 && python3 review/audit_geometry.py parts holes pairs outside text access pictures asm

(`--cache DIR` reads the parts from BREP files instead of building the package; the package build takes about 1 min.)

## Plain summary for the founder

- **Every exported STEP file opens, is a valid solid and has the same volume and position as the model** (0.004 % or
  less). Two places really are broken: **the head shell M-G01 is three bodies**, because two of the battery-pocket ribs
  float 0.5 mm above the floor and print as loose sticks (G-1). **The hub cup M-FW03 has a tube 0.01 mm thick** round the
  motor-shaft bore, which no machine can make (G-4).
- **The "hex holes" on the drum top are the four nut pockets of the collar.** They open at the bottom of four bosses that
  hang under the collar. The bosses are cut off flat at the collar's edge, and there is a crack up to 0.5 mm under each one.
  You can see the nuts from under the head (G-2, picture `T01_collar_boss_closeup.png`).
- **Both "LOCK" texts are upside down.** The raised one on the drum top reads the right way only from the far side of the
  lid, not from the cook's side. Its arrow also floats 0.02 mm above the skin (G-3). The engraved one on the cartridge cap is
  turned the opposite way to what its code says (G-16).
- **The see-through top comes from the export, not just from the part.** `export.py` gives the polycarbonate top ring 80 %
  opacity, and it gives the pleat pack 35 % opacity because its material name contains "glass". It colours parts by which
  half they belong to, not by what they are made of, so black parts show silver, steel parts show black and every bought part
  shows purple. Part names carry a list number, as in "M-T01_drum-top_32", and the three groups show as bare numbers (G-22,
  G-23).
- **No parts overlap that should not.** Every overlap found is one the design intends: threads, crush ribs, squeezed rubber,
  mated plugs. The outside of the head and the drum is flush and its gaps are even. The rim is a 2 mm plate standing on 12
  posts with an 8.5 mm open slot under it (G-25), which ruling 10.14 item 4 already asks to close.
- **The finger room under the head is smaller than ruling 10.14 item 3 says it should stay** (12 mm deep, at least 8 mm
  high). In the model it is at least 8 mm high only for the outer 5.7 mm (G-26). The collar redesign has to make that room.
- 26 findings: 1 blocker, 13 major, 12 minor. 15 are in the upper half, 8 in the lower half, 1 in both and 2 in the
  assembly file.

Severity: **blocker** = the order fails or the part is wrong as made; **major** = against a process rule or ruling 10.14,
or it will look wrong, or a maker will query it; **minor** = small, fix while the file is open.
Tags: (est.) estimate; UNCONFIRMED not checked by anyone.

## Findings

| ID | Sev. | Half | Part | What (measured) | Fix |
|---|---|---|---|---|---|
| G-1 | blocker | upper | M-G01 head shell | **3 bodies, in the model and in the STEP.** The two -x pocket ribs (x -18.5 to -8.5, y ±17.75 to ±18.75, z 38.51 to 44.50, 59.9 mm3 each) are loose. They sit 0.51 above the recess floor (z 38.00) and 0.51 from the shell. The two -x end stops (x -22 to -21, y ±10 to ±16.5) hang on about 0.3 mm2 each (calc) beyond r 27 and float 0.51 above the recess for the rest. Cause: `puck_head.build_shell` fuses ribs and stops from z 37.95, then cuts the recess (dia 54, z 38.00 to 38.51) after the fuse. | Cut the recess first, then fuse the ribs and stops down to the recess floor (or run them to z 37.95 after the cut). End the recess cut at z 38.50, not 38.51. Check that the shell is 1 body. |
| G-2 | major | upper | M-T01 drum top, collar | **The "hex holes".** Four hex pockets (AF 5.8 x 2.9) open downward at z 32.5, in bosses dia 9 that hang 2.0 under the collar. Each boss is cut flat at r 35.0, the collar's edge. The boss top (z 34.5) lies under the collar cone for r > 33.25, leaving a wedge crack 0 to 0.5 high, open on the outside face (ray gap 0.052 at r 33.4). The pocket's outer wall is 0.70 thick (r 34.3 to 35.0, MJF rule 1.0). The nuts can be seen from under the head. Under the bosses the finger room is 5.2 to 5.7 high (G-26). Pictures: `T01_collar_boss_section*.png`, `T01_collar_boss_closeup.png`. | Ruling 10.14 item 3: make the bosses whole and blended, rising into the collar to its top. Put the nuts in from above, where the head floor covers them, or into a closed pocket entered from the side under the head. Walls at least 1.0. Keep the bosses off the grip sides. |
| G-3 | major | upper | M-T01 drum top, LOCK | **The raised LOCK reads upside down for the cook.** By geometry: the letters run from L at 256.2 deg to K at 248.3 deg, towards -x for a cook at -y. The L's area centre lies to the right of and above its box centre (+0.095, +0.150), so the text is turned 180 deg, not mirrored. Picture `T01_LOCK_from_cook.png`. The arrow points clockwise, which is right for the drum's clockwise lock. **The arrow's shaft floats:** its underside is at z 26.63 and the skin at r 51 is at z 26.607, so there is a 0.018 to 0.029 crack under a shaft 0.8 wide and 0.22 thick. It joins only through the head and the text. The letters stand 0.30 high and the shaft is 0.8 wide, under the MJF 1.0 wall (embossed detail, est. at least 0.5 x 0.5). | Turn the text 180 deg so that it reads left to right from -y. Place the arrow so that it reads with the text, still pointing clockwise. Embed the strokes 0.1 into the skin all along: build them from the crown surface down, not from a flat z. Strokes at least 0.5 high and 0.6 wide (est.). |
| G-4 | major | upper | M-FW03 hub cup | **A free-standing tube 0.01 thick and 0.3 tall** round the 1.50 H7 shaft bore (r 0.75 to 0.76, z 14.5 to 14.8). The recess cut (dia 9 x 0.3) subtracts `cylinder(rb + 0.01)` from itself. Sliver face 0.047 mm2. Also, at x ±2.5 the bell-screw countersinks cut into the bore's lower mouth, so the bore is only 0.85 long on those sides (the notes say so). Picture `FW03_bore_section.png`. | Let the recess cut reach the bore (no collar), or keep a real collar at least 0.8 wall (r 0.75 to 1.55). Say on the drawing which length of bore is the H7 length. |
| G-5 | major | upper | M-G05 spreader plate (laser-cut 0.5) | The four dia 9 boss holes meet the kidney windows with a **0.01 web and two 8.7 deg spikes** at each place (r 26.5, x ±14.2, y ±22.4). Other webs are under the sheet thickness: 0.29 to 0.36 between boss holes and post notches (4 places), 0.34 between rib-slot ends and the plate's edge (2), 0.49 (2). | Merge each boss hole into its window with R at least 0.5 in the corners, or move them apart. Make every web at least 0.5 (the thickness, est. rule for laser cutting). |
| G-6 | major | upper | M-FW01 lower drum, sleeve snap hooks | Each of the 3 hook legs (r 38.65 to 39.60, 0.95 thick) stands **0.05 from the deck land** (r 38.60) over z 9.5 to 10.2. MJF fuses that slit (static clearance 0.2 to 0.4, moving 0.6, R1 6.1). The catch is 0.35 tall (z 8.10 to 8.45) and the leg 0.95 thick, both under the 1.0 wall. There is 0.15 radial between the sleeve's flange and the leg, and the catch overlaps the flange by 0.25. As printed the hooks are rigid, so the snap depends on the sleeve's flange bending (strain not checked). Picture `FW01_snap_hook_section.png`. | Gap at least 0.6 between leg and land, leg at least 1.0, catch at least 0.6 tall with a lead-in chamfer. Check the snap strain (3 % or less) on whichever part flexes. |
| G-7 | minor | upper | M-T02 hat | The blind M3 holes in the 3 posts (tap drill 2.5 down to z 26.1) leave **0.60** to the flange's underside (z 25.5), against the 0.8 rule. A 118 deg drill point (0.75 deep) breaks through. The fan-board screw's tip is at z 27.15. Picture `T02_post_section.png`. | Hole 3.5 deep, with "drill 4.0 including the point, thread 3.0" on the drawing. That leaves 1.6 under the hole. |
| G-8 | minor | upper | M-FW05 clamp ring | The dia 4.0 countersinks on PCD 34, in a ring r 14.6 to 19.3, leave lands of **0.30 outside and 0.40 inside** (rule 0.8). The cone runs out through the 1.0 ring's underside, so the hole there is 2.4, not 2.2. Reading P-7 accepted thin lands. | Ring OD to dia 40.0 if the wheel allows it (check the 1.4 to the drum top), or put the land widths on the drawing as accepted. |
| G-9 | minor | upper | M-FW02 wheel | Below z 17.3 each of the 11 blades starts at the cylinder r 29.8 with a **27 deg knife edge and a fin 0.02 thick**, 2.9 tall, beside the shroud lip (picture `FW02_blade_lip_section.png`). The blade tips reach r 40.05, past the wheel's r 40.00, leaving sliver faces 0.048 wide at the back plate and a 0.024 crack under each tip at the shroud's R0.3 edge. MJF rounds this off (est. sharpest edge 0.3 to 0.5): ragged edges. | Trim the blades at r 40.00. Start the lower part of each blade at the lip's inner face (r 29.6) with a radius, not at a cylinder that cuts the blade at a slant. |
| G-10 | minor | upper | M-G01 head shell | The walls of the M2 nut slots in the 4 posts are **0.815** (z 47.0 to 48.9; MJF 1.0). The recess cut nicks the 4 floor bosses: a sliver 0.04 deep and 0.51 tall at r 27.0 (sliver faces 0.03 wide). | Post dia 8.0, or slots turned so that the walls are at least 1.0. Recess r at most 26.9, or bosses fused after the recess cut (with G-1). |
| G-11 | major | upper | M-G01 USB-C port | The port is a **plain rectangular notch 13.7 x 7.6** (z 45.2 to 52.8, x ±6.85), open into the ring's shadow line. It is centred on the socket: the receptacle is x ±4.47, z 47.5 to 50.8, centre 49.2 against the notch's 49.0. The socket's mouth is 2.0 behind the outside face (y 38.0, wall r 38.5 to 40). There is no cover. Picture `G01_USB_notch_back.png`. | Ruling 10.14 item 2: a stadium opening (about 13.0 x 7.0 for a plug's overmold, max 12.35 x 6.5 per the USB-C spec, est.), centred on z 49.2, closed above by a wall at least 1.0 under the shadow line, with a tethered flush cover. |
| G-12 | minor | upper | M-G03 button cap | The corners of the tab legs stand 0.025 outside the cap's edge (r 23.7) between z 53.40 and 53.45, leaving 6 sliver faces 0.008 wide and edges 0.025 to 0.05 long. | Keep the legs inside r 23.6. |
| G-13 | minor | upper | M-T01 drum top, small edges | Edges 0.010 long where the bosses' bottoms (z 32.5) meet the neck's R5 fillet (8 edges), and one at the column stub's top at 125 deg (z 25.14). | Goes away with G-2. Stub top: run it 0.3 into the skin all round. |
| G-14 | major | lower | M-C04 filter frame, comb bars | At the 4 bar ends the end cut stops at r 69.19, 0.01 short of the wall's inner face (r 69.20). That leaves **walls 0.018, cracks 0.051, 26 deg knife edges and sliver faces 0.0098 wide**. The bars join the wall only through a 0.3 overlap (bars built to r of 69.5). The last tooth at each bar end is 0.30 to 0.35 wide (rule 0.8), and the notch bottoms are 0.6 wide, which needs a cutter of 0.6 or less, finer than R1 6.3's R0.5 corners. Picture `C04_bar_end_section.png`. | Run the end cut into the wall's face (to r 69.25) or stop it 0.8 short. Give the last tooth at least 0.8 or remove it. Notch bottom 1.0 wide, or ask JLCCNC for a 0.5 cutter (UNCONFIRMED). |
| G-15 | major | lower | M-H01 hub, annulus ribs | The 6 ribs over the fresh-air annulus end at r 42.2 against the partial R3 at the sleeve's mouth. That leaves a **V-crack 0.62 deep** (z 2.58 to 3.20, 0 to 0.3 wide) at each rib end, in the slot inlet (air path). No cutter makes the bottom of a V like that, and dirt collects in it. Pictures `H01_r42_zoom_30deg.png` (rib) and `H01_r42_zoom_0deg.png` (between ribs). | Run the ribs to r 43.0 or more, so that they end inside the R3 solid, or blend them with R0.5 or more. |
| G-16 | minor | lower | M-C01 cap, engraving | **The engraved LOCK is turned 180 deg to what the code says** ("top towards the axis"). By geometry the letters run from L at 183.4 deg to K at 177.1 deg (towards +y at the 180 deg mark), with the letter tops outward. It reads the right way only from across the lid, and against its arrow (text towards -theta, arrow towards +theta). Strokes come within 0.002 to 0.003 of each other, and lands between strokes are 0.24 to 0.43. A 0.2 to 0.3 engraving cutter merges them. Also: the land relief is cut from 0.01 under the land, leaving a step 0.01 high (sliver face at z -20.40). The cord groove leaves a lip 0.1 x 0.7 under each of the 3 keys (picture `C01_key_section.png`). | Turn the text 180 deg (tops to the axis, reading with the arrow). Space the letters at least 0.5 apart, or use a single-line engraving font 3.5 to 4 high. Cut the relief from z -20.40. Key underside flush with the groove's top. |
| G-17 | minor | lower | M-C02 nozzle ring | A **V-crack 0.05 x 0.05 at the nozzle crest** (r 75.45 to 75.50, z -16.57 to -16.61) at each of the 12 places between ribs: the crest point (r 75.5) sits outside the wall above it (r 75.45). The lip is 0.82 thick measured square to its face (machined-plastic rule 1.5): this is known and accepted, the lid finish job's thin-lip note. | Put the crest point and the wall on the same r. Leave the lip as accepted. |
| G-18 | minor | lower+upper | Milled parts, inside corners | **Sharp vertical inside corners** (no radius modelled), which a cutter cannot make. R1 6.3 asks for R0.5 or more. Counts: M-D02 24 (posts meeting the gland wall, a 320 deg cusp), M-H01 36 (lock notches), M-H02 42 (L-slots, lumps), M-C01 52 (keys at r 73, plug stops at r 33.75, letters), M-K01 6 (key notches), M-C04 4, M-T02 4 (key notch 3.8 x 1.2, lead slot). Checked: the hat's key notch with R0.5 corners still clears the drum top's 3.0 key (calc). | Model R0.5 in every vertical inside corner, or write "inside corners R0.5 max" on each drawing. |
| G-19 | minor | lower | M-H01, M-K01: reach | The hub's spring groove (r 42.9 to 43.75, z 0.5 to 1.5) lies under the flange cone. Only a back-facing grooving tool reaches it, and the order sheet doesn't say so. On the basket, 3 small places at r 73.65, z -33.3 (101, 185 and 269 deg, under the ledge by the key notches) can't be reached from above, below or the axis (ray test). | State the groove and its tool on the hub's drawing. Check the 3 basket places against the drawing (UNCONFIRMED whether a side cutter is needed). |
| G-20 | minor | lower | Assembly aids | M-X03C template C: the dia 3.2 pin holes leave webs of **0.4** in 1.5 sheet. M-X02c holding comb: a crack **0.024** at 4 places (r 69.3, z -20.8), which MJF fuses. | Template C ring 2 mm wider, or pin holes moved out of the ring. Close the comb's crack or open it to at least 0.5. |
| G-21 | minor | lower | M-H02 clamp nut | At the limit, not over it: the L-slot back wall is exactly 0.80 (rule 0.8). There are 9 sliver faces 0.048 wide at the slot dips and 6 edges 0.014 long where the lump holes cross the thread (z -7.0). | Nothing needed. Add a drawing note if JLCCNC asks. |
| G-22 | major | assembly | `out/P1_assembly_r2.step`, names | Products and instances are named `<pn>_<name>_<list index>` (`M-T01_drum-top_32`). The three sub-assemblies' products are `half_lid`, `half_puck`, `half_board`, but their instances have blank names, so a viewer shows the entity numbers **792, 828, 835**. Section 5. | Section 5. |
| G-23 | major | assembly | `out/P1_assembly_r2.step`, colours | Colour is set by half, not by material. **Three parts are see-through:** the glass (alpha 0.35), the top ring M-G02 (alpha 0.80, written as `SURFACE_STYLE_TRANSPARENT(0.2)`) and the pleat pack BP-05 (alpha 0.35, because "glass-fibre" matches "glass"). Black-anodised M-H01, M-H02, M-C01 and black acetal M-C02 show silver. Clear-anodised M-FW03 and M-FW05, stainless M-F01, M-S01, M-S02 and bright M-G05 show near-black. All 22 other bought parts are purple (0.55, 0.35, 0.75). The black-mask head board is green. Section 5. | Section 5: a colour per material, alpha 1.0 for everything but M-D01. |
| G-24 | major | upper | M-G02 top ring (design) | The "transparent top" has a second cause: the part itself is clear polycarbonate, frosted, so the green board and the black cap show through it. This is the ruling 10.14 item 1 change, not a geometry fault. Measured now: ring r 24.3 to 40.0, z 53.1 to 54.6, flush with the shell (r 40.000 both); shadow line 0.300 all round except the USB notch; cap gap 0.600 all round; cap top 0.2 under the ring. | Opaque black cap with light slits and a hidden diffuser (ruling 10.14 item 1). Keep the measured shadow line and gaps. |
| G-25 | major | lower | Rim M-D05 / M-D02 | **A plate on posts, as the founder saw.** The 2.0 top ring (OD 304.0) stands on the gland wall and 12 posts dia 6.5 (r 148), with an **8.48 high open slot** under it (z -69.80 to -61.32) all round outside r 145.5. The seat ring's web runs on to OD 329.0, 12.5 beyond the top ring. Picture `rim_section_15deg.png`. The screw heads stand 0.12 proud (under the 0.2 limit). | Ruling 10.14 item 4: an outer wall on the seat ring that the top ring sits flush on. |
| G-26 | major | upper | M-T01 collar / M-G01: finger room | **Ruling 10.14 item 3 asks the finger room to "stay 12 mm deep and at least 8 mm high on the two grip sides". The model never had that.** Measured by single rays at the grip sides (0 and 180 deg), from the skin up to the first part: 10.2 high from r 40 to r 36, then 7.9 at r 34, 7.6 at r 33, 6.6 at r 31 and 4.5 at r 29, under the collar's cone (z 33 at r 28 to z 35 at r 35) and the neck's R5. So it is at least 8 high for only 5.7 deep. Architecture r2 says the same: "10 high from r 35 to 40 (5 deep), 4 to 8 high under the collar". Under the 4 bosses: 5.2 to 5.7. | The collar redesign (G-2) has to make the room. 8 high above the skin (z 26.8 to 26.9 at r 31 to 35) needs the collar's underside at z 35.0 or higher, and the neck's R5 foot fillet (z 27.8 at r 30, 28.8 at r 29) made smaller. Or the lead says what "12 deep x 8 high" means. Nothing may raise the head (brief 10.14 item 6). |

## 1. Each made part, from the package and from its exported STEP

Method: `isValid()` (BRepCheck) on the package solid and on the re-imported STEP; number of solids; volume of both. Parts
whose STEP is written in its own frame are compared with that frame. Edges under 0.05 long; faces under 0.05 wide (2 x area
/ perimeter). Knife edges are convex edges whose material wedge, at the edge's midpoint, is under 30 deg. Wall thickness is
a ray cast inward along the normal from 25 sample points on every face, counted when the far face is roughly opposite.

| Part | Valid (model / STEP) | Bodies | STEP volume vs model | Smallest wall | Knife edges | Slivers (edges / faces) |
|---|---|---|---|---|---|---|
| M-D01 glass | yes / yes | 1 | 0.0000 % | 3.000 | 0 | 0 / 0 |
| M-D02 seat ring | yes / yes | 1 | 0.0000 % | 1.200 | 0 | 0 / 0 |
| M-D05 top ring | yes / yes | 1 | 0.0000 % | 1.933 | 0 | 0 / 0 |
| M-H01 hub | yes / yes | 1 | 0.0000 % | 0.900 | 0 | 0 / 0 (crack: G-15) |
| M-H02 clamp nut | yes / yes | 1 | 0.0000 % | 0.800 | 0 | 9 / 9 (G-21) |
| M-C01 cap | yes / yes | 1 | 0.0000 % | 0.241 (lands between letters) | 0 | 1 / 1 (G-16) |
| M-C02 nozzle ring | yes / yes | 1 | -0.0042 % (0.26 mm3) | 0.822 (lip) | 0 | 0 / 0 |
| M-C04 filter frame | yes / yes | 1 | 0.0000 % | **0.018** | **4** | 8 / 4 (G-14) |
| M-K01 basket | yes / yes | 1 | 0.0000 % | 0.855 | 0 | 0 / 0 |
| M-FW01 lower drum | yes / yes | 1 | 0.0000 % | 0.350 (catch) | 0 | 0 / 0 (G-6) |
| M-F01 inlet guard | yes / yes | 1 | 0.0000 % | 0.500 | 0 | 0 / 0 |
| M-F02 inlet sleeve | yes / yes | 1 | 0.0000 % | 1.0 or more | 0 | 0 / 0 |
| M-S01 column sleeve | yes / yes | 4 in the lid, 1 in the STEP (qty 4) | 0.0000 % | 0.900 | 0 | 0 / 0 |
| M-T01 drum top | yes / yes | 1 | 0.0000 % | 0.219 (arrow) | 0 | 9 / 0 (G-3, G-13) |
| M-T02 hat | yes / yes | 1 | 0.0000 % | 0.600 | 0 | 0 / 0 (G-7) |
| M-FW03 hub cup | yes / yes | 1 | 0.0000 % | **0.010** | 0 | 0 / 1 (G-4) |
| M-FW05 clamp ring | yes / yes | 1 | 0.0000 % | 0.300 | 0 | 0 / 0 (G-8) |
| M-FW02 wheel | yes / yes | 1 | 0.0000 % | **0.020** | **11 (27 deg)** | 33 / 12 (G-9) |
| **M-G01 head shell** | yes / yes | **3 / 3** | 0.0000 % | 0.815 | 0 | 12 / 4 (G-1, G-10) |
| M-G02 top ring | yes / yes | 1 | 0.0000 % | 1.500 | 0 | 0 / 0 |
| M-G03 button cap | yes / yes | 1 | 0.0000 % | 1.000 | 0 | 15 / 6 (G-12) |
| M-G05 spreader plate | yes / yes | 1 | 0.0000 % | **0.010** | **8 (8.7 deg)** | 0 / 0 (G-5) |
| M-S02 floor spacer | yes / yes | 4 in the lid, 1 in the STEP (qty 4) | 0.0000 % | 0.900 | 0 | 0 / 0 |
| M-X01, M-X03A/B/D/E, M-X06a/b, M-X02a/b, M-X04a/b | yes / yes | 1 | 0.0000 % | 1.05 or more | 0 | 0 / 0 |
| M-X03C template C | yes / yes | 1 | 0.0000 % | 0.400 | 0 | 0 / 0 (G-20) |
| M-X02c holding comb | yes / yes | 1 | 0.0000 % | 1.464 | 0 | 0 / 0 (crack 0.024: G-20) |

Every STEP's bounding box matches the model's within 0.0001 mm. Edges under 0.05 long or faces under 0.05 wide are in M-C01, M-C04, M-H02 (0.048, at the limit), M-T01, M-FW02, M-FW03, M-G01 and M-G03 (G-21, G-14, G-13, G-9, G-4, G-10, G-12, G-16). Parts that fail item 1: **M-G01** (3 bodies), and the zero-
or near-zero-thickness places in **M-FW03** (0.010 tube), **M-G05** (0.010 web), **M-C04** (0.018 walls), **M-FW02** (0.020
fins) and **M-T01** (arrow over a 0.02 crack).

## 2. Thin places against each part's process rule

Rules used: MJF wall 1.0, slots and holes 1.0 inside one part, static clearance 0.2 to 0.4, moving 0.6 (R1 6.1). JLCCNC metal
wall 0.8, plastic 1.5, inside corners R0.5 or more (R1 6.3). Laser-cut sheet holes 1.0 and at least half the thickness;
webs at least the thickness (est.) (R1 6.4, R9 0 item 5).

| Part | Place | Measured | Rule | Finding |
|---|---|---|---|---|
| M-G01 | nut-slot walls in the 4 posts | 0.815 | 1.0 | G-10 |
| M-T01 | collar pocket outer wall | 0.70 | 1.0 | G-2 |
| M-T01 | LOCK strokes, arrow shaft | 0.30 high, 0.8 wide, shaft 0.22 over a 0.02 crack | 1.0 (embossed 0.5, est.) | G-3 |
| M-FW01 | hook leg, catch, slit to the land | 0.95, 0.35, 0.05 | 1.0, 1.0, 0.2 | G-6 |
| M-FW01 | skirt's bottom edge at the hooks (r 60.84, z 0.63) | 0.742 | 1.0 | minor, part of the hooks' foot: leave it, or 1.0 when G-6 is redone |
| M-FW02 | blade fins, tip slivers | 0.020, 0.048 | 1.0 | G-9 |
| M-T02 | floor under the blind M3 holes | 0.60 | 0.8 | G-7 |
| M-FW03 | tube round the bore | 0.010 | 0.8 | G-4 |
| M-FW05 | countersink lands | 0.30 / 0.40 | 0.8 | G-8 |
| M-C04 | bar ends; last tooth; notch bottom | 0.018; 0.30 to 0.35; 0.6 wide | 0.8; 0.8; cutter 1.0 | G-14 |
| M-C01 | lands between letters; key lip; relief step | 0.24 to 0.43; 0.1; 0.01 | 0.8 (engraving: cutter size) | G-16 |
| M-C02 | lip (known); crest crack | 0.82; 0.05 | 1.5 | G-17 (lip accepted) |
| M-H02 | L-slot back wall | 0.80 | 0.8 | at the limit (G-21) |
| M-G05 | webs | 0.01, 0.29 to 0.49 | 0.5 | G-5 |
| M-X03C | webs at the pin holes | 0.40 | 1.5 | G-20 |
| M-F01 | webs between the 511 holes | 0.50 (pitch 2.9, hole 2.4) | 0.5 | right: equal to the thickness |
| M-D02, M-D05, M-H01, M-K01, M-S01, M-S02, M-G02 | walls | 1.20, 1.93, 0.90, 0.855, 0.90, 0.90, 1.50 | 0.8 / 1.5 | right |

Machined inside corners and undercuts: G-18 (sharp vertical corners), G-19 (places only a grooving or side tool reaches). The
nut's L-slot floors and the pockets beside its spokes under the thread (r 43.95, z -7.3) need the keyseat cutter its order
sheet already names. That is designed.

## 3. Left-overs and mistakes

- **Holes with nothing in them** (`audit_out/holes.json`): for every hole of radius 8 or less in every made part, a core
  of 0.7 x its radius was tested against every other part. Empty holes: the inlet guard's 511 (airflow), the hub cup's 6
  dia 3 vents (designed vents) and the hat's dia 7 centre relief (clearance for the motor's shaft end, arch 3.4). **No
  stray hole.** Every screw, sleeve and spacer hole holds its part.
- **Left-overs of brief 10.12:** none found. The drum top's skin has no channel, groove or hole. There is no Hall pocket,
  no probe rail, no thermostat seat on the hat and no magnet pocket in the cap. The hub cup's 6 vents, the hat's relief and
  the head floor's two kidney slots (cable pass) are declared in the part notes.
- **Features cut off by another feature:** the collar's bosses, trimmed at r 35 (G-2). The hub's ribs, ending short of the
  R3 (G-15). The pocket ribs and end stops of M-G01, cut loose by the recess (G-1). The comb bars' ends (G-14). The
  wheel's blades, cut at a slant by the r 29.8 cylinder (G-9). The cap's keys, nicked by the cord groove (G-16).
- **Nut pockets open to the outside:** the collar's 4 hex pockets, visible from under the head (G-2). The column heads'
  nut slots open sideways inside the drum, not to the outside (right). The head posts' M2 nut slots open into the head,
  under the ring (right).
- **Text:** both LOCK texts are turned 180 deg, neither is mirrored (`audit_out/text.json`; G-3, G-16). The drum top's arrow
  points clockwise, which is right for the drum's 30 deg clockwise lock (params `drum_turn`).

## 4. Between parts

**Interference** (`audit_out/pairs.json`): every pair whose boxes overlap was tested by Boolean common volume. The 13
overlaps found are all designed:

- Threads modelled at tap-drill size: BP-17 in M-D02 (204 mm3), the lock screw in M-H02 (6.6), the fan-board screws in M-T02
  (22.3), the motor and cup screws in the motor (25.8, 8.9), the clamp screws in M-FW03 (5.1).
- The thread envelopes of hub and nut (1334).
- Crush ribs: drum top on hat (0.43), wheel on cup (0.24).
- The clamp ring's 0.05 squeeze on the wheel (19.3). In the same 0.05 band the clamp screws touch the wheel's U-notches, at
  0.004 mm3: a touch, under the package's 0.02 limit.
- Mated plugs and pushed-in wire ends at the head board (1.87, 0.54).

**No overlap that is not designed.**

**Outside steps and gaps** (`audit_out/outside.json`; rays every 2 deg round the axis):

| Place | Measured round the lid | Verdict |
|---|---|---|
| Top ring edge vs shell wall | r 40.000 and 40.000 at every angle | flush |
| Shadow line ring / shell (at r 39.7) | 0.300 at every angle, 7.9 across the USB notch (9 samples) | even, except the USB notch (G-11) |
| Button cap to ring bore | 0.600 at every angle; cap top 54.400, ring top 54.600 | even; cap 0.2 under the ring (designed) |
| Head floor on the collar top | 0.000 at every angle | sits |
| Collar edge, neck | r 35.000; r 28.349 at z 30 (R5) | even |
| Finger room under the head (skin to the first thing above; checked by single rays at 0, 90, 121 and 180 deg) | between the bosses (the grip sides 0 and 180 deg): r 36 to 40: 10.2. r 34: 7.9. r 33: 7.6. r 32: 7.2. r 31: 6.6. r 30: 5.7. r 29: 4.5. Under a boss: 5.2 to 5.7 | at least 8 high only from r 40 to about r 34.3, so 5.7 deep (G-26). In `outside.json` the max values at r 29 to 33 (8.1 to 8.6) are rays that went up into the open nut pockets; read them as G-2 |
| Drum top vs lower drum, outside | top r 61.47 at z 23, lower drum r 61.50 from z 0.5 to 18.45 | flush (0.03) |
| Exhaust seam at r 61.3 | 4.530 at every angle | even |
| Top ring OD / seat ring OD | 304.0 / 329.0 | a 12.5 step by design; G-25 |
| Slot under the top ring at r 151 | 8.480 at every angle (posts every 30 deg) | open slot; G-25 |
| Rim screw heads | 0.12 proud of the top ring | under 0.2 |
| Glass to top-ring bore | concentric, spread 0.000 | even |

## 5. The assembly STEP: names and colours

**What a viewer sees** (`audit_out/asm.json`, read back with the STEP-CAF reader as CAD viewers do):

    P1_r2
      792  -> half_lid      M-D01_glass-dome_0 ... BP-28_mesh-sleeve_24        (25 parts)
      828  -> half_puck     M-FW01_lower-drum_25 ... BP-52_pack-wires_61       (37 parts)
      835  -> half_board    BP-54_head-cable_59 ... M-E01_head-board_65        (6 parts)

**What `export.py` writes now:**
- `sub.add(p.shape, name="%s_%s_%d" % (pn, name, i), color=cq.Color(*color_of(p)))`: the list index `i` is appended to
  every name. The halves are added as `assy.add(sub, name="half_" + half)`. CadQuery 2.8 writes the product names but leaves
  the three sub-assemblies' instance names blank, so viewers fall back to the entity number (792, 828, 835).
- `color_of`: the first material keyword that matches in `MAT` decides, else purple for every bought part, else a colour per
  half (`COL`: lid silver 0.78/0.80/0.84, puck near-black 0.16/0.16/0.18, board green 0.10/0.45/0.20). `MAT` has
  `"glass": alpha 0.35`, `"polycarbonate": (0.95, 0.95, 0.95, 0.8)` and `"silicone"`.
- Results in the file: 7 colours in all. Three parts have transparency: M-D01 and BP-05 at 0.65, and M-G02 at 0.2. Colours
  sit on the parts' own shapes, or on their solids when a part is several bodies (screw sets, sleeves, boards).

**What it should write** (the founder's request and ruling 10.14 item 5):
1. Names without the index. Use the part number and its plain name, for product and instance alike, for example
   `M-T01 drum top`, `BP-17 rim screws (12)`, `M-E01 head board`. They are unique without the index: every pn:name pair is
   unique. Use no `/` in names (CadQuery uses it as a path separator).
2. Either one level only (every part directly under `PanHalo P1 lid`), or named groups `Lower lid`, `Upper lid` and
   `Boards and wiring` with their instance names set as well. With CadQuery 2.8 that means building the document with
   `cadquery.occ_impl.assembly.toCAF(assy, coloured=True)`, then setting `TDataStd_Name` on each component (reference)
   label, then writing with `STEPCAFControl_Writer`. The one-level assembly avoids that step.
3. A colour per material and finish, keyed on part number first, then material. Alpha 1.0 for everything except M-D01.
   Never match "glass" inside "glass-fibre". Suggested sRGB values (est.):

| Material / finish | Parts | Colour |
|---|---|---|
| tempered glass (the only see-through part) | M-D01 | 0.80, 0.90, 0.95, alpha 0.35 |
| 6061 clear anodised | M-D02, M-D05, M-C04, M-K01, M-FW03, M-FW05 | 0.80, 0.81, 0.83 |
| 6061 black anodised | M-H01, M-H02, M-C01, M-T02 | 0.12, 0.12, 0.13 |
| black acetal | M-C02 | 0.10, 0.10, 0.10 |
| black PA12 (MJF) | M-FW01, M-F02, M-T01, M-FW02, M-G01, M-G03, the new head cap | 0.16, 0.16, 0.17 |
| translucent diffuser (hidden) | the new diffuser ring | 0.92, 0.92, 0.90, **alpha 1.0** (hidden: no need to show it see-through) |
| stainless 304 / A2 | M-F01, M-S01, M-S02, BP-16, BP-17, BP-18, BP-50(lid), BP-59, BP-28 mesh | 0.62, 0.63, 0.65 |
| bright 5052 | M-G05 | 0.85, 0.86, 0.88 |
| silicone sheet, tube, cord, sponge | S1 to S7, G1, G2, G6 to G8, BP-42, BP-57 | the bought colour (red grades: 0.70, 0.20, 0.15; clear grades shown opaque 0.88, 0.86, 0.82) (UNCONFIRMED per listing) |
| filter media, aerogel | BP-05, BP-56 | 0.95, 0.95, 0.92 |
| carbon pad | BP-06 | 0.10, 0.10, 0.10 |
| boards | M-E01 black mask, M-E02 green (default) | 0.08, 0.08, 0.08 / 0.10, 0.40, 0.20 |
| motor, pack, plugs, wires | BP-50, BP-52, BP-54, BP-55 | motor bell 0.15 grey; pack wrap as its listing (UNCONFIRMED); plug housings 0.92, 0.92, 0.88; wires red 0.80, 0.10, 0.10 / black 0.10 |

4. After writing, read the file back (as `run_asm` does) and check three things: no name ends in `_<n>`, no instance is
   named with a number, and only M-D01 has `SURFACE_STYLE_TRANSPARENT`.

## Checked and found right

- All 80 STEP files open and are valid. The 36 made parts' STEP volumes equal the model's (largest difference -0.0042 %,
  M-C02, 0.26 mm3) and their boxes match within 0.0001. Parts written in their own frame (M-H02, M-C01, M-C02, M-C04,
  M-K01, M-S01, M-S02) match that frame.
- One body each for every made part except M-G01. M-S01 and M-S02 are 4 bodies in the lid by design (qty 4) and 1 body
  in their STEP.
- Parts that meet their process wall rule everywhere: M-D01, M-D02, M-D05, M-H01, M-K01, M-F01 (0.50 webs on 0.5 sheet),
  M-F02, M-S01, M-S02, M-G02, and the tools except M-X03C and M-X02c.
- No interference that is not designed (13 overlaps, all threads, crush ribs, squeeze or mated plugs). The clamp screws
  touch the wheel at 0.004 mm3, inside the 0.05 squeeze band.
- No stray holes. Every hole holds its screw, sleeve or spacer, or is a declared vent, relief or flow hole. No left-overs
  of the parts removed by brief 10.12.
- The head's outside is flush (ring and shell both r 40.000). The shadow line is 0.300 and the cap gap 0.600, both even
  all round except the USB notch. The drum top and lower drum are flush at r 61.5, and the exhaust seam is 4.53 all round.
  The rim screw heads stand 0.12 proud (limit 0.2). The glass and top ring are concentric.
- Neither LOCK text is mirrored. The drum top's arrow points the right way (clockwise).
- The USB notch is centred on the socket: x 0.0, and z within 0.2.
- The nut's L-slots and the pockets beside its spokes need the keyseat cutter its order sheet names. The hub's internal
  turned grooves are reachable except the spring groove (G-19).
