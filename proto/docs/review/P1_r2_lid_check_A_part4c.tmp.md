### Q6. The clamp nut: tightened on soft gaskets, no stop, no lock

**Which way each turn acts (right-hand thread; the nut is screwed on from below).** The nut tightens when it is turned clockwise seen from below. Seen from above that is counter-clockwise: positive in the document's angles.

| Turn | Acts on | Direction (from the document and CAD V4's hooks) | Effect on the nut against the hub |
|---|---|---|---|
| Cartridge **lock** (entry at 25°, locked at 45°: +20°) | Nut | + | **Tightens** (when pushed on against the end of the slot) |
| Cartridge **unlock** (-20°), a sticking bayonet, or pushed on against the entry leg's wall | Nut | - | **Loosens** |
| Drum **lock** (-30°, the hook's leg stops on the lug) | Hub | - (hub against nut) = nut + against hub | **Tightens** |
| Drum **unlock** (+30°), a sticking hook | Hub | + | **Loosens** |

So with a right-hand thread both unlocking turns loosen the joint and both locking turns tighten it. A left-hand thread swaps the two columns. No choice of hand makes every hand torque harmless, because each bayonet has a stop in both directions.

**What holds the nut after tightening.** The nut does not turn on a washer but on the silicone gasket G2, at a mean radius of 54 mm. That friction is most of the tightening torque:

| Friction: thread / nut face on G2 | Clamp force at 4 N m | Elastic squeeze of the two gaskets | Loosening torque while fresh |
|---|---|---|---|
| 0.15 / 0.8 (dry silicone) | 78 N | 0.001 to 0.012 mm | 4.0 N m |
| 0.15 / 0.5 | 115 N | 0.002 to 0.018 mm | 3.9 N m |
| 0.12 / 0.2 (everything greasy) | 234 N | 0.004 to 0.037 mm | 3.9 N m |
| The document: "nut factor 0.2" | 228 N | | 3.2 N m |

- The document's 230 N at 4 N m needs greasy gaskets; dry it is 80 to 115 N. No matter for the glass (0.03 to 0.1 MPa either way).
- The step "a further quarter turn (90 degrees)" cannot be done: flat gaskets of 1.6 and 0.8 mm have a stiffness of 6,300 to 57,000 N/mm together, so 0.375 mm of squeeze would need 2,400 N or more. On real, slightly wavy surfaces the nut will stop after some tens of degrees. Tighten to a torque (a pull on the handle), not to an angle.
- **The preload does not last.** Its whole elastic travel is 0.002 to 0.04 mm. Hot (115 K), the silicone grows 0.06 mm more than the 5.25 mm of aluminium that spans it; the gaskets creep under that; cold again, the preload is gone. Then:

| State | Clamp | Nut loosens through the cartridge at | Hub unscrews through the drum at | Hub and nut together spin in the glass hole at |
|---|---|---|---|---|
| Fresh | 115 N | 2.1 to 4.6 N m | 2.0 to 4.3 N m | 2.4 to 7.2 N m |
| Relaxed to a third | 38 N | 0.7 to 1.5 N m | 0.7 to 1.4 N m | 0.8 to 2.4 N m |
| Preload gone (only 5.4 N of weight on the gasket) | 0 | 0.1 to 0.2 N m | 0.1 to 0.2 N m | 0.1 to 0.3 N m |

(ranges: gasket friction 0.2 greasy to 0.6 dry)

**What a hand can put in (est.: grip force × friction × radius).** Drum Ø123: 7 N m, 12 N m for a strong grip. Grip head Ø80: 6 N m. Basket Ø147 from below: 3 N m greasy, 9 N m dry or with a glove. A hand therefore reaches 3 to 12 N m, the fresh joint resists 2 to 4.6 N m and the relaxed joint almost nothing. **Yes: a hand can loosen the nut, by unlocking either bayonet.** And a second fault hides behind it: the hub sits in a round hole and is kept from turning by gasket friction alone, so with the preload gone the hub turns with the drum and the drum cannot be unlocked at all.

**The lead's candidates.**

| Candidate | Works? | Why |
|---|---|---|
| Painted witness mark | Shows the fault, does not prevent it | Keep it as a check |
| Hand of the thread and bayonet directions chosen so that unlocking tightens | No | Then the locking turn against its stop loosens; every bayonet has two stops |
| Bead of RTV on the thread | Partly | Friction and adhesion, not a positive lock. A full bead (1,400 mm² at 1 to 2 MPa, est.) holds 60 to 120 N m: the founder could not open it. A few dabs hold a few N m, uncontrolled. A fall-back that needs no new part |
| Three jacking set screws in the spokes against the sleeve's end | No, as drawn | The spokes are 2.0 wide (an M3 needs 6); the sleeve's end is 1.8 wide of which 0.9 is thread, with an R1 inside: there is no land to jack on, and jacking is still friction |
| **A positive lock between nut and hub** | **Yes** | Below |

**The cure, checked against the geometry.**
1. **Lock:** three lumps Ø6 on the nut's inner edge, on the three spokes, z -11.5 to -8.0 (the same top as the spokes in the set of A-02), each with an M3 tapped through and a bought **M3 × 6 dog-point set screw** (ISO 4028, stainless; dog Ø2.0), driven from below with a 1.5 mm key when the cartridge is out. The hub sleeve's end gets **12 radial notches 2.2 wide × 1.2 deep** (a milling pass across the end; they cut the thread's first turn and must be deburred). The three screws stand at 105°, 235° and 5° (10 degrees out of step), so one of them meets a notch every 10 degrees of nut position (0.04 mm of nut travel). One screw is run up into its notch; the other two stay down.
   - At 12 N m one dog carries 280 N: 140 MPa on the notch wall (6061 bearing yield about 380), 250 MPa of bending in the screw (A2-70 yield 450).
   - The lump's top is 1.0 mm under the sleeve's end (z -7.0) with 3.0 mm glass and 2.25 with 4.2 mm: an M3 × 6 run 1.0 mm into a notch reaches both and stays 2.75 mm or more in the 3.5 mm of thread. (The draft had the lumps at z -11.0 to -7.5, only 0.5 under the hub: that contradicted A-06.)
   - Flow: three lumps on the spokes take 0.3 cm² of the slot inlet's 17.0.
   - To take apart: back the one screw off two turns.
2. **A spring that keeps the preload**, so that the hub does not turn in the hole: one ring of the 3 × 2 mm silicone tube (BP-44, already bought for the pads) in a locating groove (4.4 wide, 0.2 deep) in the hub flange's underside, with G1 narrowed as the stop outside it. **Its radius has to follow the corrected hole.** The draft put it at r 48 with G1 from r 50 to 54. With the hole's 92.0 now at the inner face (drawing r3), the hole is Ø93.6 to 94.8 at the top face, and with its arris the flat glass under the flange starts at r 47.3 (3.0 mm glass) to r 48.4 (4.2 mm, hole at +0.5, arris 1.0). **Tube ring at r 49.7 (313 mm long; groove r 47.5 to 51.9), G1 from r 51.9 to 54.0 (2.1 wide).** A 2.1 mm strip still carries the clamp (0.33 MPa at 230 N) and is, being narrower, a softer stop than before; cut it with the template and handle it on a card. The tube is squeezed by 1.3 mm and pushes with about 50 N at 60 Shore A (75 N at 70; computed section, est.), with more than 1 mm of travel: fifty times the travel of the flat gaskets, so heat growth and set no longer matter. With it the 10 degree step of the lock costs nothing.
   - This gives the hub about 3 N m against turning in the hole when dry (50 N × 0.6 × 0.104 m) and about 1 N m when greasy (unchanged by the 1.7 mm move outward: +3.5 % of force). That is enough for a free drum bayonet (est. 0.2 to 0.5 N m), not for a seized one: say so in the guide ("if the drum does not turn, hold the basket").
3. **Witness mark** across hub and glass (paint pen), checked at each cartridge change.
4. Change step 7 of the assembly: "tighten until the flange sits on G1 all round (0.05 feeler), about 4 N m; then turn on to the next notch and run the lock screw up."

Fall-back without re-machining, if the parts are already made: two 10 mm dabs of RTV108 on the thread (est. 2 to 4 N m of extra hold) and the witness mark; and check the nut with the spanner after the first three heat cycles.

### Q8. Anodised aluminium on anodised aluminium

**Where two aluminium parts slide or bear.**

| Place | Clearance on the diameter as drawn | After 5 / 10 / 25 µm of coating on each face | Movement and load | Verdict |
|---|---|---|---|---|
| Thread M87.6 × 1.5 (both parts anodised) | 0.23 to 0.60 on the pitch diameter with the two allowances | 0.21 / 0.19 / 0.13 at the least | Screwed 4 turns at assembly, then clamped | Fits. Grease it (PTFE grease, no silicone); Type II, 8 to 15 µm [R9] |
| Chimney Ø70.5 in the hub's well Ø70.9 | 0.43 to 0.55 | 0.42 / 0.41 / 0.38 | Slides 20 mm in, turns 20°, a few newtons | Fits. The document's "0.2 per side" is 0.22 to 0.28 |
| Chimney in the nut's bayonet ring (Ø70.5 in Ø71.0) | 0.50 to 0.58 | 0.49 / 0.48 / 0.45 | May touch on one side (the cartridge can sit 0.33 off centre) | Fits |
| Ears on the slot floor (if machined, Q1) | - | - | 20° of sliding under 7 N | Fits, with a trace of grease |
| Basket bore Ø147.3 on the cap's skirt Ø146.4 | 0.90 to 1.00 | 0.89 / 0.88 / 0.85 | Should not touch | Fits |
| **Basket's bead Ø146.5 over the skirt Ø146.4** | **0.00 to 0.40** | **-0.01 / -0.02 / -0.05** | Passes at every fitting, aluminium on aluminium | **Too tight: skirt to Ø146.0 or bead on three arcs (A-08)** |
| Frame Ø140.6 in the skirt bore Ø142.0 | 1.40 to 1.50 | 1.39 / 1.38 / 1.35 | Band between | Fits |
| Frame flange on the basket's ledge (G10) | Flat on flat | - | Static, 2 N | Fine: anodised faces do not stick |
| Top ring on the wall and bosses | Flat on flat | - | Clamped by 12 screws | Fine |
| **M3 screws in anodised M3 holes** | 0.02 to 0.15 | 0.01 / **0.00 / -0.03** | Stainless in anodised aluminium | **Call out "6H after coating" or "chase the threads"** |
| **Ø2 H7 holes for the pins** | -0.008 to +0.008 | -0.013 / -0.018 / -0.033 | Press | See Q1 |

**Does the coating thickness fit the stated fits of 0.1 to 0.2 per side?** Yes for every plain fit: a decorative coat of 5 to 10 µm takes 0.01 to 0.02 mm off a clearance of 0.4 or more. It does not fit three things: the thread without its allowance (the document gives it), the bought M3 screws in coated holes, and the H7 pin holes.

**Can two aluminium parts seize hot?** Not by heat alone: both parts are the same metal, so a fit changes only when the two parts differ in temperature. The largest case is the chimney (exhaust side) in the well (fresh-air side): 0.07 mm on gas and 0.10 mm on induction, against 0.41 or more of clearance. The basket is outside the skirt and loosens when it is the hotter part. The thread's two parts are at one temperature. What can seize is not the heat but **a dry fine thread with broken oxide in it**: the film on the crests cracks under load and the debris galls the soft metal underneath. That is why the thread wants its coat left on, a film of grease (silicone-free PTFE grease: silicone grease attacks the silicone gaskets beside it [R9]), hand starting over a chamfer, and never a spanner until it runs by hand.
