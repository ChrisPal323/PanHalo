# Fan board at the neck foot: what CAD draws (electronics revision 4)

From the electronics author, 23 November 2026, for the CAD author. Basis: `docs/_d4_pending/hub_space_from_cad.md` (CAD V4 hub study), `docs/electronics.md` revision 4, sections B1 and B6. The numbers behind each choice are in `firmware/host_test/e1_rev3_calcs.py`, sections R4-1 to R4-8. All dimensions are in mm, in CAD (r, z) as in the hub study (z = 0 at the glass top at the hole edge). Angles are about the axis; 90 degrees is +y, where the USB-C sits.

Nothing here changes an exterior surface, a reported height, a flow area or a running clearance. Everything is inside the neck, in the cap-band skin or in the parts the hub study already drew.

## 1. Variant: C2 (plate insert-moulded flush as the skin centre)

C2, not C1. C1 is thermally acceptable (1-4 K warmer plate), but C2 is cooler, lighter (+2.4 g instead of +5.1 g) and leaves 1.5 more height above the board.

## 2. Plate

| Item | Value |
|---|---|
| Material | Aluminium 6061-T6 or 1050 (either). Anodised all over, 10 µm or more (electrical insulation; black or natural) |
| Size | Full disc **Ø40.0 × 1.5**, r ≤ 20.0 |
| Position | Insert-moulded flush in the cap-band skin centre: **top z 27.00, underside z 25.50**. Its underside forms the skin underside over the wheel |
| Centre hole | **Ø2.6** for the motor leads, potted after assembly (as the hub study drew) |
| Stator boss | The PBT boss ring (r 4.6 to 8.0, down to z 24.6, as drawn) is **moulded onto the plate's underside**, not replaced by metal. The stator stem stays in PBT, so the motor's heat is not tied to the plate. Anchor the ring with underside features (knurl, dovetail grooves or blind holes). **No PBT on the plate's top inside r 16.5**: that is the board seat |
| Retention in the skin | Undercut or knurled plate edge; moulder's detail |
| Running clearances | Unchanged: the plate's underside is the old skin underside, so the gap to the back plate stays 1.14 to 1.20 (r 6 to 20) and the boss ring stays at 0.30 |
| Mass | 5.09 g of aluminium, replacing 2.73 g of PBT: **+2.36 g net** |

## 3. Fan board

