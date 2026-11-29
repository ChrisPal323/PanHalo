# P1 design notes: the points the lead's rulings changed, worked out to dimensions

Revision 1, 24 November 2026 (CAD skeleton job). Every number comes from `params.py` and the CAD built from it
(`python3 checks.py` reproduces the check values; the studies in `studies/` reproduce the estimates). Sketches cut
from the CAD are in `drawings/sketch_*.svg`. Tags: [rule 8] lead ruling, [arch] architecture, [R1]/[R2] research,
[V4] CAD V4, **(est.)** estimate, **UNCONFIRMED** not checked against a datasheet or a part in hand.

## In plain words

- **The fan drum (Module B) is 18 mm taller than CAD V4 and stays 123 mm across.** The bought blower lies flat on a
  soft silicone sponge, its outlet blows into a short ramp that turns the air 30 degrees up into a seam over one
  third of the drum (120 degrees, on the side away from the pan handle). There is no air chamber over the blower:
  the drum's top rests on the blower. The seam's opening is 13.0 cm² or more at every section, as V4.
- **The grip head's top is 162.5 mm above the pan rim** (target 163). The power board sits on a small aluminium
  plate that lies on the blower's top face; the blower's own air cools the plate through its housing.
- **The basket is turned and milled aluminium, 1.0 mm walls, 71 g** (the printed steel one was about 306 g). Its
  cone has 116 slots 1.5 mm wide: 12.9 cm² of opening, more than V4's 12.7. The food room under the basket stays
  30.0 mm.
- **The rim with the thinner rings works without a stiffener.** The thin rings act as springs that hold the dome's
  flange; the worst stress is about two thirds of what the aluminium allows. The rim weighs 421 g.
- **The whole lid with Module B weighs about 1,280 g** (target 1,300), counting the blower at the heavy end of its
  range. The margin is small (20 g); section 4 lists four ways to gain 40 to 50 g more if the real parts come out
  heavier.
- **Three points need the lead:** the food room under the basket's flange is 0.65 mm less than V4 (the flange
  grew on the food side); the basket's hold on the cartridge cannot be the three snap fingers of the architecture in
  the space the frame leaves (an O-ring detent is proposed); the fire thermostat must be bought with leads 200 mm or
  longer. The full list is in section 7.

---

## 1. Module B drum without a distributing plenum (rule 8, height)

### 1.1 What sits where (section at 180 degrees, the seam side)

```
 z
 60.0 ─┬──────────── head underside ────────────┐
       │  neck Ø56 (part of the drum top)       │
 59.5 ─┤  power board parts (12.0 max)          │
 47.5 ─┤  power board Ø50 ▬▬▬▬▬▬▬▬▬▬             │
 45.9 ─┤  gap pad 0.4                           │  drum top M-T01 (MJF): skin 1.5, crowned
 45.5 ─┤  plate Ø58 × 2.0 (6061) ████  ─┐        │  z 47.0 inside r 40, z 45.0 at the R4 edge
 43.5 ─┼──────────── blower top ────────┼─skin──┴──────────┐  R4
       │                                │  crawl 2.0      ╲ │  cap band 4.0
       │                                │                  │ ┐ 41.0 seam top
       │    BLOWER 75.7 × 75.7 × 30     │  diffuser     ╱╱ │ │  seam 30°, 11.25 normal,
       │    (outlet on this side,       │  chamber    ╱╱   │ │  12.99 on the face
       │     z 15.5-41.5, UNCONFIRMED)  │ outlet→  ╱╱ ramp  │ ┘ 28.0 sharp lower lip
 13.5 ─┤────────────────────────────────┤      ╱╱ 30°      │
 11.7 ─┤ sponge 3.2→1.8 ▒▒▒  deck 1.5    ╲___╱╱____________│ wall r 60-61.5
 10.2 ─┤ guard ═══ (z 9.5-10.0)    fresh-air channel 6.5   │
  3.7 ─┤ hub top                                     drum foot z 0.14
     r 0            30.5            38.35     55.2        61.5
                  deck hole    blower side  seam entry   drum face
```

To-scale versions: `drawings/sketch_moduleB_drum_180.svg` (drum and neck), `sketch_moduleB_section_180.svg`
(whole lid), `sketch_moduleB_section_30.svg` (closed side), `sketch_moduleB_plan.svg` (plan).

### 1.2 The numbers

