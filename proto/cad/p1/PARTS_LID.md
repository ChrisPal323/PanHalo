# P1 lower lid: the parts as modelled (CAD revision r2, simplified by brief 10.12, with the appearance corrections of brief 10.14: drawing issue B, 29 November 2026)

**Simplification (brief 10.12), applied in this revision:** no magnets and no magnet pockets (the cap keeps the definition's three
plain plug stops, the carbon plug's seat, so the carbon face is the definition's 33.65 cm2 again); no 1.5 mm nozzle ring, no PEEK
ring, no sponge seat ring S1x, no dome gauge or plug disc. The acetal ring M-C02, the three sight marks and everything else stay.
Order sheets are now one per part in `order/`; the full list is `PART_LIST.md`.

**In plain words.** Every made part of the lower lid is modelled to the definition (`docs/P1_r2_lid_group.md` rev 3, with
`PROTO_BRIEF.md` 10.8 to 10.10), with the bought and cut parts in place, and checked on the solids: nothing overlaps except the
two threads, the cartridge's ears go in, turn and lock, the floating nozzle ring keeps its 2.0 mm gap on every glass the
arrival check accepts, the lock screw reaches its notch at 2.8, 3.0 and 4.2 mm glass, and every tool fits its fastener.
Five things in the definition did not work in 3D; they are corrected in the model and listed in `INTERFACES.md` under
"Conflicts found" (L-1 to L-5). L-3 (the magnet ring) is void: brief 10.12 removed the magnets and the sensor.

