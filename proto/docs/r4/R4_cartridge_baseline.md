# Round r4: the replacement filter cartridge. The lead's baseline design (30 November 2026)

This is the starting design for the cartridge's definition (`R4_cartridge.md`). It comes from the lead's study of the
r3 lower lid, research R12 and brief 10.16 and 10.24. **Start from it. Change it only where a calculation or a
measurement on the model shows that it must change, and write down why.** Nothing here has been built.

Frame: the lid frame: r from the axis, z up, mm; z = 0 is the glass's outer surface at r 46; the pans sit at z -73.0.
Every height is for the cartridge cap locked on the nut.

## 1. Facts the design stands on (from `proto/docs/P1_r2_lid_group.md` sections 4.5 to 4.8 and the r3 model; check them)

- **Cap M-C01** (machined aluminium, black anodised, expensive: keep it as it is if you can). Chimney: r 33.75 to
  35.25, bore dia 67.5, from z -13.75 up to z 8.25. Underside of the body: a cone from (r 67.6, z -18.22) to
  (r 42.0, z -14.7), then the flared mouth through (38.0, -14.5) to (35.25, -13.75). Skirt: bore r 70.85 from z -21.4
  down to z -27.0, outside r 73.0, with the cord groove for the basket's cord S5 and three keys (to r 74.2) at 30, 150
  and 270 degrees. Three plain stops in the chimney bore carry the carbon's top at z 5.75.
- **Frame M-C04 of r3** (machined aluminium, to be replaced): wall r 69.2 to 70.1, z -31.0 to -21.4; flange r 70.1 to
  73.0 at z -31.0 to -30.0 lying on the basket's ledge; a 0.8 silicone band G7 in a shallow groove against the skirt
  bore; two comb bars under the pack at y +-30 with 46 notches at 3.0 mm pitch.
- **Pleat pack:** dia 138, 10 mm deep, 46 pleats at 3.0 mm pitch, potted at its edge; about 0.09 m2 of media.
- **Clean plenum:** between the pack's top (z about -21.4) and the cap's underside; its entry to the chimney is the
  cylinder at r 33.75 of about 7.1 mm height: **15.0 cm2**. The basket's slots are the smallest section of this
  branch: 12.89 cm2.
- **Carbon plug of r3:** dia 66 x 19.5 in the chimney (z -13.75 to 5.75), wrapped in 0.8 silicone (G8), three dabs of
  sealant.
- **Basket M-K01** (machined aluminium): bore dia 147.3 over the cap's skirt, held by the cord S5 (three bead arcs,
  36 to 74 N to pull off); its ledge (top z -31.05, inner radius 71.0) carries the frame. The cook pulls it off to
  wash it. Two layers of 40-mesh stainless cloth are bonded inside its cone.
- **Temperatures on induction (est.):** fumes at the filter 87 to 104 C, the cap 72 to 102 C.
- **Media and carbon:** brief 10.24 (first build: strips cut from a Filtrete MPR 1900 furnace filter, 150 x 940 mm per
  pack; carbon: scissor-cut discs of a polyester activated-carbon pad stacked to about 20 mm; upgrade: Fibertex
  Pleatex media and a honeycomb carbon disc dia 66 x 20). Pressure loss of the pack 17 to 33 Pa (R12 section 6.3)
  against the r3 basis of 48 to 88 Pa. Sealant: DOWSIL 748.

## 2. The baseline

**One printed part, the cartridge frame M-C10, carries everything: a "top hat".**

| Element | Baseline |
|---|---|
| Ring | As the r3 frame's envelope, so that the cap and the basket do not change: wall r 69.2 to 70.4, z -31.0 to -21.4; flange r 70.4 to 73.0, z -31.0 to -30.0, on the basket's ledge; comb bars under the pack as r3 (or printed pleat ribs) |
| Three spokes | From the ring's top edge inward through the clean plenum to the cup: 1.5 wide, as high as the plenum allows with 1.0 to the cap's underside, at 0, 120 and 240 degrees. They carry the cup, and **they are the handle**: the cook lifts the cartridge by two spokes. They take about 0.3 cm2 of the 15.0 cm2 entry (2 %): the lead accepts up to 4 % there, because the entry is not the smallest section of its branch (the slots are, 12.89 cm2) |
| Cup | A tube that slides into the chimney's bore (dia 67.5): outside dia 66.7 with a soft band, wall 1.2, from the chimney's mouth (z about -14) to z 5.75; an open grid as its floor; it holds the carbon discs (dia 64) between two discs of scrim or mesh; closed on top by a snap-in grid ring, so that the carbon cannot come out or shed |
| Seals | Outer: a silicone band on the ring's outside against the skirt bore (as G7), which stays on the cartridge and is changed with it. Inner: a band or printed lips on the cup against the chimney bore. No sealant at a change |
| Key | The cartridge goes in one way only: one key on the flange or the ring that fits one place of the cap or basket |
| "Cannot be left out unnoticed" | Wanted: the basket cannot be pushed home, or visibly does not sit right, when there is no cartridge. Find the simplest sure way with the cap and the basket as they are (or with the smallest change to the basket); a coloured tab that shows is the fall-back |
| Material, P1 | JLC3DP MJF PA12 black (the part sits in 87 to 104 C fumes: say why this is enough, or choose another process); home printing only in a filament that stands 105 C (not PLA, not PETG): name one or say "not at home" |
| Product version | A moulded frame (heat-stabilised polypropylene or polyamide), the pack fixed by hot-melt or polyurethane, the carbon as a honeycomb disc or a bonded pellet disc, lips moulded on; cost est. from R12 section 5 |

**What changes on other parts (keep it to this):** the carbon's three dabs of sealant and the wrap G8 go; the r3
aluminium frame M-C04 goes (the printed frame replaces it); the cap's chimney stops stay (the cup's top rests under
them or the cup hangs on the spokes: decide which sets the height). The basket and the cap stay as they are unless
the interlock needs a small feature on the basket.

## 3. What the definition must settle

The section of every element in numbers (r, z points) with clearances to the cap, nut and basket (measure them on the
r3 model); the fits by process (MJF +-0.3 in a machined bore: the bands take it up); the flow areas (pack face, plenum
entry with the spokes, carbon face, every area of lid definition section 6 within 2 % or with the lead's stated
allowance); the pressure loss at Low 4.0, Medium 5.1 and High 7.2 L/s with the first-build and the product media and
carbon; the forces to seat and to lift out; what holds the cartridge when the basket is off and the lid is turned over
(it must not fall out by itself, but lift out with two fingers); temperatures; the making procedure step by step with
times (cut, pleat on the press M-X02, pot with DOWSIL 748, cure, the oven check, load the carbon); three cartridges'
worth of parts for the order; the life in fan hours (brief 10.24: 20 h as the first value) and the firmware rule; the
cleaning table for every part of the lower lid and for the upper lid's inlet, guard and fan wheel (brief 10.16 item
6); the product version with its cost; the closing sections.
