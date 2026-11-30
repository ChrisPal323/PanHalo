# Round r4: the replacement filter cartridge. Design definition of the part (30 November 2026)

**Status: first full issue, for review.** Nothing here has been built. The model follows after the reviews and the
closing revision.

What this file is: the definition of the cartridge as a part (the printed frame M-C10, its top grid, its seal, the pack
and the carbon in it), with numbers and the check behind each number. How the cartridge is made, changed and cleaned,
its life and the product version are in `R4_cartridge_use.md` (another engineer wrote it at the same time; section 10.6
lists where the two files must be brought together).

Frame of reference: r from the lid's axis, z up, mm. z = 0 is the glass's outer surface at r 46. Every height is for
the cap locked on the nut, 3.0 mm glass. Angles are the frame's own; the cartridge fits at any angle.

How the numbers were checked:
- `proto/docs/r4/lid/cart_mockup.py` builds the frame in CadQuery and puts it into the r3 cap, nut, hub, glass, nozzle
  ring and basket (the r3 modules, imported unchanged). It prints every clearance, overlap, flow area and the mass
  (`cart_numbers.json`) and draws the section `cart_section_2d.png`. Marked [mock-up] below.
- `proto/docs/r4/lid/cart_calc.py` holds the hand calculations: seal, leaks, thermal growth, pressure loss, strength
  (`cart_calc.json`). Marked [calc] below.
- Elastic data of silicone and of hot nylon, friction and every force are estimates: (est.).

![section](lid/cart_section_2d.png)

## 1. In plain words

- The cartridge is **one unit shaped like a top hat**. The brim is a ring with the pleated filter in it. The crown is a
  cup that holds the carbon and goes up into the cap's chimney. Three thin spokes join the two. The frame is one
  printed nylon part (M-C10, 16 g). A small printed grid (M-C11) closes the cup.
- **Changing it:** lay the lid upside down, pull the basket off, take the cartridge by its **two finger tabs** and lift.
  Drop the new one in, cup first, at any angle. Push the basket on. No tool, no sealant.
- **The cap M-C01 does not change at all.** The basket gets one notch in its rim (the "is a cartridge in?" window).
  The aluminium frame M-C04, the band G7 and the carbon wrap G8 are deleted.
- **Four things differ from the lead's baseline, each because a calculation forced it:**
  1. **The pack is dia 134, not 138.** Printed nylon grows about 0.5 mm in radius more than the aluminium cap between
     20 and 104 C. The baseline ring (0.45 mm from the bore) would jam hot. A flat 0.8 mm band cannot follow a gap that
     runs from 0.1 to 1.0 mm. So the ring is 2 mm smaller and the seal is a **soft silicone lip** that bends.
  2. **The cup has no soft seal.** The gap round it is 0.5 mm wide and 18.7 mm long. Only 0.2 to 1.4 % of the air
     slips past the carbon there (calc). A band would add force and could jam hot.
  3. **The carbon is dia 64 x 15.5 mm, not 66 x 20.** The cup must sit between the chimney's mouth and the three plug
     stops. That is 27 % less carbon than R12 counted on.
  4. **The handle is two tabs on the dirty side, not the spokes.** In the upturned lid the spokes are behind the pack.
     And there are **no comb bars**: spokes above and bars below would trap the pack, which could then not be put in.
- **What holds it:** the basket's ledge carries it. With the basket off, the lip's grip (4 to 12 N, est.) holds its
  0.5 N of weight. Two fingers pull it out.
- **"Cannot be left out unnoticed":** a true interlock is not possible with the cap as it is (section 5 says why). The
  definition gives a tell-tale: through the basket's notch the cook sees a grey band when a cartridge is in, and a
  black hole when it is not. The lead must rule whether that is enough.
- **Pressure loss** of pack plus carbon: 44 Pa at Medium for the first build, 43 Pa for the product media, against
  76 Pa in the r3 basis. The fan has margin.

## 2. The frame M-C10: one printed part