| Item | Value |
|---|---|
| Outline | Disc **r 1.5 to 16.5** (Ø33 with a Ø3.0 centre hole over the plate's Ø2.6 lead hole), plus a **tongue to r 22.0 at 289 degrees, 4.0 wide** (tangential), for the Hall-tail pads |
| Board | 0.8 FR-4, 2 layers |
| Stack | Plate top z 27.00 → **0.2 insulating gap pad** → board **z 27.20 to 28.00** |
| Parts | **3.0 high at most: parts top z 31.00 or lower.** No parts under the tongue beyond r 16.5 (the tongue lies over the skin, r 20 to 22.0, with the tail slot under it at r 21.5) |
| Keep-out above the parts | Clear to **z 34.80** (the heat shield ring starts at z 35.05) |
| Pad strip for the main flex | x ±6.5, y −16.5 to −14.5: no parts (as the hub study) |
| Clearances to check | Parts to the USB-C body 1.2 or more; board edge to the neck wall about 7 (r 16.5 against r 23.5) |
| Mass | Board about 1.3 g, parts about 1.1 g |

## 4. Heat shield across the neck bore (the thermal break)

| Item | Value |
|---|---|
| What it is | A radiation shield, **not** an insulating block (a foam disc across the bore would conduct more than the still air it replaces) |
| Ring | PPS-GF30 (or PBT-GF), **OD 46.5, ID 43.0, 1.0 thick, z 35.05 to 36.05** |
| Film | Polyimide, 25 to 50 µm, **aluminised on both sides** (emissivity 0.05 or less), Ø46.0, bonded on top of the ring. It covers the whole bore except the two openings below |
| Fixing | The ring snaps into a groove in the neck bore, **0.3 deep, 1.1 wide, z 35.0 to 36.1** (bore r 23.5 → 23.8 there). If the 1.2 of neck wall left at the groove is too thin for the neck as a handle, use a 0.5 ledge or three bonded pads instead; your call |
| Opening 1 | **Slot for the main flex at −y:** 13.0 × 1.5, centred on the flex plane (x ±6.5, y −16.25 to −14.75) |
| Opening 2 | **Notch at +y for the USB-C socket's own connection to the head board**, sized to that tail with 0.5 or less round it |
| Clearances to check | Ring underside to the USB-C body top (z 33.60): 1.45. Film to the cell pack bottom (z 38.80): 2.75. Film to the head shell floor (z 37.0): 0.95 |
| Mass | About 0.4 g |

## 5. Low-emissivity finish on the head underside

The underside of the head shell floor, **annulus r 25.05 to 37.0 at z 37.0**, gets an aluminised film (25 µm, adhesive-backed) or a metallised coating, emissivity 0.1 or less. It stops the warm drum top from radiating onto the head. It is seen only from low angles; **styling (lead) to confirm**. If a bright ring is not acceptable, a low-emissivity dark finish (emissivity about 0.3 to 0.5 [unverified]) is the compromise. Mass about 0.05 g.

## 6. Main flex (head board to fan board)

| Item | Value |
|---|---|
| Plane | y = −15.5, **12 wide (x ±6)**, 0.2 thick, opposite the USB-C |
| Path | From the head board's L4 (z 47.95) down to the fan board's pad strip. **Draw one S-fold so the conductor length is about 30** (the straight drop is about 20.0 to the board top at z 28.00). Bend radius 1.5 or more |
| Passes | Through the shield's −y slot |
| Ends | Both ends are 90-degree bends onto solder pads; **soldered at both ends**, no connector |
| Assembly | The head board, the flex and the fan board go in as one soldered set: the fan board (Ø33) is lowered through the Ø47 neck bore onto the plate before the head is closed |
| Clearances | Cell pack 5.76, neck wall 6.79 or more (hub study) |

## 7. Hall switch, Hall tail, magnets, exhaust NTC bead

1. **As the hub study drew them** (Hall pocket at 289 degrees, r 34.25; tail grooves, service strut, skin slot at r 21.5; three magnets at 49, 169 and 289 degrees; bead at 295 degrees hanging from the seam roof).
2. The tail lands on the fan board's tongue at r 21.5. The tail carries 5 traces: the Hall's 3 and the bead's 2 leads, joined in the cap-band cavity; 1.8 wide.
3. **Reserve, pending the lead's choice of thermostat route (electronics Issue 39):**
   - **Option T1:** the tail widens to about **2.8** (two more traces for the thermostat loop, 0.6 wide in 2 oz copper). The service strut's slot becomes **3.0 × 0.4** (strut 3.5 tangential), or the slot is turned so the tail width runs radially (your earlier suggestion). The deck and skin grooves widen to 3.0.
   - **Option T2:** a second hollow strut, at 23 degrees (30 degrees or more from every bayonet hook), for a separate 2-trace tail.
   - **Option T3:** no strut change. The thermostat moves to the cap band's cavity above the seam roof, beside the bead, touching a metal roof sheet or the gas through a window. Its loop runs about 40 in the skin groove, widened to 3.0.
4. The thermostat body (KSD-class, or a smaller bimetal rated 1.6 A DC at 5 V) must touch the metal guard (T1, T2) or the seam gas (T3). **Please propose where it sits**; it has no drawn position yet.
5. Magnets: if the chimney rim allows, a 2.0 tall magnet (2.0 × 1.0 × 2.0) gives more field margin at the Hall (electronics Issue 41). Keep the 304 guard non-magnetic.

## 8. Motor leads

1. **Baseline:** the three leads come up through a **hollow stator stem (bore about Ø2.0)**, through the potted Ø2.6 hole in the plate centre, into the board's Ø3.0 centre hole. Leads are 26 AWG with PTFE or polyimide insulation; as the hub study modelled them (a Ø2.0 bundle, 3.8 long).
2. **Fallback, if the motor maker cannot make the stem hollow:**
   - the leads leave the stator's top face inside r 6 (the open centre of the back plate; nothing rotates over r < 6), in the annulus r 4.5 to 6;
   - they rise through a **1.2-wide slot in the PBT boss ring** to an oval centre hole in the plate (about 2.6 × 4.0), potted;
   - keep them 1.5 or more from the back plate's inner edge at r 6.

## 9. Totals and checks

| Item | Value |
|---|---|
| Added mass | Plate +2.36 g, fan board 2.4 g, shield 0.4 g, flex about 0.3 g, film about 0.05 g: **about +5.5 g**, so the lid is about 1,085 g, under the 1,100 g target |
| Exterior | No change to the exterior, the flow paths or the seam area |
| Interference check | The board, its parts envelope (z ≤ 31.00), the shield ring and film, and the flex with its S-fold, against the USB-C body, the neck wall, the cell pack and the head board |
| Puck removal | Repeat the puck-removal sweep: these parts move with the puck, neck and head unit |
| Report | Please report the minimum clearances as in the hub study's section 8 |