| Item | Value | Basis |
|---|---|---|
| Drum diameter | **Ø123.0** (wall r 60.0 to 61.5) | V4; the blower is located by its body, so its unknown inlet offset no longer grows the drum (1.3) |
| Drum foot | z 0.14 (V4 0.30 over a 0.16 mm frit: the PC dome has none) | shadow gap 18.93 cm² as V4 |
| Deck | top z 11.7, underside z 10.2 outboard (fresh-air channel 6.5 mm, 17.15 cm² at r 42, as V4); hole r 30.5 | arch 3.2; decided |
| Blower | z 13.5 to 43.5, body centred on the axis, sides along x and y, outlet side facing 180 degrees | R2 body 75.7 × 75.7 × 30 |
| Sponge under the blower | 3.2 mm closed-cell silicone (new bought part BP-42), squeezed to 1.8: a seal ring r 31.5 to 35.5 round the inlet, four corner pads, two side strips | decided: it takes the whole stack-up (1.4) |
| Drum top | **edge (top of the R4 cap band) at z 45.0 = +18.0 over V4's 27.0**; skin 1.5; crowned to z 47.0 inside r 40 | rule 8 "about 17 to 18" |
| Seam | **120 degrees, from 120 to 240** (centred on 180, away from the pan handle at +x); 30 degrees up; normal width 11.25; face opening z 28.0 to 41.0 (12.99 tall); passage 7.27 long along the flow (r 55.2 to 61.5); lower lip wall 1.5 normal to the passage, edge as printed (rule 8.13) | decided (1.4) |
| Seam areas | entry (r 55.2) **13.01**, net at the struts (r 58.35, two struts of 1.5) **13.41**, exit (r 61.5) **14.49 cm²** (V4: 13.04 / 13.43 / 14.36) | rule 8: 13 cm² or more |
| Struts | two, 1.5 wide, at 158 and 207 degrees (38 / 49 / 33 degree spacing: uneven against a tone), r 57.0 to 59.5 (recessed 2.0), part of the drum top, standing on stop faces of the passage floor: the seam width is set inside one part | arch 3.2, R1 6.6 |
| Diffuser | the passage floor continues inward as a 30-degree ramp down to the blower outlet's lower edge (z 15.5 at r 39.85): the ramp is the outlet lobe's floor; the drum top's skin is its roof; two side walls at 120 and 240 degrees close it; the rest of the drum (240 degrees) is closed | rule 8 |
| Drum height | 44.86 mm from the foot to the edge (V4 26.7) | |
| Closed part of the drum | the wall rises to z 41.0 and carries the drum top's cap band (spigot and stop to be drawn by the puck engineer) | |

### 1.3 Why the blower is located by its body, not by its inlet (change against the architecture)

The architecture located the blower on a spigot in its round inlet and sized the drum from the corner radius
measured about the inlet axis: Ø123 if the corners stay inside r 58, up to Ø131 if the axis is 6 mm off the body
centre. The offset is UNCONFIRMED (gate G2). Locating the **body** on the drum's axis instead (two datum ribs on the
+x side at y ±20 and one on the +y side at x +15, each 0.3 mm off the largest body, 76.7 mm; sponge strips on the
-y side; a rib of the drum top at the -x top edge) puts the corners at r 54.24 with the tolerance, 5.76 mm inside the
wall, **whatever the inlet's offset**. The cost is that the inlet can sit up to 6 mm off the axis: the deck hole is
r 30.5 so that an inlet up to Ø48 offset 6 mm stays inside it, and the carbon (Ø66) is under it in every case.
No dimension of the blower's inlet edge is relied on.

### 1.4 The seam arc: 120 degrees, and why not 180

The blower blows out of one end of one flat side. The space between that side and the drum wall (the outlet lobe)
spans the 90 degrees between the side's two corners. Seam beyond the corners is fed only through the gap between a
corner and the wall: 5.76 × 31.8 mm = 1.83 cm² each. A 1-D network estimate (`studies/seam_study.py`; seam loss
coefficient 1.2 from V4, corner gap 1.5, est.) gives:

| Arc | Normal width for 13.0 cm² | Face height | Beyond each corner | Speed at the far ends / centre | Seam loss at Medium |
|---|---|---|---|---|---|
| 120 | 10.9 (11.25 drawn) | 12.6 (13.0) | 15 deg | **0.71** | 11.0 Pa |
| 135 | 9.8 | 11.3 | 22.5 deg | 0.60 | 12.6 Pa |
| 150 | 8.8 | 10.1 | 30 deg | 0.53 | 14.3 Pa |
| 180 | 7.3 | 8.4 | 45 deg | 0.45 | 18.0 Pa |

120 degrees is chosen: the far ends of the seam still blow at about 70 % of the centre's speed, and the loss is the
lowest. The price is the look: a 13 mm tall dark opening over a third of the drum, where V4 had a 4.6 mm seam all
round. If the lead prefers a thinner seam, `seam_arc` is one parameter (135 degrees: 11.3 mm tall, far ends 60 %).
The blower's jet (dynamic pressure about 22 Pa at its outlet) is not in this estimate; it makes the seam stronger
in front of the outlet whatever the arc. The spreader arc M-FB03 of order 1 stays as the fall-back if test A7 shows
a weak end. The seam passage is short against its width (length 7.27, width 11.25): the jet may leave flatter than
30 degrees; test A7 checks the angle with smoke. P1 with Module B does not test the ring seam of the simulations,
and the fresh-air gap opposite the outlet draws room air (rule 8): the documents must say so.

### 1.5 Air path from the chimney to the seam (areas)

| Section | Area | V4 | Note |
|---|---|---|---|
| Carbon face Ø66 | 34.21 cm² | 34.21 | kept |
| Carbon top to guard | 3.25 mm (0.65 at the magnet bosses) | 1.25 mm | meets spec D1 (3 mm), as the architecture |
| Guard (Ø4 on 4.8 hex, 63 % open) under the deck hole | 15.2 cm² of whole holes inside r 28.5; about 18 cm² counting the part-covered holes | - | the deck covers the guard outside r 30.5 |
| Approach to the blower's inlet | **16.1 cm²**: the guard's open area under a Ø47 inlet plus the 3.5 mm radial gap round the inlet's rim | V4 eye 13.19 | 93 % of the inlet's own 17.3 cm² (inlet UNCONFIRMED) |
| Inlet face above the guard | **3.5 mm** | V4 6.0 to the eye | **the datasheet's minimum inlet clearance is UNCONFIRMED** (the Same Sky drawing could not be read here). The flow comes from below through a perforated plate the size of the inlet, so the usual "keep a quarter of the inlet diameter clear" rule for a side-fed inlet does not apply directly; if the drawing asks for more, the guard can drop 2.0 mm (carbon gap 1.25 as V4, approach 5.5 mm) |
| Blower outlet | about 30 × 26 = 7.8 cm² | - | UNCONFIRMED (R2) |
| Diffuser | grows from the outlet to the seam entry over 16 to 22 mm; the 30-degree ramp below, the skin above | - | |
| Corner gaps (feed the seam beyond the corners) | 1.83 cm² each | - | |
| Seam entry / net / exit | 13.01 / 13.41 / 14.49 cm² | 13.04 / 13.43 / 14.36 | ≥ 13.0 everywhere |