Process: JLC3DP MJF PA12, **natural grey, not dyed black** (the grey is the tell-tale's colour, section 5). MJF rules
used (R1 section 6.1): wall 1.0 or more, static gap 0.2 to 0.4 per side, accuracy +-0.3 mm to 100 mm and +-0.3 %
above (so +-0.21 on the ring's radius, +-0.15 on the cup's), no closed cavity, sharpest edge R0.3 to 0.5.

### 2.1 Every element

| Element | Size (r, z) | Wall or section | Why this size |
|---|---|---|---|
| Ring wall | r 67.2 to 68.4, z -31.0 to -21.4 | 1.2 | Baseline was r 69.2 to 70.4. Moved in by 2.0: section 8 (thermal growth) and section 4 (room for a lip) |
| Flange | r 68.4 to 72.5, z -31.0 to -29.5 | 1.5 thick | Lies on the basket's ledge (top z -31.05, inner radius 71.0): 1.5 of overlap. Baseline r 73.0 x 1.0 thick: it would touch the basket's bore hot |
| Flange rim | r 71.3 to 72.5, z -29.5 to -27.5 | 1.2 | The tell-tale band behind the basket's notch (section 5). It also stiffens the flange |
| Upper lip rib | r 68.4 to 69.2, z -23.1 to -22.1 | 1.0 thick, 0.8 proud | The two ribs make the groove for the lip washer G11 |
| Lower lip rib | r 68.4 to 69.0, z -25.0 to -24.0 | 1.0 thick, 0.6 proud, outer edge R0.4 | The lip folds down over this rib |
| Lip groove | between the ribs: z -24.0 to -23.1, bottom at r 68.4 | 0.9 wide | For the 0.8 washer |
| Two potting beads | on the ring's bore, 0.5 high: z -29.5 to -28.5 and z -24.0 to -23.0 | 45 degree flanks | They lock the potting ring mechanically. Silicone does not bond well to nylon (UNCONFIRMED) |
| Three webs (the spokes' roots) | 5.0 wide, r 64.5 to 67.25, z -31.0 to -21.0 (to -21.4 outside r 66.6), at 0, 120, 240 degrees | 5.0 x 2.75 | They stand inside the potting ring. The pack gets three notches for them |
| Three spokes | 2.0 wide from the cup to r 50, widening to 5.0 at r 64.5 to 66.6. Underside z -21.0 from r 66.6 to r 45 (on the fold tips), rising to z -18.75 at r 33.25. Top 1.0 under the cap: (66.6, -19.08), (42.0, -15.7), (38.0, -15.5), (35.25, -14.75), (33.25, -14.75) | 2.0 x 2.2 to 4.2 high; 5.0 x 2.2 at the web | Baseline 1.5 wide. 2.0: brief 10.15 (no loaded nylon section under 2.0). Wide outer end: stress, section 8 |
| Spoke feet in the chimney | each spoke runs on inside the bore to r 29.5 as a gusset under the floor, top z -13.75 | 2.0 wide | Joins the spoke to the cup's wall and floor |
| Cup wall | r 32.25 to 33.25, z -13.75 to 4.95 | 1.0 | Baseline dia 66.7 outside, wall 1.2. Now dia 66.5 and 1.0: 0.5 from the bore for thermal growth, and the widest carbon face |
| Floor grid | z -13.75 to -12.75. Hub dia 8, rings r 10.0 to 11.2 and r 21.0 to 22.2, three bars 2.0 wide (the spokes carried through) and three bars 1.2 wide at 60, 180, 300 degrees | 1.0 thick | Open area 27.3 cm2 [mock-up], against 14.9 cm2 at the entry |
| Three notches in the cup's top edge | 5.6 wide x 1.2 deep, at 60, 180, 300 degrees | | Seats of the top grid's tabs |
| Two finger tabs | r 67.5 to 69.5, 14.0 long, z -35.3 to -31.0 (4.3 proud of the flange face), at 90 and 270 degrees. Three grip ridges 0.4 high on both faces | 2.0 thick, root R0.5 | The handle (section 3) |

Mass 15.7 g [mock-up, at 1.01 g/cm3]. One solid, valid. Smallest wall 1.0 (cup wall, floor grid, ribs). No closed
cavity. Loaded corners (webs, spokes, tabs) get R0.5.

Pictures of the mock-up, looked at: `lid/cart_frame_top.png` (from above, with the top grid) and
`lid/cart_frame_below.png` (the side the cook sees: flange, two tabs, the open ring for the pack). The mock-up has no
fillets and no grip ridges yet; the model adds them.

![frame from below](lid/cart_frame_below.png)

**Top grid M-C11** (second printed part, same process, 0.74 g): a flat grid 1.2 thick, z 3.75 to 4.95. Outer ring
r 30.4 to 32.0 (**outside dia 64.0: it is also the cutting template for the carbon and its closing discs**), ring r 15.0
to 16.2, hub dia 8, three bars 1.5 wide, three tabs 5.0 wide reaching r 33.0 at 60, 180, 300 degrees. Open area
26.7 cm2 [mock-up]. It drops into the three notches and is fixed with three dabs of DOWSIL 748 when the cartridge is
made (not at a change). The cap's three plug stops stand 0.8 above it and back it up in the lid.

Why not a snap-in grid as the baseline says: a snap in a 1.0 mm wall has about 0.6 mm of catch. The print is +-0.3. The
snap legs would also stand 1 mm into the carbon. Bonded at making is sure. Question 8 for the lead.

### 2.2 Clearances to the r3 parts [mock-up]

| Between | Clearance (mm) | Note |
|---|---|---|
| Frame and cap M-C01, smallest anywhere | 0.40 | It is the up stop of the next row. No overlap (0.000 mm3) |
| Ring top (z -21.4) to the cap's roof (z -21.0) | 0.40 | **The up stop** (section 3) |
| Upper lip rib to the cap's roof | 1.10 | |
| Ring wall to the skirt bore r 70.85 | 2.45 | |
| Upper lip rib to the skirt bore | 1.65 | 1.15 hot, 0.71 worst (section 8) |
| Flange rim top to the skirt's bottom face z -27.0 | 0.50 | 0.10 left when the cartridge is against its up stop |
| Flange to the basket's bore r 73.65 | 1.15 | 0.62 hot, 0.16 worst |
| Flange underside to the ledge top | 0.05 | As r3: it lies on the ledge |
| Flange overlap on the ledge | 1.50 | 1.3 at the worst print |
| Finger tab to the ledge's inner edge r 71.0 | 1.15 | 0.63 hot, 0.19 worst |
| Finger tab underside to the basket's flange | 1.16 | Vertical, at r 69.5 |
| Spokes to the cap's underside | 1.00 | 0.60 against the up stop. The spokes' feet inside the chimney are 0.50 from its bore, as the cup |
| Cup to the chimney bore r 33.75 | 0.50 | 0.26 hot, 0.00 worst |
| Cup top (z 4.95) to the plug stops (z 5.75) | 0.80 | 0.54 hot. The cup never reaches the stops before the ring reaches the roof |
| Frame to basket mesh BP-28 | 14.0 | |
| Frame to clamp nut, hub, nozzle ring | 2.25, 2.20, 2.01 | |
| Frame to basket cord S5 | 1.33 | |
| Frame to glass | 7.9 | |

The lip G11 as cut overlaps the skirt bore by 0.95 mm in radius. That is its squeeze, not a clash (section 4).

## 3. What sets the height and what holds the cartridge

- **Down:** the flange lies on the basket's ledge (r 71.0 to 72.5). The basket hangs on the cap by its cord and beads
  as in r3 (36 to 74 N to pull off).
- **Up:** the ring's top face (z -21.4) meets the cap's roof (z -21.0, contact band r 67.6 to 68.4) after 0.40 mm.
  So the cartridge floats 0 to 0.45 mm along the axis. With the print at +-0.3 on the 9.6 mm ring the float is 0.1 to
  0.75. The basket always reaches its click. The seal is radial, so the float does not matter to it.
- **The cup and the spokes carry no stop.** The cup top has 0.80 to the plug stops, twice the ring's 0.40.
- **Why not hard against the cap as in r3:** the r3 frame was clamped between the ledge and the cap's step. A printed
  ring clamped hard would have to be right within +-0.05. It is +-0.3.
- **Suction:** the pack sees 35 Pa at High. On 141 cm2 that is 0.5 N upward (calc). The cartridge weighs 0.46 N
  (first build, est.) to 0.6 N (honeycomb, est.). It may lift 0.4 mm to its up stop. Nothing changes.
- **Basket off, lid the right way up:** the lip's grip holds it. Drag 4 to 12 N (est., friction 0.3 greasy to 0.8
  dry) against 0.5 to 0.6 N of weight: 7 to 20 times. **Basket off, lid upside down** (the normal way to change it):
  gravity keeps it in.
- **Lifting out:** thumb and finger on each tab, or one finger behind each tab, and pull. 4 to 12 N (est.) over the
  first 3 mm, until the lip leaves the bore. Then it is free: the cup slides in a 0.5 mm gap. If the lip turns inside
  out on the way, the pull may double for a moment (est., UNCONFIRMED: the first frame shows it). Tab stress at a
  20 N pull with shock factor 3: 1.1 MPa (calc; limit 12).
- **Pushing home:** push on the flange until it stops (4 to 12 N, est.), or let the basket push it.
- **Carbon dust and fluff (lead's note C4):** the cartridge comes out level, dirty face up. The carbon is closed in the
  cup on both faces and all round. The clean face of the pack faces down into the cap: nothing loose is on it.

## 4. Seals

### 4.1 Outer seal: the lip washer G11 on the skirt bore

Why a seal is needed at all: with the baseline gap (0.45 x 5.6 long) and no working seal, 0.67 L/s would pass the pack
at Medium. That is 13 % of the flow, unfiltered, into the fan [calc B].

Why not the baseline's flat band: a 0.8 band in a gap of 0.45 +-0.21 is squeezed 18 to 70 %. Solid silicone does not
squeeze like that: a 4.5 wide band at 20 % needs about 2,000 N (calc A). Hot, the gap is -0.27 to +0.15 (section 8).

**G11: a flat ring cut from the 0.8 mm silicone sheet BP-45: inside dia 136.8, outside dia 143.6** (r 68.4 to 71.8). It
is stretched over the upper rib into the groove. No adhesive. It stays on the cartridge and is thrown away with it.
In the bore (r 70.85) its outer 2.8 mm folds down like a wiper. The fold points down, toward the dirty side, so the
suction presses it onto the bore.

| Case [calc A] | Squeeze in radius (mm) | Fold | Normal force (N, est.) | Drag (N, est.) |
|---|---|---|---|---|
| Cold, nominal | 0.95 | 49 degrees | 14 | 4 to 11 |
| Cold, print small and lip cut 0.3 small | 0.65 | 41 degrees | 14 | 4 to 11 |
| The same, and the ring 0.4 out of round, narrow side | 0.25 | 25 degrees | 13 | 4 to 11 |
| Cold, print large and lip cut 0.3 large | 1.25 | 55 degrees | 13 | 4 to 11 |
| Hot 104 C, nominal | 1.47 | 61 degrees | 15 | 4 to 12 |
| Hot, everything large, nylon at 150 ppm/K | 2.03 | 72 degrees | 15 | 4 to 12 |

The lip touches in every case. In the worst hot case the room between the rib and the bore is 0.89 mm for a 0.8 lip:
it is not pinched solid. Bending strain 6 to 17 %: silicone takes it. The force model is a simple bent strip (est.).

Leak path: the lip is one line of contact. Air from the dirty side must first pass the flange lying on the ledge
(1.5 mm wide, loaded by the cartridge's weight), then the lip.

Entry: the skirt bore's lower edge has R0.2 (r3). The lip meets it flat and is bent down by it: the trailing way for a
wiper. Line load about 0.03 N/mm.

### 4.2 The cup in the chimney: a long narrow gap, no soft part

Gap 0.50 cold (0.26 at 104 C), 18.7 mm long, dia 67.5. Pressure across the carbon 13 Pa at Medium.

| Gap [calc B] | Flow past the carbon | Share of Medium |
|---|---|---|
| 0.26 (hot) | 0.010 L/s | 0.2 % (0.5 % if fully off centre) |
| 0.50 (cold) | 0.071 L/s | 1.4 % (3.5 %) |
| 0.65 (cold, print small) | 0.157 L/s | 3.1 % (7.7 %) |

This air has passed the pleat pack. It only misses the carbon. A share of 0.2 to 3 % of the smell is not noticed.
The baseline's band on the cup is deleted: a 0.8 band cannot sit in a 0.5 gap that closes to 0.0 hot.

### 4.3 No sealant at a change

The pack's potting, the top grid's three dabs and the two pitch beads (section 6) are made once, when the cartridge is
made. The lip is dry. Nothing is applied at a change.

## 5. One way only, and "cannot be left out unnoticed"

### 5.1 One way only

The shape is the key. The cup (dia 66.5, standing 19 mm proud) fits only into the chimney. Upside down the cartridge
does not go in at all: its flange (dia 145.0) is larger than the skirt's bore (dia 141.7). It sits on the skirt's end
with the cup pointing at the cook, and the basket cannot be put on.
**Every angle is right:** ring, lip, flange and cup are round, and the spokes touch nothing. So there is no angular
key. A key would only make the cook hunt for the angle with greasy fingers. Question 6 for the lead.

### 5.2 Cannot be fitted without its carbon (lead's note C3)

Pack and carbon are one unit. The carbon is closed into the cup when the cartridge is made, and the top grid is bonded.
The cook cannot take the carbon out or leave it out.

### 5.3 Cannot be left out unnoticed

**A true interlock is not possible with the cap as it is.** The basket hangs on the cap by its own beads and cord. To
make it refuse to click without a cartridge, the click would have to be on the cartridge. The cartridge itself has
nothing on the cap to hook to (it is held by a 4 to 12 N lip). The basket would then hang over the food on a friction
fit. Rejected.

**The tell-tale (the fall-back the baseline names):**

- **Basket M-K01: one notch**, 8.0 wide, through the 1.0 wall, from the rim top (z -22.5) down to z -31.0, corners
  R0.75, at 0 degrees of the basket's own frame (30 degrees from a key notch and from a bead arc). It is milled from
  above with the 1.5 mm cutter that makes the key notches: no new set-up.
- **Frame: the flange rim**, grey, stands 1.15 mm behind the notch, from z -31.0 to -27.5, all round. So it shows at
  any angle of the cartridge.
- **What the cook sees with a cartridge:** in the notch, from the top: the black skirt, the red cord, then a grey band
  8 x 3.5 mm.
- **What the cook sees without:** the black skirt, the red cord, then a black hole.
- **What the cook sees when fitting the basket:** the lid lies upside down. Without a cartridge the cook looks into the
  bare black cap and the 67 mm chimney hole instead of a cream pleated disc with two tabs.
- **What the cook feels: nothing different.** This is said plainly: the basket clicks the same with or without.

Side effects of the notch: it opens the dead room under the skirt to the food side. That room is closed above by the
lip and below by the flange on the ledge. Fumes that enter it can only leak past the flange into the space under the
pack: they miss the grease mesh but not the pack. Upper bound 2 % of the flow (est.: a 0.1 mm gap round the flange).
On gas, a 0.1 mm gap quenches a flame (est.).

## 6. The pleat pack and the carbon

### 6.1 The pack BP-05

| | r3 | r4 |
|---|---|---|
| Disc | dia 138 x 10 | **dia 134 x 10** (r 67.0, z -31.0 to -21.0) |
| Pleats | 46 at 3.0 pitch | **44 at 3.0 pitch** |
| Strip | 150 x 940 mm | 150 x 900 mm (R12's 940 strip, trimmed) |
| Potting ring | at the edge | r 64.5 to 67.2 (2.5 into the pack), full depth, locked by the two beads of the ring |
| Open face inside the potting | 138.9 cm2 | 130.7 cm2 (-5.9 %) [mock-up] |
| Media, open | 936 cm2 | 881 cm2 (-5.9 %); gross 951 cm2 |
| Held in pitch by | comb bars of the frame | two beads of DOWSIL 748 across the fold tips of the dirty face (request 10.6 item 2), and the potting at both ends of every fold |

- The pack goes in **from the flange side** until its fold tips touch the spokes' undersides (z -21.0). The spokes are
  on the downstream side: the air pushes the pack against them.
- Three notches in the pack's edge, 6 wide x 3 deep, at the webs.
- Media, first build: Filtrete MPR 1900 strip (brief 10.24 item 1). Product grade: Fibertex Pleatex E-Flow 100S35NP0,
  0.6 mm (item 2). A fold of 0.6 media is 1.2 thick at 3.0 pitch: it fits.
- Face velocity at Medium: 5.8 cm/s (r3: 5.4) [calc D].

### 6.2 The carbon in the cup BP-06

- Cup bore dia 64.5. Clear height between the floor grid and the top grid: **16.5 mm** (z -12.75 to 3.75).
- Stack: closing disc, carbon, closing disc. With two 40-mesh discs of 0.5 mm (the use definition's choice) the
  carbon is **dia 64 x 15.5**. With two scrims of 0.2 it is 16.1.
- **First build:** discs of the polyester carbon pad, cut round the top grid M-C11 (dia 64). The use definition found
  the pad is 3.2 mm thick: **five discs** (16.0, lightly squeezed). About **2.2 g of carbon** (calc F, from R12's 3 g).
- **Upgrade:** honeycomb disc **dia 64 x 16** (lightly sanded to 15.5, or with scrims). Block 17 to 22 g, carbon about
  **11 to 18 g** (calc F, est.). Brief 10.24 item 3 says "ask the maker for dia 66 x 20": question 4 for the lead.
  The honeycomb's edge gap in the cup (0.25 x 16 long) passes 0.2 to 0.8 % (calc): no edge seal.
- Both fit the same cup (lead's note C3).
- Why not 20 mm: the cup's floor is at the chimney's mouth (z -13.75). Every millimetre lower takes 14 % from the
  plenum's entry. The cup's top is 0.8 under the plug stops (z 5.75). Floor grid 1.0 and top grid 1.2 are the print's
  minimum.

## 7. Flow and pressure

### 7.1 Flow areas against the lid definition, section 6

| Section | r3 (cm2) | r4 (cm2) | Difference | Verdict |
|---|---|---|---|---|
| Basket cone, mesh face, dirty plenum over the dish and over the flange | 12.89, 25.98, 28.34, 14.61 | the same | 0 | The tabs stand at r 67.5 to 69.5, outside the pack: no flow passes there |
| Pleat media, open | 936 (like for like) | 881 | **-5.9 %** | Over 2 %. Not the smallest section of its branch. **Needs the lead's ruling** (question 1) |
| Clean plenum entry, just outside the cup (r 33.3), net of the spokes | 15.03 | 14.93 | -0.7 % | Inside 2 % [mock-up] |
| Clean plenum entry, just inside the cup wall (r 32.2), net of the spoke feet | 15.03 | 14.45 | **-3.9 %** | Inside the lead's 4 % for this section [mock-up] |
| Clean plenum under the flared mouth (r 38), net of the spokes | 15.52 | 15.27 | -1.6 % | Inside 2 % (calc) |
| Carbon face | 33.65 | 32.67 | **-2.9 %** | Over 2 %. Not the smallest section. **Needs the lead's ruling** (question 5) |
| Floor grid, open | (none) | 27.3 | new | 1.8 times the entry |
| Top grid, open | (none) | 26.7 | new | 1.8 times the entry |

The smallest section of this branch stays the basket's slots (12.89 cm2).

### 7.2 Pressure loss of pack plus carbon, clean, air at 95 C [calc D]

The pack model of R12 section 6.3 was rebuilt (3.4 Pa of channel loss plus 1.247 times the flat-sheet figure at
Medium; media term with the flow, channel term with flow to the power 1.5; 1.012 for 95 C). It gives R12's own row
(47.9 / 61.5 / 87.8 Pa) within 0.1 Pa. The smaller face (factor 1.063) is then put in.

| Pa | Low 4.0 L/s | Medium 5.1 L/s | High 7.2 L/s |
|---|---|---|---|
| **r3 basis:** pack at the rule (46 Pa media) plus honeycomb 66 x 20 | 59.7 | 76.5 | 108.9 |
| **r4 first build:** Filtrete pack 18.4 / 23.9 / 34.7, five pad discs 8 at Medium (est., range 4 to 15), two closing discs 12 at Medium (est., range 8 to 16) | **34.1** | **43.9** | **63.0** |
| The same, everything at its worst (media 20 Pa, pads 15 Pa) | 44.8 | 57.6 | 82.3 |
| **r4 product:** Pleatex pack 14.2 / 18.5 / 27.2, honeycomb 64 x 16: 9.5 / 12.2 / 17.2, two closing discs | **33.2** | **42.7** | **61.3** |

- The smaller pack costs 1.5 Pa at Medium (23.9 against 22.4 for dia 138).
- Both builds are 32 Pa or more under the r3 basis at Medium, and still under it at their worst. The fan points do not move
  up. The grids add under 1 Pa (open 27 cm2, 1.6 m/s).
- UNCONFIRMED: the pad's and the closing discs' loss at 1.6 m/s. Nobody has measured them.

## 8. Temperatures and materials

### 8.1 The frame's material

MJF PA12 (R1): melts at about 187 C; keeps its shape under load to about 95 C at 1.82 MPa and 175 C at 0.45 MPa; long
service under about 100 to 110 C. The cartridge sees fumes of 87 to 104 C (est.) for a life of 20 fan hours.

| Loaded place [calc E] | Stress | Limit (brief 10.15) |
|---|---|---|
| Spokes, weight of cup and carbon (30 g) with shock factor 3 | 1.1 MPa at the web end, 0.9 at the cup | 3 MPa long, 12 MPa shock |
| Spokes, a 10 N push on the cup by a hand (not a service load) | 12.9 MPa at the web end, 9.8 at the cup | 12 MPa: at the limit; nylon breaks at about 48 MPa cold |
| Finger tabs, 20 N pull with shock factor 3 | 1.1 MPa | 12 MPa |
| Lip ribs under the lip's line load | 0.24 MPa | 3 MPa |
| Ring wall under the basket's push (74 N on the up stop) | 0.2 MPa | 12 MPa |

- **Creep of the spokes:** they carry 0.1 N each, hot. Elastic sag of the cup about 0.1 mm at 100 C (est., modulus
  350 MPa); with creep over 20 h about 0.2 mm (est.). That takes 3 % from the plenum's entry at the end of life.
  Accepted; the cartridge is then changed.
- **The top grid** carries nothing: it is bonded and the plug stops back it.
- **Grease, steam:** PA12 stands oils and fats and takes up little water (about 0.1 % growth, est.: 0.07 mm on the
  ring's radius, inside the gaps).
- **Bow:** R1 warns that printed flats over 100 mm bow 0.3 to 0.8 mm. The ring may come 0.4 out of round. The lip takes
  it (section 4.1, third row). The potted pack then holds the ring's shape.
- **Home printing: not at home**, unless the printer prints plain polycarbonate (it needs an enclosure). PLA and PETG
  soften below 80 C; ABS and ASA at about 95 to 100 C. Filaments filled with glass or carbon fibre are not allowed
  beside food (brief 10.16 item 1).

### 8.2 Thermal growth, 20 to 104 C [calc C]

Aluminium grows 23.6 ppm/K. MJF PA12 is taken at 110 ppm/K (est.; 150 as the upper bound; UNCONFIRMED).

| Place | Cold gap (mm) | Nylon grows more by | Hot gap | Worst (print large, 150 ppm/K) |
|---|---|---|---|---|
| **Baseline** ring r 70.4 in the skirt bore r 70.85 | 0.45 | 0.51 | **-0.06** | **-0.51: it jams** |
| r4 upper lip rib r 69.2 in the skirt bore | 1.65 | 0.50 | 1.15 | 0.71 |
| r4 flange r 72.5 in the basket's bore r 73.65 | 1.15 | 0.53 | 0.62 | 0.16 |
| r4 finger tab corner in the ledge's inner edge r 71.0 | 1.14 | 0.51 | 0.63 | 0.19 |
| r4 cup r 33.25 in the chimney bore r 33.75 | 0.50 | 0.24 | 0.26 | 0.00 |
| Along the axis: frame 35.95 high | 0.80 at the cup top | 0.26 | 0.54 | 0.3 |

Verdict: nothing jams and nothing comes loose. The lip follows the changing gap (0.95 squeeze cold, 1.47 hot). The
baseline ring would have jammed hot: this is the reason for the smaller ring.

### 8.3 The other materials

- Lip G11: silicone sheet BP-45, rated 200 C or more. Fumes 104 C: margin 96 K.
- DOWSIL 748 (potting, dabs, pitch beads): -55 to 177 C (brief 10.24 item 4).
- Media and carbon: R12 section 6.4, unchanged.
- **Product frame (brief 10.24 item 6: this definition chooses):** unfilled PBT, moulded. It keeps its shape to about
  150 C at 0.45 MPa, takes up almost no water, and has food-contact grades. Polypropylene has only a few kelvin of
  margin at 104 C. PA6 and PA66 swell 1 to 2 % in steam and would jam in the bore. No glass-filled grade (10.16
  item 1). This agrees with the use definition's question 8. The moulded frame keeps the same gaps; its lip is moulded
  on (the use definition shows the product).

## 9. What changes on other parts

| Part | Change |
|---|---|
| **Cap M-C01** | **Nothing.** Faces the cartridge uses: the skirt bore r 70.85 (the lip runs on it), the roof z -21.0 at r 67.6 to 68.4 (up stop), the chimney bore (0.5 gap). The three plug stops stay; they now only back up the top grid |
| **Basket M-K01** | **One notch** in the rim: 8.0 wide, from the rim top z -22.5 to z -31.0, through the wall, corners R0.75, at 0 degrees. Everything else as r3 (ledge, beads, key notches, mesh) |
| Cord S5, nut, hub, glass, nozzle ring, pads S4 | Nothing |
| Pack BP-05 | Dia 134, 44 pleats (was 138, 46) |
| Carbon BP-06 | Discs dia 64 stacked to 15.5 in the cup (was a plug dia 66 x 19.5 in a wrap) |

Deleted: **M-C04** (aluminium frame with comb bars), **G7** (frame band), **G8** (carbon wrap), the plug's three dabs of
sealant, the comb bars.

New: **M-C10** (frame), **M-C11** (top grid), **G11** (lip washer).

## 10. Closing sections

### 10.1 Parts new, changed, deleted

| | Part | What | Process | Per cartridge |
|---|---|---|---|---|
| New | **M-C10** | Cartridge frame: ring, flange with rim, two lip ribs, three webs and spokes, cup with floor grid, two finger tabs | JLC3DP MJF PA12, natural grey | 1 (15.7 g) |
| New | **M-C11** | Top grid of the cup, dia 64.0, three tabs | JLC3DP MJF PA12, natural grey | 1 (0.7 g) |
| New | **G11** | Lip washer: ring inside dia 136.8, outside dia 143.6, cut from the 0.8 silicone sheet BP-45 | cut by the founder | 1 (1.4 g) |
| Changed | BP-05 | Pleat pack dia 134 x 10, 44 pleats | made by the founder | 1 |
| Changed | BP-06 | Carbon dia 64 x 15.5 (five pad discs, or a honeycomb disc dia 64 x 16), two closing discs dia 64 | cut by the founder | 1 |
| Changed | M-K01 | Basket: one tell-tale notch | JLCCNC | - |
| Changed (tools; the use definition and the model engineer) | M-X01, M-X02c, M-X04 | Disc guide to dia 134; holding comb to fit the flange side of M-C10 round the tabs; coring jig to dia 64 | | - |
| New (tool) | M-X07 | Cutting template for G11: a ring with edges at dia 136.8 and 143.6 (laser-cut or printed) | | - |
| Deleted | M-C04, G7, G8 | Aluminium frame, frame band, carbon wrap | | |

P1's order: three cartridges' worth (brief 10.16 item 4); the use definition asks for four frames (one to practise).

### 10.2 Parameter block for `proto/cad/p1/params_r4_lid.py`

```python
CART_R4 = {
    # ---- frame M-C10 (MJF PA12, natural grey). r from the axis, z in the lid frame, cap locked, mm
    "c10_ring_r": (67.2, 68.4),            # ring wall, inner and outer radius (wall 1.2)
    "c10_ring_z": (-31.0, -21.4),          # ring wall bottom and top; the top is the up stop, 0.40 under the cap's roof z -21.0
    "c10_flange_r": 72.5,                  # flange outer radius (basket bore 73.65: 1.15 cold, 0.16 worst hot)
    "c10_flange_z": (-31.0, -29.5),        # flange 1.5 thick; its underside lies on the basket's ledge (top z -31.05)
    "c10_rim_r": (71.3, 72.5),             # tell-tale rim on the flange, wall 1.2
    "c10_rim_top_z": -27.5,                # rim top, 0.50 under the skirt's bottom face z -27.0
    "c10_rib_up": (69.2, -23.1, -22.1),    # upper lip rib: outer radius, z bottom, z top
    "c10_rib_lo": (69.0, -25.0, -24.0),    # lower lip rib: outer radius, z bottom, z top; outer top edge R0.4 (the lip folds over it)
    "c10_pot_bead": ((-29.5, -28.5), (-24.0, -23.0), 0.5),  # two beads on the ring's bore: z ranges, height; 45 degree flanks
    "c10_web_r": (64.5, 67.25),            # the spokes' roots inside the potting ring
    "c10_web_w": 5.0,                      # web width (tangential)
    "c10_web_top_z": (-21.0, -21.4),       # web top inside r 66.6, and outside it (level with the ring top)
    "c10_spoke_ang": (0.0, 120.0, 240.0),  # three spokes
    "c10_spoke_w": (2.0, 5.0),             # spoke width at the cup to r 50, and at r 64.5 to 66.6 (linear between)
    "c10_spoke_gap_cap": 1.0,              # spoke top below the cap's underside, everywhere
    "c10_spoke_r_out": 66.6,               # outer end of the raised part (cap wall at r 67.6)
    "c10_spoke_under": ((66.6, -21.0), (45.0, -21.0), (33.25, -18.75)),  # underside line: on the fold tips, then lifted toward the cup
    "c10_spoke_foot_r": 29.5,              # the spoke runs on under the cup's floor to this radius, top z -13.75
    "c10_cup_r": (32.25, 33.25),           # cup wall (1.0); chimney bore 33.75: 0.50 cold, 0.26 hot
    "c10_cup_z": (-13.75, 4.95),           # cup bottom at the chimney's mouth; top 0.80 under the plug stops z 5.75
    "c10_floor_t": 1.0,                    # floor grid thickness (z -13.75 to -12.75)
    "c10_floor_rings": ((10.0, 11.2), (21.0, 22.2)),  # floor grid rings
    "c10_floor_hub_d": 8.0,                # floor grid hub
    "c10_floor_bars": ((2.0, (0.0, 120.0, 240.0)), (1.2, (60.0, 180.0, 300.0))),  # bar width, angles
    "c10_top_notch": (5.6, 1.2, (60.0, 180.0, 300.0)),  # notches in the cup's top edge for M-C11's tabs: width, depth, angles
    "c10_tab_r": (67.5, 69.5),             # finger tabs, 2.0 thick
    "c10_tab_len": 14.0,                   # tangential length
    "c10_tab_z": -35.3,                    # lower end (4.3 proud of the flange face); basket flange 1.2 below
    "c10_tab_ang": (90.0, 270.0),          # two tabs
    "c10_tab_ridges": (3, 0.4),            # grip ridges on both faces: count, height
    "c10_root_R": 0.5,                     # radius at the roots of webs, spokes and tabs
    # ---- top grid M-C11
    "c11_z": (3.75, 4.95),                 # 1.2 thick, flush with the cup's top
    "c11_ring_r": (30.4, 32.0),            # outer ring; outside dia 64.0 is the cutting template for the carbon
    "c11_ring2_r": (15.0, 16.2),           # inner ring
    "c11_hub_d": 8.0,                      # hub
    "c11_bar_w": 1.5,                      # three bars at 0, 120, 240
    "c11_tab": (5.0, 33.0, (60.0, 180.0, 300.0)),  # tabs: width, outer radius, angles
    # ---- lip washer G11 (0.8 silicone sheet BP-45)
    "g11_r": (68.4, 71.8),                 # as cut: inside dia 136.8, outside dia 143.6
    "g11_t": 0.8,                          # sheet thickness
    "g11_z": (-24.0, -23.1),               # its groove between the two ribs
    # ---- pack BP-05 and carbon BP-06
    "pack_r": 67.0,                        # pack dia 134.0 (r3: 69.0)
    "pack_z": (-31.0, -21.0),              # 10 deep; fold tips touch the spokes at z -21.0
    "pleat": (44, 3.0, 0.45),              # pleats, pitch, media thickness (product media 0.6)
    "pack_pot_w": 2.5,                     # potting ring reaches this far into the pack
    "pack_web_notch": (6.0, 3.0),          # three notches in the pack's edge for the webs: width, depth
    "carbon_r": 32.0,                      # carbon and closing discs dia 64
    "carbon_z": (-12.25, 3.25),            # 15.5 high between two 0.5 closing discs (clear height 16.5: z -12.75 to 3.75)
    "carbon_disc_t": 0.5,                  # closing disc each face (40-mesh cloth; scrim 0.2 also fits)
    # ---- basket M-K01: the one change
    "bk_tell_notch": (8.0, -31.0, 0.0, 0.75),  # tell-tale notch: width, bottom z (from the rim top -22.5), angle, corner radius
    # ---- deleted in r4: frame_r, frame_z, frame_flange, frame_band_groove, comb, comb_slot (M-C04); g7; g8, g8_t; honey as a plug
}
```

### 10.3 Checks the model must pass

| # | What is measured | Limit |
|---|---|---|
| K1 | M-C10 is one valid solid; M-C11 is one valid solid; STEP round trip | valid, volume within 0.2 % |
| K2 | Overlap of M-C10 and M-C11 with cap, basket, mesh, nut, hub, nozzle ring, glass, cord | 0 mm3 |
| K3 | Ring top to the cap's roof | 0.40 +-0.02 |
| K4 | Cup top to the plug stops | 0.80 +-0.02; larger than K3 |
| K5 | Spokes to the cap's underside, smallest | 1.0 or more outside the chimney |
| K6 | Cup to the chimney bore | 0.50 +-0.02 |
| K7 | Upper lip rib to the skirt bore | 1.65 +-0.02 |
| K8 | Flange to the basket's bore; flange overlap on the ledge | 1.15 +-0.02; 1.50 +-0.02 |
| K9 | Flange rim top to the skirt's bottom face | 0.50 +-0.02 |
| K10 | Finger tabs: to the ledge's inner edge; to the basket's flange | 1.1 or more; 1.0 or more |
| K11 | G11 as cut: overlap with the skirt bore in radius; with anything else | 0.95 +-0.02; 0 |
| K12 | Plenum entry net of the spokes: outside the cup; inside the cup wall | 14.73 cm2 or more (2 %); 14.43 cm2 or more (4 %) |
| K13 | Carbon face; floor grid open; top grid open | 32.6 cm2 or more; 25 cm2 or more each |
| K14 | Pack open face inside the potting | 130 cm2 or more |
| K15 | Smallest wall of M-C10 and M-C11 | 1.0 or more |
| K16 | Loaded sections: spokes 2.0 wide or more; tabs 2.0 thick; root radii | 2.0; 2.0; R0.5 |
| K17 | Basket notch: 8.0 wide to z -31.0; clear of key notches and bead arcs by | 20 degrees or more |
| K18 | Through the notch, the flange rim is seen from z -31.0 to -27.5 | 3.5 high, 1.15 behind the bore |
| K19 | Frame mass | 14 to 18 g |
| K20 | Every flow section of lid definition section 6 not named above | unchanged from r3 |

### 10.4 Changed assembly steps (lower lid; the use definition writes the full text)

- L12 (carbon plug with wrap and three dabs into the chimney): **deleted.**
- L14 (pack potted into the aluminium frame, band G7): **replaced** by "make the cartridge" (use definition section 3):
  lip G11 into its groove, pack in from the flange side and potted, carbon and top grid into the cup.
- L16, L17: cap on the nut as before. Then, lid upside down: **drop the cartridge in, cup first, any angle; push on the
  flange until it stops; push the basket on; look for the grey band in the basket's notch.**

### 10.5 Risks and UNCONFIRMED

1. **The lip's forces are estimates.** Nobody has cut a 0.8 mm silicone ring and pushed it into the bore. If the pull
   is too hard: trim the lip's outside by 0.5 to 1 mm with scissors. If it does not hold the cartridge: cut it 1 mm
   larger. The first frame is the test. UNCONFIRMED.
2. **The lip may turn inside out on the way out** and double the pull for a moment (est.). UNCONFIRMED.
3. **Thermal growth of MJF PA12** taken as 110 ppm/K, bound 150. UNCONFIRMED (no data sheet figure in the repository).
4. **Silicone on nylon:** the potting is locked by the two beads, not by its bond. The bond itself is UNCONFIRMED.
5. **JLC3DP offers MJF PA12 undyed grey:** R1 lists "black or grey". UNCONFIRMED on the order form. A black frame
   makes the tell-tale useless.
6. **The tell-tale is weak.** It must be looked for. Grey on black, 8 x 3.5 mm.
7. **Carbon is 27 % less** than R12's plug. The life estimate (20 h) was made for the larger plug.
8. **Pressure loss of the pad stack and the closing discs** at 1.6 m/s: est., not measured.
9. **The ring may come out of round** by up to 0.4 (R1). The lip takes it; the frame must still drop into the cap
   freely (1.65 at the ribs).
10. **Spokes at a 10 N push on the cup:** 12.9 MPa, at the brief's shock limit. A drop of the cartridge onto its cup
    may crack a spoke. A cracked cartridge is thrown away.
11. Soft first-build media may lean between the fold ends. The two pitch beads are the answer; UNCONFIRMED until one
    pack is made.

### 10.6 Requests to the other definition (`R4_cartridge_use.md`)

Its section 8.5 asked nine things of this file. The answers are in the text above; in short:

1. Pack entry (its item 1): **granted.** Nothing of M-C10 crosses the dirty face. The pack enters from the flange side.
   Depth stop: the spokes at z -21.0. **Please change:** pack dia **134**, **44** pleats, three edge notches 6 x 3
   for the webs at 0, 120, 240 degrees. The holding comb M-X02c must clear the two tabs (r 67.5 to 69.5, 14 long, at
   90 and 270 degrees). Standing on the cup while potting: yes, the cup top is flat and carries it.
2. **Please add: two beads of DOWSIL 748, 2 to 3 mm wide, across the fold tips of the dirty face at about y = +-30**
   (across the folds), laid while the holding comb is in. They hold the pitch for life in place of the comb bars.
3. Grip (item 2): two tabs as asked, 2.0 thick, 14 long, 4.3 proud. The fingernail slot under the skirt remains (2.5
   high above the flange, less the rim).
4. Cup (item 3): **20 mm is not possible.** Bore dia 64.5, clear height **16.5**. Five 3.2 mm pad discs, or a honeycomb
   dia 64 x 16. M-C11's outside (dia 64.0) is the cutting template. No edge seal on the honeycomb. Please scale the
   carbon life: 2.2 g (pads), 11 to 18 g (honeycomb).
5. Pressure (item 4): section 7.2, with your 4 to 8 Pa per mesh disc.
6. Bands (item 5): **no bands.** One lip washer G11, a ring dia 136.8 / 143.6 from the 305 mm sheet in one piece, cut
   round template M-X07, stretched into its groove, no adhesive. Nothing on the cup. Your section 3.8 changes.
7. Key and tell-tale (item 6): no angular key and no marks: every angle is right. The cook's step gets "look for the
   grey band in the basket's notch".
8. Potting room (item 7): keep the ring's top face (z -21.4), its outside and the lip groove free of sealant. The
   potting ring is 2.5 wide; at the webs it flows round them.
9. Label (item 8): no 15 x 5 flat exists. Write on a finger tab (14 x 4.3) or on the flange's underside (4.1 wide).
10. PA12 and bow (item 9): sections 8.1 and 4.1.
11. Check of a finished cartridge: push it into the cap without the basket, turn the lid the right way up, shake
    gently. It must stay. Then pull it by the tabs: a firm two-finger pull must free it.

### 10.7 Questions for the lead, each with a recommendation

1. **Pack dia 134 instead of 138** (open media 881 cm2, -5.9 %; +1.5 Pa at Medium). *Recommendation: accept.* It is
   what makes room for a lip and for the nylon's growth. The alternative is a machined ring again.
2. **A bending lip (G11) instead of a flat band.** *Recommendation: accept,* with the first frame as the test (10.5
   items 1 and 2).
3. **No soft seal on the cup** (0.2 to 1.4 % past the carbon, 3.5 % worst). *Recommendation: accept.*
4. **Carbon dia 64 x 15.5.** Change the request to the honeycomb maker (brief 10.24 item 3) from dia 66 x 20 to
   **dia 64 x 16**. *Recommendation: accept for P1.* A product cap without plug stops gets the 19.5 mm back.
5. **Carbon face -2.9 % and plenum entry inside the cup -3.9 %** (allowance 4 %). *Recommendation: accept;* neither is
   the smallest section.
6. **No angular key.** *Recommendation: accept:* the shape allows one way up and every angle is right.
7. **"Cannot be left out unnoticed": a tell-tale, not an interlock** (section 5.3). *Recommendation: accept the notch
   and the grey rim for P1.* A sure interlock needs a new feature on the cap (a hook for the cartridge), which the
   baseline wants to avoid. If the lead wants more without touching the cap: the firmware job could compare the fan's
   speed at a fixed drive with and without a cartridge (44 Pa less load). That is an idea, not checked.
8. **Top grid bonded at making, not snapped.** *Recommendation: accept.*
9. **Comb bars deleted;** pitch held by two sealant beads. *Recommendation: accept.*
10. **Frames in natural grey.** *Recommendation: yes;* confirm the colour on the order form.
11. **Product frame: unfilled PBT** (section 8.3). *Recommendation: accept.*

## 11. Files

- `proto/docs/r4/lid/cart_mockup.py`: the CadQuery mock-up and its measurements; `cart_numbers.json`: its numbers.
  `python3 cart_mockup.py` (about 3 minutes); `--draw` only redraws the 2-D section; `--shaded` adds the CAD pictures.
- `proto/docs/r4/lid/cart_calc.py`: the calculations; `cart_calc.json`: their numbers. Runs in a second.
- `proto/docs/r4/lid/cart_section_2d.png`: the section through a spoke (drawn from the definition's numbers and the r3
  profiles). `cart_section.png`: the same cut through the CAD solids, shaded. `cart_frame_top.png`,
  `cart_frame_below.png`: the frame alone.
