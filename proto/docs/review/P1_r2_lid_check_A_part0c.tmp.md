### Cures for A-04 (the edge tube)

Brief 10.9 asks for a cure in which "the tube has one place it can be (it can neither drop beside the glass edge nor squeeze out past the top ring) at every glass the arrival check accepts, with no new bought part". Every number below is computed (`P1_r2_lid_check_A_output.txt`, section C2; picture `P1_r2_lid_check_A_gland.png`); nothing is tested.

**1. Why no dimension of the flat ring does it.**
- The tube lies in the V between the wall and the sloping glass, and the ring comes straight down on it. The glass's outer surface can stand 1.09 mm nearer to the ring or 0.76 mm further away than nominal, measured square to the glass (diameter ±1, thickness 2.8 to 4.2, edge ±0.5): 1.84 mm in all. In the V that is **3.28 mm of height at the tube's crown** (1 / cos 54.8° = 1.73 times). A 6 × 4 tube has about 3.0 mm of squeeze before its bore is shut. The ring comes 2.2 mm into the tube at the loosest glass and 5.5 mm at the tightest.
- The ring's inner edge (r 139.6) lands on the tube's crown. The tube touches the glass at r 137.65: that point and the inner third of the tube are never under the ring. To cover them the bore would have to be r 137.6 or less, and the tightest glass is itself at r 138.19 at that height.
- A squeezed tube in a V pushes back along the V's middle line, 17.6° from the vertical, towards the opening between ring and glass.
- So friction decides (nominal glass; ring load in N/mm per MPa of shear modulus):

| Flat ring | Friction 0 | 0.1 | 0.2 | 0.3 | 0.6 |
|---|---|---|---|---|---|
| Bore Ø279.2 (as drawn) | down on the seat gasket; 0.21 | up through the gap by 1.0 mm; 0.30 | up 1.4; 0.24 | up 1.7; 0.21 | up 1.8; 0.20 |
| Bore Ø278.0 (brief 10.9) | down; 0.21 | down; 0.22 | caught under the ring; **0.55** | up 1.3; 0.35 | up 1.7; 0.25 |

- At the tight end the bore as drawn nips the tube at any friction. With Ø278.0 a slippery tube is jammed between ring and seat gasket (0.83 per MPa: 1.5 N/mm, 1,360 N on the ring with the 70 Shore A tube, while the glass is held down with only 93 N), and with any friction it is nipped.
- A 6 × 3 tube leaves the same two ways and pushes 3 to 7 times harder. Wetting the tube is not a cure either: from a friction of 0.1 to 0.2 the result changes.

**2. The cure: let the ring push square to the glass.** Make the top ring's underside a cone that follows the glass ("collar ring"). Then 1.84 mm of glass tolerance is 1.84 mm of squeeze, not 3.3; the tube lies between two faces that close on it like two plates; nothing wedges it anywhere. A cone slightly flatter than the glass makes the gap narrow towards the ring's inner edge, so a slippery tube is pushed outward against the wall, which is the closed end; a lip at the inner edge is the positive stop.

| Feature of the collar ring M-D05 | Value (proposal) | Why |
|---|---|---|
| Cone face (the underside, inside the wall) | 52.5° from the flange's underside | 2.3° flatter than the glass edge (54.8°). Over every accepted dome the gap narrows towards the bore by 0.9° to 3.7°, never widens |
| Distance of the face from the glass | 4.2 mm from the glass as it sits = **3.9 mm from the theoretical glass surface on the drawing**, at the point 4.3 mm up the glass from its sharp outer corner | The tube is squeezed 1.8 mm at nominal, 2.9 at the tightest glass, 1.0 at the loosest, 0.6 at the loosest glass with the ring at 245 C. The 0.3 between the two figures is finding A-28 (est.; fix it from the factory's edge sketch) |
| Face runs | from the pilot nose at the wall (r 142.6) to r 138.7, then the lip | Its lower end lets the tube's foot lie in the V between wall and glass; its length keeps the lip clear of the widest (most squeezed) tube |
| Lip at the inner edge | 1.0 proud of the face, 1.0 long; smallest diameter of the ring Ø274.6 | The gap at the lip is always 1.1 to 1.35 mm less than the squeezed tube is thick. Lip to glass: 1.85 mm at the tightest glass (1.55 if the edge were sharp), 4.2 at the hot loosest: no metal near the glass |
| Pilot nose | Ø286.0 h9, 1.25 deep, in the seat ring's wall bore Ø286.2 H9 | Centres the cone on the wall within 0.25; the wall bore needs this tolerance (general tolerance at this size is ±0.5) |
| Wall of the cone | 1.2 | Its load is under 1 N/mm: hoop stress 3 MPa |
| Flange, screws | 2.0 thick, r 143.0 to 151.0, the same twelve M3 × 10 | Unchanged |
| Height, mass, stock | top 6.1 mm above the wall's top (4.1 above the flat ring's top), 7.4 mm overall; 68 g (+13 g); 8 mm plate | No effect on the lid's height (z -55.2) |