**Pressure** (`studies/moduleB_pressure.py`, on the architecture's own 1-D model, est.): removing the plenum takes
off its 4.5 Pa; the one-sided seam adds 2.1 Pa, the thicker cone wall 1.7 Pa (1.6.2 below), the inlet approach about
1 Pa. Medium needs **138.0 Pa (architecture 137.6)**: the blower's speeds are unchanged, 88.9 % at Medium with a clean
filter and 99.5 % with the filter due.

### 1.6 The plate, the power board, the thermostat and the probe

| Part | Where | Why |
|---|---|---|
| Plate M-T02 | 6061, Ø58 × 2.0, **lying on the blower's top face** (z 43.5 to 45.5) inside the neck, its rim under the drum top's skin lip and held up by three printed hooks on a 0.6 mm chamfer | With no plenum there is no air under the drum top. The blower's top housing is cooled from inside by the full air flow (5 L/s at 72 C): it is the best heat sink in the drum. Heat path: board, gap pad, plate, the blower's 1.5 to 2 mm plastic housing : the boost converter's 0.7 W at Medium warms the plate about 5 to 8 K above the exhaust gas (housing about 0.3 W/K in series with its inside convection about 0.2 W/K, est.): about 77 to 95 C over the cooking range (the architecture's 79 to 92 C; the LM75 derates the fan at 105 C). The extra heat into the blower housing is small against the motor's own loss |
| Power board M-E02 | on a 0.5 mm gap pad cut to its outline, z 45.9 to 47.5; three M3 × 10 countersunk screws up from the plate's underside (flush), nylon washers and nylocks on top | Nothing may stand below the plate (the blower is there); tapped holes in 2.0 mm aluminium would leave the screw tips touching the blower |
| Fire thermostat BP-12 | **in the exhaust gas**: lying on the diffuser ramp at 200 degrees, r 51.6 (1.5 mm from the largest blower body), its leads through a grommet in the side wall at 240 degrees | rule 8.16 "in the exhaust gas after the blower where the drum allows it": it does. **Its leads must be 200 mm or longer** (UNCONFIRMED for the R2 listing; nothing may be soldered) |
| Exhaust probe BP-04 | its bead at the seam entry, 180 degrees, r 55.2, mid-height, 22 degrees from the nearest strut; clipped to the drum top's seam roof | mixed gas just before the seam |
| Sensor tab M-E03 | on the deck top in a 0.5 mm pocket, radial at 270 degrees, r 30 to 54; Hall at r 33.25 under the blower (parts 0.6 mm tall or less there), terminal in the -y lobe | 4.3 mm above the magnet's face: about 20 mT cold, 18 mT at 120 C, against 7 mT or less to operate (est.) |

**Wires.** All drum wires gather in the -y lobe (between the blower's -y side and the wall) and reach the neck
through a **2.0 mm crawl space** under the crowned skin, then up through notches in the plate and the power board at
270 degrees (INTERFACES B2). A rib under the skin along the blower's -x top edge keeps the exhaust out of the crawl
space and the neck.

### 1.7 Stack-up of the blower (why the sponge)

Blower height ±0.5 (est.), deck ±0.3 (MJF), drum top's contact faces ±0.3, gasket ±0.15: ±0.68 root-sum-square,
±1.25 worst. A 1.6 mm solid gasket cannot take that. The 3.2 mm closed-cell sponge squeezed to 1.8 nominal ranges
1.1 to 2.5 (22 to 65 % squeeze) over the root-sum-square band; the blower's top is always hard against the plate
and the drum top's corner pads, so the crawl space and the plate's position do not move. The blower's bottom face
can come down to z 12.82 at the worst: 0.4 mm above the Hall switch's top (INTERFACES B4).

---

## 2. The machined aluminium basket M-K01 (rule 8, mass)

### 2.1 Shape

CAD V4's inside shape is kept: drum Ø147.3 inside, flange top at z -35.65 at r 50 falling 1.0 outward, cone 38
degrees from r 41 to r 50 (its food-side line as V4), drip dish Ø82 with its underside at **z -43.0: the food room
stays 30.0 mm**. Wall **1.0 mm** (rule: 1.0 to 1.2) everywhere:

- the dish and the cone grow inward (the dish's floor rises from -42.65 to -42.0; the dirty plenum over the dish
  goes from 30.0 to 28.3 cm², still the widest section of the fume path);
- the flange keeps its top (the 14.61 cm² passage over it, which feeds the outer half of the filter, is kept) and
  grows **0.65 mm on the food side: the headroom under the flange is 36.35 / 35.35 mm instead of 37.0 / 36.0 (OPEN
  for the lead)**. Growing it upward instead would make that passage 12.4 cm², the narrowest of the fume path;
- the rim top moves from -19.4 to -19.7, so that it stays 0.3 mm under the cartridge cap's thicker wall (V4's gap).

```
   -19.7 ┐ rim (3 key notches 1.3 x 1.2)                            r 73.65 inside / 74.65 outside
         │ ▲ detent bead 0.4 x 1.2 at z -22.3 to -23.5
         │
  -31.05 ├──┐ ledge 1.0 lip, r 71.0 (G10 land 2.0 under the frame)
         │  │ (undercut below: lathe)
  -35.65 ╰──┴──────────────── flange top (falls 1.0 to the drum) ──╮ r 50
  -36.65  ══════════════════ flange underside (food side, +0.65) ══╯ ╲  cone 38 deg, 116 radial slots
                                                                     ╲ 1.5 wide, r 41.9 to 48.1 (inner surface)
  -42.0   ═════════════ dish floor (inside) ═══════════════════════╮  ╲
  -43.0   ═════════════ dish underside: food room 30.0 ════════════╯───╯ r 41
```