Files: modules `lid_glass.py`, `lid_rim.py`, `lid_hub_nut.py`, `lid_cartridge.py`, `lid_basket.py`, `lid_tools.py`; checks
`lid_checks.py` (called by `checks.py`); drawings `lid_drawings.py` -> `drawings/`; pictures `lid_renders.py` -> `renders/`;
order sheets `order/<pn>_<name>.md`, one per part (`order/README.md` is the index; the glass papers are `proto/order/glass_dome/`). STEP files `out/step/P1_<pn>_<name>_r2.step`,
each part in its own frame (the definition's angles).
Tags: (est.) estimate; UNCONFIRMED not checked by anyone; [lid x] definition section; [Lx] check table of `lid_checks.py`.

## Revision of 29 November: the rim as one band, and every lower-lid audit finding (brief 10.14)

**In plain words.** The rim used to look like a flat plate (the top ring) standing on twelve round posts, with an open slot under
it all the way round. Now the seat ring has a second, outer wall that runs all the way round, exactly as wide as the top ring, so
the top ring sits on two walls and the outside of the rim is one smooth metal band 10.5 mm tall from the brim up. There is a thin,
even V-line where the two parts meet, a soft rounded root where the band meets the brim, and a rounded brim edge. The twelve
countersunk screws are where they were, evenly spaced and flush. Inside the band, between the two walls, are twelve hidden
pockets (to save weight); each has a tiny 3 mm breather slot hidden in the V-line, so a wet rim can dry. The glass's seat, the
tube's groove, the top ring's bore and all the rim's tolerances are exactly as before (checked solid against solid). The rim is
30 g heavier (limit 40 g) and much stiffer in twisting (est.).

Pictures, before and after (all looked at): `review/after_png/before_V*.png` and `after_V*.png` (V1 outside low angle, V2 side,
V3 from above, V4 section through a screw, V5 section between screws, V6 underside, V7 whole rim, V8 seat ring alone, V9 the
joint at a breather slot, V10 brim edge); the other corrected parts in `review/after_png/lid_*.png`. Re-make them with
`python3 review/rim_views.py before|after` and `python3 review/lid_views.py`.

**What changed, part by part** (audit ids: `review/AUDIT_looks.md` L-n, `review/AUDIT_geometry.md` G-n):

| Part | Change | Dimensions now (were) |
|---|---|---|
| M-D02 seat ring | Outer wall added; the 12 posts became the webs between 12 pockets; outside edges rounded (L-4, G-25, G-18) | outer wall r 150.8 to 152.0 (1.2 thick), top z -61.32 = the gland wall's (8.48 +-0.05 above the web, one facing cut); band outside dia 304.00 +-0.05 (flush with M-D05); 12 pockets 5.3 wide x 8.48 deep on r 148.15, ends R2.65, floor R0.5, top edge 0.2; web between pocket ends 6.5 wide at mid-channel (was a dia 6.5 post); root R2.0; joint 0.3 x 45; brim edge R1.0 above / R0.7 below (was 0.2 to 0.3 break); 12 breather slots 3.0 x 0.3 at 0 + 30k deg. 189.2 g (159.2) |
| M-D05 top ring | Lower outer edge 0.3 x 45 (the joint's V); outside toleranced to match the band | dia 304.00 +-0.05 (304.0); upper outer edge R0.3. 62.3 g (62.4). Bore 278.0, thickness 2.0, holes, countersinks unchanged |
| M-H01 hub | Ribs run on into the R3 mouth (no V-crack); window corners R1.5 as a cutter leaves them; rib underside z -5.8 (G-15, G-18); spring-groove tool named (G-19) | hub annulus 13.01 -> 12.89 cm2 (-0.9 %). 37.0 g (36.7) |
| M-H02 clamp nut | L-slots as the keyseat cutter (dia 6 x 1.6, axis on r 33.60) and an R1.1 entry end mill leave them; slot and dip ends R3.0; spokes end on the ring's flat top; sight notches round-ended R1.1 (G-18, G-21) | locked angles, heights, 20 deg turn and 0.3 lift unchanged; ear corners have 0.37 of room in the dip. 46.9 g (46.8) |
| M-C01 cap | LOCK and arrow as single 0.5 cutter strokes 0.3 deep on r 63.4 to 66.9, outside the nut's lip so they show through the glass, reading with the arrow (L-6, G-16); land relief turned in the profile (no 0.01 step); key underside = cord groove's top (no lip); ears R0.5, keys R0.4, plug stops R1.0 (G-18) | letters 3.5 high, 1.2 apart. 76.4 g (76.4) |
| M-C02 nozzle ring | Rib ends on the crest's own radius r 75.5 (were 75.45: a 0.05 groove) (G-17) | nozzle 9.22 cm2 net of the ribs (definition 9.13). 8.7 g |
| M-C04 filter frame | Comb bars under the wall's bottom face, one body with it; plain slots 1.0 wide x 1.0 deep; last tooth 0.8 (G-14) | 15.4 g |
| M-X03C template C | No pin holes (they left 0.4 webs) (G-20) | ring 4.0 wide |
| M-X02c holding comb | Bars one body with the ring (the 0.024 crack closed) (G-20) | least gap 0.80 |
| Colours, names | `part_style.py`: true colour and plain unique name per part; only the glass see-through (L-7, L-8, L-13, G-22, G-23). Silicones as their listings (L-9): S2, S3, G7 light translucent; G1, G2, G6, G8, S4, S7 translucent over black (shown dark); S1 and S5 red (S5 is hidden under the cap's flange; S1 shows only as a 1 mm red line under the brim's edge, a deliberate accent, or white with the listed alternate RS PRO 205-543). The purchase list (lines 10, 15) now asks for translucent sheet and tube | - |

**Mass of the rim's metal:** 221.6 g before, **251.6 g after (+30.0 g, limit +40 g)**. Lower lid as modelled: 1,194.9 -> **1,218.1 g**
(3.0 mm glass; about 1,389 g with 4.0 mm glass).

**Stiffness (estimates, thin-wall section formulas in `lid_rim.rim_numbers`, E 68.9 GPa):** the seat ring alone is 1.9 x stiffer in
out-of-plane bending (I 265 -> 494 mm4); the screwed-up rim gains little in bending (1,828 -> 1,903 mm4, x 1.04), because the top
ring already carried most of it; in twisting the rim becomes a closed box (web, two walls, top ring): up to 11 x (J 63 -> 708 mm4;
an upper bound, because the box is closed only through the clamped joint and the 12 screws). The brim's free width drops from 19.0
to 12.5 mm, so its edge is about 3.5 x stiffer and its root stress 0.66 x under the same edge load. Rule unchanged: carry the lid
by its head.

**Machining (rules of R1 6.3 and R9 section 0, written for JLCCNC; the supplier is PCBWay since 1 Dec 2026, brief 10.50, whose rules are compared in `proto/research/R14_pcbway.md`).** Walls 1.2 (rule 0.8); pockets 8.48 deep x 5.3 wide = 1.6 x their width (rule:
no deeper than 4 to 6 x); a dia 5 end mill (or dia 4) reaches between the walls and round the pocket ends (R2.65); pocket floor
R0.5 (rule 0.5 minimum); no upright inside corner in the seat ring under R2.65; the tops of both walls and the 12 webs are one
facing cut in set-up 1 (8.48 +-0.05), the recess and the R0.7 under the brim in set-up 2 from below; the band's outside, the R2.0
root and the R1.0 brim edge are profiled with corner-radius cutters; the breather slots are one pass of a dia 3 end mill 0.3 deep.
Remarks on the order sheet: anodise only, NO bead blasting; walls 1.2 x 8.48 high twice, keep flat; breather slots intended.

**Water in the pockets.** The pockets are closed under the top ring. A rim washed while warm, or put under water, can draw a little
water in through the breather slots and the joint. It comes out through the same slots when the lid stands on its edge or upside
down (the usual way to dry a lid), and what is left boils off through them at the next use (the rim runs at about the pan's
temperature). A drain that works with the lid upright would have to open at the band's foot on the outside (it shows) or through
the pan silicone S1 (the seal): not built (reading RL-8 in `INTERFACES.md`). For cleaning, the top ring comes off with its 12 screws.

**Audit findings of the lower lid: where each one stands**

| Finding | Status | How |
|---|---|---|
| L-4, G-25 rim as plate on posts | closed | outer wall, pockets, V-joint, root, brim edge (above); `lid_checks.py` L7, 19 rows ok |
| L-6, G-16 LOCK upside down, under the nut's lip; slivers, 0.01 step, key lip | closed | single-line strokes outside the lip, reading with the arrow (picture `lid_T2`); relief and keys rebuilt; 0 sliver faces |
| L-7, G-23 STEP colours by half | closed | `part_style.py`; `out/P1_lower_lid_r3.step` read back: 10 colours, only the glass see-through. The whole-lid `P1_assembly_r3.step` is written by `python3 export.py` once the upper lid is finished |
| L-8, G-22 names with index, blank group instances | closed | names '<pn> <plain name>', groups 'Lower lid', 'Upper lid', 'Boards and wiring' with named instances; read back: 0 indexed, 0 unnamed |
| L-9 red silicones seen through the glass | closed | colours from the listings (UNCONFIRMED until the goods arrive); purchase list asks for translucent sheet and tube |
| L-13 render colours | closed | `renders_simple.py` takes its colours from `part_style.py` |
| L-14 busy band round the puck under the glass | partly; the rest is an option | colours first: everything in the band is now black or dark (cap, nut, ring black; pads and gaskets translucent over black). A black print band on the glass is NOT added: the glass request asks for no printing, and whether a lid factory can print a 3 mm dome is unconfirmed. The lead may add it as a quote option |
| G-14 comb bar ends | closed | bars under the wall; walls 0.80, gaps 1.00, 0 knife edges, 0 slivers |
| G-15 hub rib V-crack | closed | ribs run into the mouth; least gap now 0.113, which is the definition's spring groove (0.2 deep step in the flange cone, turned), not a crack |
| G-17 ring crest V-crack | closed | rib ends on r 75.5; the lip's 0.82 to 1.13 stays (known, on the drawing) |
| G-18 sharp upright inside corners | closed | modelled where a cutter decides them: M-D02 0 (was 24), M-H01 0, M-C01 0, M-C04 0; M-H02 keeps 21 (spoke roots, sight notches) and M-K01 6 (bead-arc ends), covered by drawing note 1 'inside corners R0.5 unless stated' and the basket's row C |
| G-19 reach | closed | hub: spring groove's tool (face-grooving from below) on the drawing and order sheet; basket: the 3 places are in the turned undercut under the ledge; a straight line from the axis reaches them through 0 mm of metal (checked); drawing row E names the internal grooving tool |
| G-20 template C webs, holding comb crack | closed | no pin holes; comb one body |
| G-21 nut at the 0.8 limit | no change needed | wall 0.80 stays; 0 sliver faces and 0 edges under 0.05 now |

Engraving note: the self-check reads walls of 0.23 and gaps of 0.04 inside the 0.3 deep LOCK strokes (where the K's arms meet its
stem, and where a stroke's floor meets its downhill side on the sloped face). Those are the marks themselves, not thin metal.


## Part list

| Part | What | Process, material | Qty | Mass (g, CAD) | Gate |
|---|---|---|---|---|---|
| M-D01 | Glass dome, sphere R 172, 3.0 thick, dia 281, hole 92.0 at the inner face | Pan-lid factory, tempered soda-lime | 2 | 528.0 (4.0 mm: 699) | RFQ |
| M-D02 | Seat ring with the closed band; r4: 12 bays with pads and stop webs, 12 holes countersunk from below, no thread | CNC milling (PCBWay), 6061-T651 plate, clear Type II | 2 | 185.1 | G3 |
| M-D05 | Top ring, flush with the band; r4: unbroken top face, 12 stadium bosses with blind M3 underneath | CNC milling (PCBWay), 6061-T651 plate 10, clear Type II | 2 | 68.7 | G3 |
| M-H01 | Hub with the M87.6 x 1.5 thread and three solid twist-lock blocks (r4) | CNC turning (PCBWay) and milling, 6061-T6, black Type II | 2 | 36.4 | G3 |
| M-H02 | Clamp nut with bayonet ring, lumps, posts | CNC turning (PCBWay), milling, keyseat cutter, 6061-T6, black Type II | 2 | 46.9 | G3 |
| M-C01 | Cartridge cap with chimney, ears, 3 plug stops | CNC turning (PCBWay) and milling, 6061-T6, black Type II | 2 | 76.4 | G3 |
| M-C02 | Nozzle ring 2.0, acetal, bore 137.68: **the first-build ring** | CNC (PCBWay), POM-C | 2 | 8.7 | G3 |
| M-C04 | Filter frame with comb | CNC turning (PCBWay) and milling, 6061-T6, clear Type II | 4 | 15.4 | G6 |
| M-K01 | Basket with 116 slots | CNC turning (PCBWay) and milling, 6061-T6, clear Type II | 2 | 66.5 | G6 |
| M-X01, M-X03A to E | Disc guide, five templates | laser cut (PCBWay), 5052 1.5 | 1 each | - | G3 (A to D) |
| M-X06a, M-X06b | Hub spanner, nut key | laser cut (PCBWay) (key: one bend), 304 2.0 | 1 each | - | G3 |
| M-X02a/b/c | Pleating press (female, male, holding comb) | MJF PA12 (PCBWay) | 1 each | - | G5 / none |
| (M-X04a/b) | Carbon coring jig: NOT ordered for the first build (two 67 mm carbon-pad discs cut with scissors, brief 10.13 item 2; review R-4); STEP kept for the later honeycomb upgrade | MJF PA12 (PCBWay) | 0 | - | - |
| Cut and bought | S1, S2, S3, S4, S5, S7, G1, G2, G6, G7, G8; BP-05, BP-06, BP-17 x 12, BP-28, BP-50(lid) | as `lid 2.2, 2.3` | | 257 in all | |

**Lower lid as modelled: 1,218.1 g with 3.0 mm glass** (definition 1,202: RTV and sealant not drawn; +30 g of it is the rim's band), about 1,389 g with 4.0 mm.

## The parts

**M-D01 glass dome** (`lid_glass.py`). Spherical shell, outer R 172 centred 165.735 below the frame zero, edge and hole walls
square to the glass, hole 92.0 at the inner face (93.6 at the outer). The model draws any accepted glass (thickness 2.8 to 4.2,
diameter 280 to 282, the factory's tall and low moulds) for the checks. Held on S2 by the edge tube, under the top ring; centred by
the tube. Checked: [L1] eleven glass cases, below.

**Round r4 (brief 10.18 item 2, 10.30; definition `proto/docs/r4/R4_rim.md` rev B; hand-over `proto/docs/r4/HANDOVER_rim.md`).**
The twelve rim screws come from below and their heads are hidden under the pan silicone; the top ring's upper face has no hole and no mark.
Checked by `python3 r4_checks_rim.py` (63 rows, every row measured on the solids passes; RIM-35/36 wait for the purchase list and the guide)
and `python3 review/r4_tools.py roundtrip lid_rim lid_glass` (7 parts, 0 FAILED). Drawings: issue C (`lid_drawings.py M-D02 M-D05`).

**M-D02 seat ring** (`lid_rim.py`). What it is: the lower half of the rim; it carries the glass on S2 and the pan silicone S1 underneath.
Process: CNC milling (PCBWay) from 6061-T651 plate 340 x 340 x 12, two set-ups (top: channel, bays, pads, stop webs, holes, edge breaks;
below: recess and countersinks, picked up on the holes). Finish: clear Type II anodise 8 to 15 um, NO bead blasting. Unchanged from r3:
web 1.2 r 123.0 to 164.5 (z -71.0 to -69.8), lips 1.2 x 1.0, gland wall r 144.3 to 145.5 (inner face dia 288.6 +-0.1), outer wall
r 150.8 to 152.0, both up to z -61.32 (8.48 +-0.05 above the web, one facing cut: the clamp's hard stop), band outside dia 304.00
+-0.05, root R2.0, joint 0.3 x 45, brim edges R1.0 / R0.7, 12 breather slots 3.0 x 0.3. **New in r4:** no thread; 12 holes dia 3.4
+0.1/0 on dia 296.30 +-0.05 with 90 deg countersinks dia 6.8 +0.1/0 from the underside; at each screw a pad (channel floor raised
1.25 0/-0.10, 2.45 of metal for the countersink), a bay (channel at full width, top edges 0.5 x 45 +0.1/0) and a full-height stop web
2.5 +-0.2 on the bay's clockwise side, whose bay face is broken **0.7 x 45** at its middle, running out to 0.5 at 80 deg either side
(correction F4 of `rim_check.md`); channel faces dia 291.00 / 301.60 +-0.05; pocket ends 6.65 after / 8.90 before each screw. 185.1 g.
Held by: twelve 92125A128 screws into M-D05's bosses (clamp metal on metal on the wall and stop-web tops). Critical: the two screw
circles are a pair (+-0.05, not negotiable). Checked: valid one solid, r3 sizes kept (boolean differences 0.000 mm3), plain hole above
the countersink 0.75 (0.60 worst, accepted), least other metal round the countersink 0.875, lands beside the bays 0.51 / 0.41 (flat),
hex key path free, mass.

**M-D05 top ring.** What it is: the upper half of the rim, the seen metal ring round the glass. Process: CNC milling (PCBWay) from 6061-T651
plate 320 x 320 x 10, two set-ups (underside: bosses, blind holes; top). Finish as M-D02. Bore 278.0 +0.2/0 (R0.5 below, 0.6 x 45
above), outside dia 304.00 +-0.05, plate 2.00 +-0.05, lower outer edge 0.3 x 45, upper R0.3 (as r3). **New in r4:** top face unbroken
(Ra 1.6, no witness); 12 stadium bosses 4.80 0/-0.05 x 7.00 +-0.10 x 7.00 0/-0.10 high on dia 296.30 +-0.05, root R0.5 +0.1/0 all round,
end chamfer 0.3; blind M3-6H at each boss's middle, full thread 6.5 MIN, tap drill dia 2.5 (full diameter 0.30 MAX into the plate),
0.85 MIN of metal under the seen face (0.95 as modelled), thread mill or bottoming tap. 68.7 g. Held by: the twelve screws from below;
it locates by turning clockwise until its bosses stop on M-D02's stop webs (0.25 mm past its place). Checked: boss 0.25 from both
walls and the stop web, 0.23 above the pad, root to the bay breaks 0.18 (0.000 at the full worst-case stack, no overlap), at the stop
the boss face meets the web first with the root at R0.6 (0.078 left), boss wall round the thread 0.80 least, thread strip 4.4 x the
largest tension, boss 50 MPa (63 hot), glass 2.049 as r3.

**S1, S2, S2b, S3, BP-17.** **BP-17 (r4): 12 x McMaster-Carr 92125A128**, M3 x 8 flat head 18-8 stainless, head 6.0 x 1.7, 2.0 key
(solids from `bought/fasteners.py`), from below, head 0.20 under the seat ring's underside (0.07 to 0.26 with the tolerances), 4.60 of
thread engaged (4.05 least), 0.4 to 0.6 N m with the key's long arm in the screw. **S1** pan silicone 2.0, same solid as r3, now
**opaque red** (brief 10.30 item 1), bonded LAST over the heads with a paper square on each head; two sheets bought (one spare ring).
S2 1.6 squeezed to 1.55, out to the wall (the tube's floor); S2b 0.8 shim as a variant file. S3 6 x 4 tube on S2 against the wall,
drawn as the free circle less the glass pressing into it. S2, S3 and the glass: unchanged.

**M-H01 hub** (`lid_hub_nut.py`), **round r4** (twist-lock package: R4_joint rev B 2.1, brief 10.28, 10.32, 10.37). CNC turning (PCBWay) and
milling, 6061-T6 bar dia 120 x 17, black anodise Type II 8-15 um, NO bead blasting; order 2. What it is: the r3 sleeve through the glass
hole with the M87.6 x 1.5 thread (fitted pair with M-H02), relief and spring grooves, well, six ribs (tops now z 0.9) and 12 lock
notches, plus the male half of the twist-lock: **three solid blocks** at 90 (key, 22 deg), 205 and 330 deg (16 deg). Each block: a
tongue (the hub top z 3.70 carried out to the post, with the ball ramp 9.4 deg on its counter-clockwise side and the detent flank 15
deg x 1.5), a post r 51.6-54.0 flush with the base ring's face, and a **lug 3.00 thick** (r 54.0-58.5, z 5.3-8.3; underside 1.60
over the track = the hard seat on the drum's feet), root R1.0, outer top edge R1.5 and outer lower edge 0.6 x 45 (both turned), plan
corners R1.0, **R0.3 on the flank edges** (top all round; lower from r 55.2) so that the stop face bears 9.4 mm2. **One R3.0 round**
along each clockwise flank (tongue and post are one flank) and along each post's counter-clockwise flank, as a dia 6 ball-nose leaves
them. The top is relieved between the blocks; the base ring's edge r 54.0 has a 0.8 x 45 chamfer (no lip); the well rim is turned to
**dia 72.50 0/-0.05** as the pilot sleeve's register. 36.4 g. **Critical sizes:** lug 3.00 +-0.05, lug underside 1.60 +-0.05 over the
hub top, register dia 72.50 0/-0.05 concentric with the thread within 0.05, ball track r 46.3-48.9 Ra 0.8, detent flank 15 +-1 deg,
the custom thread (major 87.57 0/-0.24, pitch 86.49 0/-0.16, root 85.76 max; thread milling to be confirmed by the machining shop, PCBWay). **How it is
held:** clamped to the glass by the nut M-H02 (unchanged). **What was checked:** `r4_checks_joint.py` (J2, J4, J9-J11, J13-J15, J24,
JC-F3, JC-F5e, JC-JP3, JC-JP9: no upright sharp inside corner, no flake or slit; the narrowest face left is 0.032), sweep, keying, STEP
round trip. The r4 corrections (F3, F5e, F6, JP-2, JP-3, JP-9) are listed in `proto/docs/r4/HANDOVER_joint.md` section 9.

**M-H02 clamp nut.** Definition 4.4 with two corrections (L-1, L-2): spokes 3.0 wide carried on to r 48.7 and joined to the
underside outboard of r 43.95 (under the hub's sleeve their top stays z -8.0, 1.0 from the hub); each lump's hole continues up
through the nut's thread (M3-6H to z -5.8, dia 2.5 to z -4.4). Thread bore at the minor diameter 85.98 with a 0.3 x 45 lead;
top cone under G2; slot roof; lip edge 0.8 with three V-marks; 6 posts dia 3.0 to z -14.79; bayonet ring r 35.5 to 37.4 with three
L-slots (entry 25/145/265, locked 45/165/285, floor -10.8, roof -9.2, dip -11.1 over the last 4 deg with a 30 deg ramp: RL-1) and
the chamfered corner; three sight notches. Since 29 Nov the L-slots are the volumes the dia 6 x 1.6 keyseat cutter and an R1.1 end mill sweep (ends R3.0, not square), the spokes end on the ring's flat top and the sight notches end round. Modelled locked, turned on 5 deg (RL-5). Checked: [L2], [L4], [L5], nut to hub 0.12
on the pitch envelopes at every glass, thread 3.43 to 4.41 turns.

**G1, S7, G2, G6, BP-50(lid).** G1 (r4: cut from **black** silicone sheet 1.6, 60 Shore A, 200 C, r 50.0 to **53.7**, so that no pale
edge shows in the inlet; brief 10.32 item 4) squeezed 1.5 under the flange; S7 2 x 3 tube squeezed 1.3 in the spring groove; G2
0.8 squeezed 0.75 between glass and nut (template D); G6 band on the collar (RL-2), 0.23 from the smallest hole at every glass;
one M3 x 6 dog-point screw (1.5 key from below), tip 0.125 under the notch roof.

**Round r4: the replaceable filter cartridge, the cap's lead-in and neck, the basket's hook band** (brief 10.16, 10.29, 10.32 item 7,
10.34, 10.39; definition `proto/docs/r4/R4_cartridge.md` and `R4_cartridge_use.md` rev B; hand-over `proto/docs/r4/HANDOVER_cart.md`;
independent check `proto/docs/r4/cart_check.md` and geometry audit `proto/docs/r4/cart_geometry_audit.md`, both corrected).
Checked by `python3 r4_checks_cart.py` (rows measured on the solids, `out/r4_checks_cart.txt`), the STEP round trip
`python3 review/r4_tools.py roundtrip lid_cartridge lid_basket` (12 parts, 0 FAILED) and of the four tools (0 FAILED), and pictures
`review/r4_png/cart_*.png` (looked at). The aluminium frame M-C04, the band G7, the wrap G8, the carbon plug and the coring jig M-X04a/b are deleted.

- **M-C10 cartridge frame** (MJF PA12, natural grey, undyed; order 4). What it is: the one printed part of the replacement cartridge, a
  "top hat": ring r 67.2 to 68.4 (z -31.0 to -21.4; its top is the up stop, 0.40 under the cap's roof), flange dia 145.0 x 1.5 that lies on
  the basket's ledge (1.50 overlap, 1.15 to the basket's bore), two lip ribs with the 0.9 groove for G11, two potting beads 0.6 on the
  bore, three webs 8.0 wide (their inner face and top step are arcs r 64.5 and r 66.6, so the spokes meet them without slivers), three
  spokes (2.0 x 5.5 at the cup, 8.0 x 2.2 at the web, 1.0 under the cap), a cup dia 66.5 (wall 1.0, 0.50 inside the chimney, 0.6
  chamfer) with a floor grid, and **two finger tabs: arcs r 67.0 to 69.4 (2.4 thick) x 20 long, R0.5 outer root under the flange,
  R0.3 free edges, hook lip 2.0 x 1.5 with R0.5 root and an R0.2 pull edge** (r4 correction, check F1 / audit CG-4: 9.4 MPa in the pull
  case x 3, was 12.7). How it is held: it lies on the basket's ledge; the basket holds it up; nothing screws or snaps. Critical sizes:
  flange dia 145.0 (cannot enter the skirt's bore dia 141.7: one way up), cup dia 66.5, the ring's top z -21.4, tab to the ledge's
  edge 1.1 cold. Mass 15.4 g.
- **M-C11 top grid** (MJF PA12 natural grey; order 4): dia 64.0 x 1.2, bonded on the cup with three dabs of DOWSIL 748 when the cartridge
  is made; it is the cutting template of the two cloth discs. 0.7 g.
- **G11 lip seal** (0.8 silicone sheet, cut round M-X08: dia 134.0 / 140.5): stretched 2.1 % into the groove; drawn folded on the
  skirt's bore (65 deg); squeeze 0.75 in radius. 1.4 g.
- **BP-05 pleat pack** (made by hand from glass-free polypropylene media; not ordered from its STEP): dia 134, 45 pleats at 3.0, 10 deep,
  three notches 9 x 3 for the webs with **arc bottoms r 64.0** (cut along M-X01), **potted at the edge from r 64.5 and in each notch from
  r 63.5, 11 wide, round the web** (r4 correction, check F3: the open strip at each notch is closed), four pitch beads (dirty face x +-30
  2.5 x 1.0, clean face x +-13 2.0 x 1.0). 19 g (est.).
- **BP-06 carbon**: honeycomb dia 64.0 x 15.5 between two 40-mesh stainless cloth discs dia 64.0 x 0.5, in the cup. 14 g (est.) + 7.2 g.
- **M-C01 cap, r4 changes only:** the chimney's top outer edge has a lead-in 1.0 along the axis x 30 deg to the axis (0.58 radial; top
  land r 33.75 to 34.67) for the drum's pilot sleeve; **the body's outer face under the flat moves from r 71.2 to r 71.5** (metal on the
  outside only), so the skirt hangs on a neck 0.82 thick (was 0.56; audit CG-1). The roof over the frame stays 0.60 (both its faces
  carry a function: the nozzle ring's down stop above, the frame's up stop below): the drawing asks the shop to confirm it. Chimney bore
  dia 67.50 +0.10/0 on the drawing (check F5). 76.6 g (r3 76.4).
- **S4 pads:** six pieces on the ledge, now on r 73.6 (r3 73.3), clear of the thicker neck's root.
- **M-K01 basket, r4 change only:** a turned hook band dia 150.60 x 2.0 (0.65 proud, z -25.2 to -27.2, 3.0 under the cap's shoulder) for a
  fingernail. 68.2 g.
- **Tools:** M-X01 disc guide (home FDM, dia 134 x 3, three 9 x 3 notches with arc bottoms r 64.0, two sight grooves at x +-13); M-X02c
  holding comb (MJF PA12): ring on the frame's flange, cut-outs (annular, about 22 long) round the two tabs with 1.0 of room, two bars with
  2.5 stencil slots at x +-30; its fold notches end at r 64.0, 0.5 before the slots' ends (audit CG-6: no crack); M-X08 lip template and
  M-X09 potting stand (home FDM).
- Not drawn: the clean-face potting fillet, the three dabs under M-C11, the stop-gap pad disc. Process "FDM" of the home-printed tools has no
  row in `fits.PROCESS` yet (audit CG-7: integration).

**M-C01 cap with chimney** (`lid_cartridge.py`). Definition 4.5 profile with the chimney in one part; three ears 2.0 x 1.3 x 1.1
with R0.3 lower corners; **three plain plug stops 5.5 wide, r 29.6 to the chimney wall, z 5.75 to 8.25, at 270/30/150 deg (the carbon plug's seat; no pockets, brief 10.12)**;
land dia 137.60 with its 0.25 relief z -20.4 to -17.9; flat; pad ledge; skirt dia 146.0 with the cord groove (bottom dia 143.3);
three keys to r 74.2 (underside = the cord groove's top); three engraved lines 0.3 deep at 60/180/300 and "LOCK" with an arrow
(brief 10.8) after the 180 deg line, single passes of a dia 0.5 cutter on r 63.4 to 66.9, outside the nut's lip, letters 3.5 high
with tops towards the axis, reading counter-clockwise seen from above (the way the cartridge turns to lock), the arrow the same way.
Black on black: fill the marks with paint (assembly guide). Ears R0.5, keys R0.4, plug stops R1.0 at their roots. Mass 76.4 g (definition 80.7).

**M-C02 nozzle ring (acetal, the only ring).** Profile of definition 4.6 with the snap bead (0.3 tall, 0.15 lead chamfer), 12 ribs 1.5
wide on the sphere R 169.0 with R0.5 top edges, their outer ends on the crest's radius r 75.5. Bore 137.68 (brief 10.10), bead 137.30. The ring floats: in the model it sits on its six pads with the ribs on the glass.

**S4, BP-06, G8 (r3; in r4 the pads are on r 73.6 and the carbon plug and G8 are deleted: see the r4 block above).** Six 8 mm pads on the ledge, squeezed 1.0 (0.75 to 1.28 over the glass cases [L3]); carbon plug dia 66 x 19.5
with its 0.8 wrap, its top against the cap's three plug stops.

**M-C04 filter frame (r3; DELETED in r4, replaced by M-C10).** Wall r 69.2 to 70.1, flange to r 73.0 (the G10 face, 0.02 above the basket's ledge in the model), band
groove 4.7 x 0.1, two comb bars 2.0 wide at y +-30, under the wall's bottom face and one body with it, with 40 plain slots 1.0 wide x 1.0 deep at the
pack's bottom folds (RL-3; a dia 1.0 end mill; the last tooth 0.8). Mass 15.4 g.

**BP-05 pleat pack, G7 (r3; in r4 the pack is dia 134 in M-C10 and G7 is deleted).** Modelled pleat by pleat: 46 pleats at 3.0, 10 deep, media 0.45, in the dia 138 disc; it sits in the
comb's notches without touching them. Band G7 in the groove, 0.05 a side in the skirt.

**M-K01 basket, BP-28 mesh, S5 cord** (`lid_basket.py`, as the skeleton built it; turned with the cartridge). Bore 147.3, 116 slots
1.5 wide (12.89 cm2 on the CAD), bead on three arcs, three key notches; the mesh bonded at both edges. Cord S5 in the cap's groove,
line to line with the bore.

**Tools** (`lid_tools.py`; flat or standing on z 0). Templates A, B and D are rings with two dia 3.2 pin holes, template C a plain ring 4.0 wide without them (G-20); **template E is the
development of the basket's mesh cone: rho 52.0 to 61.5, 289.2 deg including a 5 mm overlap; it is 112 x 123, so it fits the 305 mm
mesh sheet (definition: UNCONFIRMED, now answered)**. Disc guide dia 138. Hub spanner: opening 96, three notches r 48 to 56.5 at
21 deg for the lugs, handle 25 x to r 150 at 267.5 deg (the widest gap between lugs) with the dia 6 hole at r 130. Nut key: disc
128 / 78 with six dia 3.6 holes on r 58, tongue 20 x 60 bent 50 deg down at r 64 (inside R 2.0, bend allowance 2.51). Pleating press: female comb with 51 ridges and
male comb with 50 teeth, each 1.05 wide x 10 tall at 3.0 pitch (0.45 of media on each side), 170 long, registered by two dia 4 pins;
holding comb that sits on the frame's wall top and holds the top folds while potting (its bars one body with its ring). Coring jig: base with the block pocket and the
saw's exit, guide plate on four legs with a dia 71 bore (the saw's pilot drill comes out: it would leave a 6 mm by-pass hole
through the plug). All CAD choices of the tools are marked [CAD] in `lid_tools.py` and `params.py`.

**Brief 10.10 in these parts.** Item 2 (as simplified by 10.12): M-C02 (acetal, bore 137.68 for 15 C) is the only ring, two ordered
from PCBWay; a PEEK ring is only what a later gas test would need and is not ordered. Item 3: the glass papers
(`proto/order/glass_dome/`) give 68.0 +-2.0 at the hole's upper (smallest-diameter) edge, the same dome as 68.3 at r 46. Item 10:
[L4] rows check the chimney top against the guard floor z 9.5 at 2.8 and 3.0 glass, locked and while turning (0.55 at least, accepted).

**Drawings.** Issue B (29 Nov 2026) for M-D02, M-D05, M-H01, M-H02, M-C01, M-C02, M-C04, M-K01 and the sheet aids; file names keep `_r2`. Every machined and sheet part has its PDF in `drawings/` (sheet parts also a DXF); the glass drawing is in
`proto/order/glass_dome/`. The printed tools M-X02a/b/c and M-X04a/b are ordered from the STEP alone (the printing service takes no drawing).
Finish: aluminium as in the part list with "Anodise only (Type II), NO bead blasting ... 8 to 15 um"; rings and tools as machined / as cut.

## What was checked on the solids (`python3 lid_checks.py`, part of `python3 checks.py`)

**Last run (restyle job, 29 Nov 02:56): 170 checks, 170 ok, 0 FAILED, 0 open** (`out/checks_lid.txt`; L7 is the rim's 19 new rows).
**The lower-lid rows of `checks.py`, lower lid alone** (`python3 review/lid_rows_of_checks.py` -> `out/checks_lower_lid_rows.txt`): 118 rows,
95 ok, 0 FAILED, 23 pending (rows that need the upper lid's parts, which another engineer is changing now): interference over
every pair 0 (the two threads allowed), sweeps, key paths, clearances, process rules, flow areas, masses. The whole-lid `checks.py`
runs once the upper lid is finished.

**Glass at the ends of its tolerances [L1].** Seat plane, height above it (head top z 54.6), edge tube squeeze (circle to the
glass solid), top ring and gland wall to the glass, band to the hole, thread turns:

| Glass | Seat plane z | Height (mm) | Tube squeeze | Top ring to glass | Thread turns |
|---|---|---|---|---|---|
| 3.0, dia 281, nominal | -73.00 | 127.60 | 1.61 | 2.05 | 4.27 |
| 2.8 | -72.88 | 127.48 | 1.55 | 2.12 | 4.41 |
| 3.2 | -73.11 | 127.71 | 1.68 | 1.98 | - |
| 4.0 | -73.58 | 128.18 | 1.95 | 1.70 | - |
| 4.2 | -73.69 | 128.29 | 2.01 | 1.63 | 3.43 |
| dia 282 / dia 280 | -73.70 / -72.31 | 128.30 / 126.91 | 2.02 / 1.21 | 1.63 / 2.47 | - |
| tightest (282, 4.2, edge +0.5) | -74.39 | 128.99 | 2.69 | 0.92 | 3.43 |
| loosest (280, 2.8, edge -0.5) | -72.19 | 126.79 | 0.85 | 2.84 | - |
| tall mould C +2, 4.2, 282, +0.5 | -76.31 | **130.91** (131.8 with our sheets, 132.06 with the puck's +1.15: limit 133.0) | 2.65 | 0.86 | - |
| low mould C -2, 2.8, 280, -0.5 | -70.25 | 124.85 | 0.87 | 2.93 | 4.41 |

The tube's squeeze equals the definition's script within 0.01 in every case. The top ring's least distance is larger than the
script's square-to-the-glass figure (0.86 against 0.61 at the tightest) because the solids measure the true least distance.

**Nozzle and floating ring [L3]** (the ring moved on the solids until its ribs touch the glass, 0.003 resolution; the cap
moves with the nut):

| Glass | Ring moved on the cap | Nozzle gap at the crest | Pad squeeze |
|---|---|---|---|
| 3.0, dia 281, nominal; dia 280 and 282 | -0.003 | 2.006 | 1.00 |
| 2.8 / loosest (280, 2.8, edge -0.5) | +0.010 | 2.009 | 0.99 |
| 3.2 | -0.019 | 2.007 | 1.02 |
| 4.0 | -0.082 | 2.006 | 1.08 |
| 4.2 / tightest (282, 4.2, edge +0.5) | -0.098 | 2.006 | 1.10 |
| tall mould C +2, 4.2, 282 | -0.319 | 2.006 | 1.32 |
| low mould C -2, 2.8, 280 | +0.212 | 2.040 | 0.79 |

The gap stays inside 2.00 +0.08 / -0.05 (definition 7.1: 1.999 to 2.031; the low mould's 2.040 is inside the band) and the
ring uses at most 0.32 of its 1.0 down / 1.2 up travel; the definition's float stack (+-1.10 worst, +-0.32 statistical) adds the
part tolerances that the nominal solids cannot show.

**Lock screw [L2].** At 2.8, 3.0 and 4.2 mm glass: no contact with the nut outside its tapped hole, 3.0 / 3.0 / 2.68 mm of thread
in the lump, the dog 1.075 in the notch, the screw's end 0.49 or more above the cap pushed up to the slot roof. Control: with the
definition's hole (tapped through the lump only) the dog and screw cut 1.7 mm3 (3.0 glass) and 5.0 mm3 (4.2 glass) of the nut's
own thread: correction L-2 is needed.

**Bayonet [L4].** Ears up the entry legs (from 30 mm below), lifted 0.45, turned 20 deg in 1 deg steps, down into the detent: no
contact; the whole cartridge with the basket at five points of the path: no contact. Controls: pulled down without turning, turned
back 3 deg without lifting, and lifted 0.65 all collide (the bayonet, the detent and the slot roof hold). The ring uses 0.45 of its
1.0 down-travel while the cartridge is turned. Posts to the cap 0.7.

**Tools at their fasteners [L5].** Nut key on the posts: no contact, 0.30 to the nut, 2.13 to the glass (2.07 with 4.2 glass,
2.14 with 2.8), the posts pass through it; slid fully up the posts it still clears the glass by 0.95. Hub spanner rests on the hub at
z 3.08 and bears on the lugs over 1.12 mm, 0.42 from them sideways, 3.5 from the glass; turned 3 deg it bears on the lugs. Hex keys: the rim screws (2.0, from above) and
the lock screw (1.5, from below, cartridge out) have straight paths (`checks.py` section 3).


## Flow areas on the model against CAD V4 [L6]

| Section | V4 (cm2) | Definition | Model | Against V4 |
|---|---|---|---|---|
| Hub annulus (slab at z -2, net of ribs) | 13.17 | 13.01 | 13.01 | -1.3 % |
| Slot inlet r 42 (net of spokes and lumps) | 17.15 | 16.84 | 16.79 | -2.1 % |
| Slot at the posts r 58 | 21.98 | 21.98 | 22.14 | +0.7 % |
| Slot upstream of the lip r 74 (ribs counted on the model) | 19.08 | 19.08 | 18.48 | -3.1 % |
| Air-wash nozzle at the crest (definition: ribs subtracted, 9.13) | 9.25 | 9.13 | 9.53 | +3.0 % |
| Carbon face (three plug stops, as the definition) | 34.21 | 33.65 | 33.65 (params; model row in `out/checks_p1.txt`) | -1.6 % |
| Clean plenum entry at the carbon rim | 15.03 | 15.03 | 15.05 | +0.1 % |
| Basket cone, open (`checks.py` 6) | 12.67 | 12.89 | 12.89 | +1.7 % |

The nozzle stays the narrowest section of the fresh-air path. Shadow gap, inlet path, under-deck channel and the rest are the
puck's side of the joint (`checks.py` section 6).

## Open for the lead (also in INTERFACES.md)

1. **L-3, the magnet ring: VOID** (brief 10.12 removed the magnets; the cap has the definition's three plain plug stops).
2. **The nozzle ring's lip: CLOSED, kept at 1.13 (finishing job).** The root is measured square to the upper slope down to the
   outer face r 75.5 under the nose. Reaching 1.5 means filling the undercut under the nose (r 75.5 to 76.0), and the nose is
   the nozzle's exit edge (definition 4.6), so it is a flow change: the rule of the job keeps it. The thin section is written
   as intended on the ring's drawing and in the remarks of `order/M-C02_nozzle-ring.md`: the shop confirms it in the quote.
3. L-1, L-2, L-4, L-5 are built as described; the lead confirms them with the definition's next revision.
4. CLOSED: `boards.py` places both released board STEP files by their outline-note transforms (the Hall board is removed).

## Not confirmed (also in `out/unconfirmed.txt`)

The glass factory's section (gate G3); The machining shop's (PCBWay's) acceptance of the keyseat cut, the M87.6 thread milling, the 1.2 web over dia 329,
thread masking, inspection reports; the 2 x 3 tube (BP-44, no-name listing); the dog point's length;
the plug's size after coring; the media's thickness for 3.0 pleats; RTV108 on anodised aluminium at 200 C.