Section for the drawing, as (radius, height above the flange's underside), joined by straight lines, inside corners R0.5, the lip's edges R0.3:
(151.00, 0) (143.00, 0) (143.00, -1.25) (142.60, -1.25) **cone face to** (138.71, +3.82), lip (137.73, +3.45) (137.31, +4.00), bore flank to (138.10, +6.11), top flat to (138.46, +6.11), outside of the cone to (141.62, +2.00), flange top to (151.00, +2.00).

**3. What the model gives for it** (22 sections; forces for the bought 70 Shore A tube [R9]; for 60 Shore A take two thirds):

| Glass | Gap where the tube lies (mm) | Ring lifted with (N/mm), friction 0 to 0.6 | Glass held down, in all | Tube's upper end below the ring's inner edge (mm) | Tube's lowest point above the glass's outer corner (mm) |
|---|---|---|---|---|---|
| Nominal | 4.20 | 0.17 to 0.18 | 152 to 155 N | 2.5 to 2.7 | 0.8 to 1.0 |
| Tightest (Ø +1, 4.2 mm, edge +0.5) | 3.10 | 0.36 to 0.39 | 318 to 340 N | 1.3 to 1.7 | 0.4 to 0.6 |
| Tightest glass on the flattest dome (C -2) | 3.13 | 0.36 to 0.38 | 311 to 331 N | 1.4 to 1.6 | 0.3 to 0.5 |
| Loosest (Ø -1, 3.0 mm, edge -0.5) | 4.91 | 0.11 | 94 N | 3.2 to 3.4 | 0.8 to 1.0 |
| Loosest with 2.8 mm glass | 4.98 | 0.10 | 89 N | 3.3 to 3.4 | 0.9 to 1.1 |
| The same on the roundest dome (C +2) | 4.90 | 0.10 | 90 to 92 N | 3.3 to 3.5 | 1.0 to 1.2 |
| Dome height +2 / -2 | 4.13 / 4.27 | 0.17 to 0.18 | 150 to 158 N | 2.5 to 2.8 | 0.8 to 1.1 |
| Gas, medium flame (ring 200 C, glass 150 C) | 4.55 | 0.14 | 121 to 124 N | 2.8 to 3.1 | 0.6 to 0.8 |
| Gas upper bound (ring 245 C), loosest glass | 5.39 | 0.06 | 53 N | 3.7 to 3.8 | 0.6 to 0.7 |

- **One place.** In all 22 sections the tube ends between the wall and the lip, 1.3 to 3.8 mm short of the ring's inner edge and 0.3 to 1.2 mm above the glass's corner. It cannot drop beside the glass edge: squeezed it is 3.1 to 5.4 mm thick and the gap beside the edge is 2.1 to 3.7 mm, always 1.0 to 1.8 mm less; and nothing pushes it there (the wall carries under 0.05 N/mm). It cannot pass the lip: the gap there is 1.85 to 4.2 mm, always 1.1 to 1.35 less than the tube is thick.
- **The same wet or dry.** Nominal 0.094 to 0.096 per MPa at friction 0, 0.2 and 0.6 (flat ring with bore 278.0: 0.21 to 0.55); tightest 0.20 to 0.21 (flat ring: 0.83 or nipped).
- **Never nipped.** The thinnest place of the tube's 1.0 mm wall is 0.97 mm in every section; the bore is never shut (most squeeze 2.9 mm of the 4.0; 3.2 if the edge were sharp).
- **Gentle on the parts.** Ring lifted with 53 to 344 N in all (70 Shore A): 12 to 78 N per screw; sag between screws 0.008 mm (the section is 8 times as stiff as the flat ring's).
- **The glass stays held by metal on gas:** the lip is Ø274.6; the smallest glass is 4.0 mm larger than the ring at 245 C (flat ring as drawn: 0.56 mm smaller; with bore 278.0: 0.65 larger).
- **The weak end** is the loosest dome on gas: 53 N of hold-down new (70 Shore A), perhaps 25 to 45 N after the tube has set (Q7), against a rim of 3.2 N. Enough; it is also the case in which brief 10.9 puts a 2.4 mm seat gasket under a thin, narrow, low dome, which adds 0.46 mm of squeeze.

**4. Assembly and checks.** Lay the tube in the V between glass and wall as before, dry or wet. Lower the collar ring: its nose finds the wall's bore. Tighten the twelve screws in three rounds. Checks: a 0.1 mm feeler does not enter between flange and wall top anywhere; looking into the gap at the lip the tube is seen all round, below the lip; a 1.5 mm drill shank passes between lip and glass all round (no metal near the glass). The first assembly with a real dome is the test of this calculation: measure the gap at the lip (expected 3.0 mm at a nominal dome) before trusting the 3.9.

**5. What it costs.** One part changes: the top ring becomes a contoured ring (est. $100 to $200 instead of $60 to $120, not quoted; +13 g). The seat ring gets one tolerance (wall bore H9). No new bought part. The bore of 278.0 that brief 10.9 gave the flat ring is superseded by the lip's Ø274.6 if the collar ring is taken.

**6. If the flat ring is kept after all:** bore Ø278.0 with a rounded lower edge as ruled, and then accept that the tube's place is not fixed: assemble it really slippery (soapy water; friction under 0.1) so that it lies beside the glass edge, do not use a dome that is both over Ø281.5 and 4 mm thick, and expect up to 1.5 N/mm on the ring. A bead of RTV in the gap between ring and glass would fix the tube for good but glues ring and glass together (not computed).