To scale: `drawings/sketch_basket_section.svg`.

### 2.2 Slots

| Item | Value |
|---|---|
| Slots | **116 radial slots, 1.5 wide**, cut by a Ø1.5 end mill with its axis vertical (milled from above), first at 1 degree, every 3.10 degrees |
| Length | the whole band between the margins: **7.81 mm along the cone's inner surface**, r 41.94 to 48.11 |
| Margins | lowest slot edge **1.00 mm above the dish floor** (inner surface, vertical: V4 rule 1.0, grease film); highest edge **0.90 mm below the cone/flange corner** (along the cone: V4 rule 0.9) |
| Open area | **12.89 cm²** measured on the cone's surface, as V4 measured its holes (V4 12.67; rule ≥ 12.7). The CAD's removed volume divided by the wall gives the same 12.89 |
| Through the wall | a flow crossing the 1.0 mm wall along its normal sees **11.53 cm²**: the vertical cut through a 38-degree wall offsets the slot's two faces by 0.78 mm along the cone. That costs about 1.7 Pa at Medium (est., in 1.5) |
| Webs | 0.81 mm between slots at their inner end, 1.07 at the outer end (JLCCNC's machined-metal minimum 0.8) |

**The limit, stated plainly:** with V4's band, V4's margins, a 1.0 mm wall and the dish kept at z -43.0, radial
slots 1.5 mm wide reach 12.9 cm² only with webs at the 0.8 mm machining minimum. With 1.0 mm webs they give 11.8 cm²
(`studies/basket_slots_study.py`). Printed stainless (the ruling's fall-back) is worse, not better: its thicker
walls shorten the band further and round holes on 2.0 mm pitch give about 9.9 cm². If JLCCNC refuses 0.8 mm webs, the
two ways back to 12.7 are slots that widen from 1.5 to 1.85 mm at their outer end with a constant 0.8 to 1.0 web
(12.0 to 12.9 cm²), or 0.65 mm off the food room under the dish (13.2 cm² at 0.8 webs). Both are the lead's call.

### 2.3 Mesh sleeve and retainer

The two layers of 40-mesh 304 cloth (BP-28, 0.6 mm together) are cut flat as a sector of the cone's development
(pattern from the CAD: slant 7.9 mm usable, radii from the cone's inner surface) with a 5 mm overlap, and laid on
the cone's inner surface from the dish floor to the cone's top corner, covering every slot. Gravity holds the sleeve
on the cone (it is on the cone's upper face). Its top edge is held by **M-K02, a split ring of 0.5 mm 304, 3.0 mm wide,
laser cut**, whose outer edge is sprung against the mesh just below the corner; the spring force pushes it up the cone
into the corner, where a 0.4 mm lip turned into the corner (lathe) keeps it from riding out onto the flange. The ring
lies flush below the flange top, so the passage over the flange is untouched. It is levered out with a pick for
cleaning.

### 2.4 How it hangs on the cartridge (rule 8.8: re-checked with aluminium)

The architecture hangs the basket on three POM snap fingers of the cap, about 12 mm long. **They do not fit where
the parts are now:** below the cap's skirt (which ends at z -21.0) the filter frame's wall (r 72 to 73) runs down to
the ledge, leaving 0.65 mm to the basket's wall; a 1.5 mm finger needs about 2 mm. Two ways, for the lid engineer
and the lead:

1. **Recommended: an O-ring detent.** The 1/8 in silicone cord (BP-09, the G5 seal) sits in a groove of the cap's
   skirt; the skirt is extended down to z -24.5 by taking 3.5 mm off the frame wall's top. The cord squeezes 0.6 mm
   against the basket wall (19 %) and passes the basket's 0.4 mm bead at z -22.3 to -23.5 when the basket is pushed
   up: a soft click, held by the bead, released by a firm pull. The bead is already drawn.
2. Three fingers through three 8 mm notches in the frame's wall, catching under the same bead.

**Thermal check (aluminium):** POM grows 0.51 mm more than 6061 in radius at r 73 over +80 K (fits.py). Cold the
cord is squeezed 0.6 mm (19 %), hot 1.1 mm (35 %): both inside silicone's range, and the detent holds harder hot. With
fingers the hot interference would grow from 0.5 to 1.0 mm: finger strain doubles to about 1.6 % (POM, acceptable
for a few hundred cycles, est.). The basket (71 g, about 0.7 N) needs a hold of a few newtons.

### 2.5 How a machine reaches every surface

The basket is a revolved part with 116 slots and 3 notches. Recommended route (JLCCNC turning plus milling;
turning is UNCONFIRMED on JLCCNC's page, R1 lists it from memory):

| Surfaces | Operation |
|---|---|
| Inside: rim, drum wall, detent bead, ledge lip and its undercut, flange top, cone, dish floor, the retainer's corner lip | CNC lathe, first chucking (held on the outside of the rim band) |
| Outside (food side): drum, flange underside, cone, dish underside | CNC lathe, second chucking on a soft-jaw mandrel in the drum |
| 116 slots | 3-axis mill, vertical spindle, from above: Ø1.5 end mill with a 25 mm reduced neck (the cone is 22 to 24 mm below the rim), part on a fixture under the rim. Alternative from below (short reach), deburring the inside |
| 3 key notches | same set-up, Ø1.0 end mill from above |

**3-axis mill only** (no lathe): every surface is reachable from above or from below except the undercuts: the
bead's lower flank and the ledge lip's underside. With `bk_ledge_style='solid'` (a solid band under the ledge, +13 g)
only the bead remains, cut from above with a Ø3 lollipop cutter (0.4 mm undercut).

### 2.6 Mass

**Basket 70.8 g** (CAD, 6061 2.70 g/cm³), mesh sleeve 4.3 g, retainer 3.0 g: **78 g** (V4's stainless basket and
sleeve 75.9 g; the architecture's printed 316L basket about 306 g). Anodising adds well under 1 g. With 1.2 mm walls
the basket would be about 83 g.

---

## 3. The rim with the lighter stack (rule 8, mass)

### 3.1 Stack (assembled, from the pan up; z in the CAD frame)

| z from | z to | Part | Radial extent |
|---|---|---|---|
| -77.0 | -74.0 | M3 socket heads on washers, below the seat plane: 12 at r 117.5 (inside the 10 in pan), 16 at r 165.5 (outside the 12.5 in pan) | |
| -73.5 | -72.5 | inner band M-D03 / outer band M-D04, 5052 1.0 | r 114-121 / 162.5-168 |
| **-73.0** | **-71.0** | **silicone ring SR-01, 2.0 (its underside is the seat plane); 1.5 under the bands** | r 114-168 |
| -72.5 | -71.0 | three M3 washers in a Ø8 hole of the silicone at every screw: the hard stop that sets the silicone's 25 % squeeze under the bands | |
| -71.0 | -70.0 | seat ring M-D02, 5052 1.0 | r 114-168 |
| -70.0 | -68.75 | lower dome gasket SR-02, 1.6 (drawn squeezed; see 3.3) | r 138.5-150.5 |
| -68.75 | -65.75 | **PC dome flange, 3.0** | r 138.4-150.0 |
| -65.75 | -64.5 | upper dome gasket SR-03, 1.6 | r 140.3-150.5 |
| -64.5 | -63.5 | dome clamp ring M-D05, 5052 1.0 | r 140.5-168 |
| -70.0 | -64.5 | spacer Ø6 × 5.0 + washer 0.5 at each outer screw | r 165.5 |
| -63.5 | -59.5 | nylock nuts on the outer screws (M3 × 16); plain nuts on the inner screws (M3 × 8) on the seat ring, inside the dome | |

To scale: `drawings/sketch_rim_section.svg`. Against the architecture: the seat ring's top is at z -70.0 either way
(2.0 + 3.0 there, 1.0 + 2.0 here, plus the 1.0 band moved under the silicone), so **the dome keeps 2.0 mm more of its
sphere: its flange now spans r 138.4 to 150** (inner surface meets it; outer surface at r 139.95). The clamp ring's
inner edge is 1.45 mm (radially) clear of the dome's outer surface: it centres the dome within ±1.5 and lets it grow.
The inner band narrowed to 7 mm (r 114-121) round the r 117.5 screws: 5.5 mm inside the 10 in pan's inner face.

### 3.2 Why the washer stops

Without a hard stop the screws' clamping force goes through the silicone under the bands: a snug M3 (about 1 kN)
on 360 to 680 mm² of 60A silicone would crush it by 40 % or more and extrude it. Three standard washers (1.5 mm) in a
Ø8 punched hole carry the force; the silicone is squeezed 0.5 mm (25 %) and no more.

### 3.3 Stiffness check (`studies/rim_stiffness_study.py`, axisymmetric thin-plate model, est.)

| Case | Result | Limit |
|---|---|---|
| **A. Assembly:** the spacer stack leaves 5.5 mm where the free stack (1.6 + 3.0 + 1.6) is 6.2: 0.7 mm interference | the two 1.0 mm rings bend 0.33 mm each at the flange and clamp it with **about 710 N**; ring stress **87 MPa**; the gaskets squeeze only about 0.03 mm (contact pressure 0.08 MPa: ample against tens of pascals) | 5052-H32: yield 193 MPa, allowable 129 (2/3) |
| A, gasket sheet thickness tolerance (±0.2 each, est.) | interference 0.25 to 1.15 mm: stress 30 to 140 MPa | **the founder measures the 1/16 in sheet; the spacer stack (spacer + 0, 1 or 2 washers) is chosen so that the interference is 0.4 to 0.9 mm** (50 to 112 MPa, clamp 400 to 900 N) |
| **B. The lid's weight on one side** (half the lid, × 2 for a dynamic set-down, 12.5 N, at one point of the outer edge r 168; the seat ring alone over a 40 mm width) | tip deflection **0.10 mm**, stress 33 MPa | |
| **C. Lifted by the head** (the rim's 337 g hang from the clamp ring, × 3) | 9.9 N against the 710 N preload: the flange stays clamped | |
| **D. Lifted by one hand at the rim** (the whole lid, × 2) | 25 N against about 39 N of friction hold over 100 mm of arc (μ 0.5) | |

**No stiffener is needed.** Two side effects to know: the seat ring dishes about 0.3 mm at the flange's radius under
the clamp, so the seat plane under the 11 and 12 in seats is about 0.3 mm lower than at the 10 and 12.5 in seats
(the 2 mm silicone takes it); and the 1.0 mm seat ring is floppy on its own: handle it flat until the rim is screwed
together.

### 3.4 Mass of the rim

| Part | g |
|---|---|
| Seat ring M-D02 (5052 1.0, r 114-168) | 127.5 |
| Inner and outer bands M-D03, M-D04 | 28.5 |
| Dome clamp ring M-D05 | 71.0 |
| Silicone ring SR-01 (2.0) | 105.6 |
| Dome gaskets SR-02, SR-03 | 28.9 |
| Screws, nuts, washers, washer stops, spacers (12 inner, 16 outer) | 59.8 |
| **Rim** | **421.3** (architecture: about 707 with its 2.0 / 3.0 / 1.5 stack) |
| Dome M-D01 (PC, R172 × 3.0, flange r 138.4-150, 12 taped holes) | 280.3 |

---

## 4. Mass budget against 1,300 g (P1 with Module B)

From the CAD volumes where the part is drawn (`python3 assembly.py`; `out/masses.csv` has every part), bought parts
and boards at their listed or estimated masses.

| Group | Parts | g |
|---|---|---|
| Dome | M-D01 | 280.3 |
| Rim | M-D02..05, SR-01..03, hardware | 421.3 |
| Hub and nut | M-H01 19.8 (skeleton), M-H02 20.5, G1 2.1, G2 5 | about 47 |
| Cartridge | cap (POM) 33.8, chimney 7.2, frame 6.2, carbon 24 (est.), pleat pack + potting 20 (est.), magnets 0.1 | 91.3 |
| Basket | M-K01 70.8, mesh 4.3, retainer 3.0 | about 78 |
| Module B drum | lower drum 47.8, drum top + neck 25.3, guard 7.2, clamp ring + G3 1.9, **blower 100 (worst of 80-100)**, sponge 1.2, plate 13.5, gap pad, tab 1, thermostat 2, probe 3 | about 204 |
| Power board | 12 (est.) and its screws | about 14 |
| Grip head | shell 23, ring 3.3, top cap 4.6, button 2.3, head board 15 (est.), battery pack 56 (est.), foam, cable 6, screws | about 115 |
| Not drawn | wires, small screws, cartridge O-ring and gaskets, cell probe, tapes, clips (est.) | 27.5 |
| **Total** | | **about 1,280** (the exact figure is in `out/checks_p1.txt`) |

**Margin 20 g, with the blower counted at 100 g.** The estimates that could move it: the blower (80 to 100 g), the
battery pack (about 56), the boards (27), the MJF parts (±10 %, the skeleton parts gain ribs and bosses). Four ways to
gain 40 to 50 g if needed, in the order recommended:

1. Windows in the dome clamp ring between the flange and the screw circle (r 153 to 161, spokes at the screws): −18 g.
   It is not a pan backing; it becomes a softer spring (re-run case A).
2. Narrower dome gaskets (6 mm strips under the clamp line instead of the flange's full width): −12 g.
3. 12 outer screws instead of 16 (spacing 87 mm): −10 g.
4. 1.0 mm instead of 1.5 mm MJF walls on the lower drum where it carries no load (wall above the deck): about −8 g.

The dome (280 g) is the largest single part; a 2.5 mm wall would save 45 g but is a change to the PC dome's quote
and is not proposed.

## 5. Height of the grip-head top

| z | What |
|---|---|
| -73.0 | seat plane = pan rim |
| 43.5 | blower top = plate underside |
| 45.5 / 45.9 / 47.5 | plate top / power board underside / top |
| 59.5 | power board parts, 12.0 above its top face (estimate of the mated plugs; the board job confirms) |
| 60.0 | head underside (neck top) |
| 61.5 / 62.5 / 82.5 | head floor top / pack bottom on 1.0 foam / pack top (Ø20 worst case) |
| 84.0 / 85.6 | head board underside / top (1.5 above the pack) |
| 86.6 | light-ring entry face (LEDs 0.8 tall) |
| 88.0 / 89.5 | top cap underside / **top of the head** |

**The head's top is 162.5 mm above the pan rim** (target "no more than about 163"; architecture 172.9). Each mm the
power board's mated plugs need above 12.0 raises it by 1 mm; with 13.0 it would be 163.5. The finger room under the
head is 13.0 mm at r 40 (V4 rule 10).

## 6. What the models use that is not confirmed (worst case modelled)

`out/unconfirmed.txt` lists every item with its range; the main ones:

1. Blower (gate G2): outlet end, size and height; inlet diameter (43 to 48) and offset (0 to 6); lead exit; holes;
   mass; outline tolerance (±0.5 used); the datasheet's inlet clearance. The design depends on none of the inlet's
   features and accepts either outlet end; the diffuser's guide vanes (if test A7 asks) are drawn after G2.
2. Battery pack (gate G3): Ø19 to 20 × 68 to 71 and the lead exit; Ø20 × 71 and an 8 mm bend zone are modelled.
3. KSD9700: leads 200 mm or longer needed (not stated in the R2 listing).
4. Closed-cell silicone sponge (BP-42, new): product, rating (200 C or more) and its compression force.
5. Pluggable terminals with plugs: height (12.0 mm allowed above the power board).
6. JST-XH plug heights (9.8 mm mated, recalled); USB-C body (8.94 × 3.26 × 7.35, recalled).
7. JLCCNC: 0.8 mm webs in 6061 (the slots), turning, anodising; the Hall switch in a 0.6 mm tall package in JLC's
   library (the board job found DRV5033 in SOT-23, which is 1.1 mm: too tall).
8. Gasket sheet thickness (sets the rim clamp, 3.3).

## 7. Points for the lead

1. **Food room under the basket's flange: 36.35 / 35.35 mm instead of 37.0 / 36.0** (2.1). The dish keeps 30.0.
   Alternatives: accept; or flange 0.8 mm (JLCCNC's minimum, -0.45); or thicken it upward and accept the passage
   over the flange becoming the narrowest fume section (12.4 cm²).
2. **The basket's hold:** the three POM fingers do not fit beside the frame; an O-ring detent on a longer cap skirt
   is proposed (2.4).
3. **Cone slots need 0.8 mm webs** to reach 12.7 cm² (2.2). If JLCCNC asks for more, slots widening to 1.85 mm at
   their outer end, or 0.65 mm off the food room under the dish.
4. **Seam arc 120 degrees:** a 13 mm tall opening over a third of the drum; 135 degrees makes it 11.3 mm with weaker
   ends (1.4).
5. **Thermostat leads 200 mm or longer** (1.6).
6. Rim clamp: the founder sets the spacer stack from the measured gasket sheet (3.3).
7. Mass margin 20 g (4): the clamp-ring windows are the first lever if the real parts weigh more.
