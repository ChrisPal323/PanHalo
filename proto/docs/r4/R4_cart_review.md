# Round r4: independent first-round review of the cartridge definition (30 November 2026)

Reviewed: `R4_cartridge.md` (the design), `R4_cartridge_use.md` (making it, changing it, life, cleaning, product), both
written from `R4_cartridge_baseline.md`, with their scripts `lid/cart_mockup.py`, `lid/cart_calc.py`,
`cart_use/cart_use_calc.py`. Read against brief 10.15 to 10.31 and the founder's notes (HANDOFF section 1).
I did not write either file. Nothing is modelled yet; this review is about the numbers and the steps.

Frame as in the definition: r from the lid's axis, z up, mm; z 0 = glass outer surface at r 46; cap locked.
(est.) = estimate. UNCONFIRMED = nobody has confirmed it.

## 0. What I checked and how

- **The r3 neighbours, built from the model** (`proto/cad/p1`, modules lid_glass, lid_hub_nut, lid_cartridge,
  lid_basket, unchanged) and probed with thin line solids where the cartridge touches them: cap roof, cone underside,
  skirt bore and its end, chimney bore, plug stops, basket bore, ledge, flange underside, beads.
  Script `review/R4_cart/rc_geom.py`, output `rc_geom.out`.
- **The frame rebuilt from the definition's parameter block 10.2**, coded again by me (not the mock-up's code), and
  measured against cap, basket, cord, nut, hub, nozzle ring and mesh **at 12 angles** (0 to 110 degrees), because the
  cartridge has no key and must clear at every angle. Same script. (My rebuild simplifies the spoke's foot and a
  solid cup floor, so it reports two solids and 18.1 cm3; it is used for clearances only, not for mass or validity.)
- **The key numbers recomputed by hand**: lip tip position, spoke sections and stress, pleat count, beads against the
  pack, cup jamming, air past the carbon, pleat walls under load, flow areas, thermal gaps, the making-step load.
  Script `review/R4_cart/rc_calc.py`, output `rc_calc.out` (runs in a second).
- Manufacturability against `research/R1_jlc_processes.md` section 6 and `R9_lid_parts_and_jlc.md`; fasteners against
  `R13` and `bought/fasteners.py` (the cartridge has none: see section 3).
- The making, changing and cleaning steps walked through in order, with the founder's tools only.

## 1. Findings

Classes: BLOCKER = cannot be built or will not work as defined; MAJOR = must be fixed before modelling;
MINOR = fix in the closing revision or the model.

### F1. MAJOR: the folded lip's tip reaches the end of the skirt bore

The lip G11 (flat ring r 68.4 to 71.8, 0.8 thick) sits on the lower rib (top z -24.0) and folds down onto the skirt
bore r 70.85. The bore is straight only down to z -26.8 (its lower edge has R0.2 at z -27.0). Below that the lip
springs out under the skirt's end face, into the 0.5 gap above the tell-tale rim (z -27.5).

My model: the lip as a 0.8 thick flap turning about the lower rib's outer top corner, its outer corner on the bore
(the definition's calc A leaves the thickness out, which makes the fold flatter and the tip higher).
Margin of the tip above the straight bore's end [`rc_calc.out` item 1]:

| Case (cartridge resting on the ledge) | Fold | Tip z | Margin |
|---|---|---|---|
| Cold, nominal | 66 deg | -26.62 | **0.18** |
| Cold, print large (+0.21 in r), lip cut 0.3 large | 72 deg | -26.80 | **0.00** |
| The same, ribs printed 0.3 low (MJF +-0.3) | 72 deg | -27.10 | **-0.30** |
| Hot 104 C, nominal (110 ppm/K) | 78 deg | -26.79 | **0.01** |
| Hot, 150 ppm/K, print large, lip large | 88 deg | -27.15 | **-0.35** |

Also: the sheet (McMaster 86465K21, purchase line 10) is 0.8 +-0.18 thick (old purchase list BP-45a). In the hot
worst case the room between the lower rib and the bore is 0.91 mm (definition: 0.89); a 0.98 lip is then pinched
there. That does no harm while it sits (the cartridge is changed cold), but the definition's "not pinched solid" holds
only for a 0.8 lip. The physics review reached the same tip conclusion with its own model.

Consequence: in ordinary tolerance cases the only seal of the pack can leave the bore. Without it, 13 % of the Medium
flow passes the pack unfiltered (the definition's own calc B).

**Fix (numbers):** raise the lip group by 0.7 mm. The cap's roof over r 67.6 to 69.2 is at z -21.0, so there is room:
- upper rib r 68.4 to **68.95** (0.55 proud), z **-22.4 to -21.4** (top level with the ring top, 0.4 under the roof;
  its outer edge stays 0.25 inside the roof's step at r 69.2, 0.04 with the print large);
- groove z **-23.3 to -22.4**; lower rib r 69.0, z **-24.3 to -23.3**.
New margins: 0.88 / 0.70 / 0.40 / 0.71 / 0.35 for the five rows (my model; 0.6 raise gives 0.78 / 0.60 / 0.30 /
0.61 / 0.25). Add a model check: "lip tip 0.3 or more above the straight bore's end in every tolerance case". The
founder cannot measure the sheet (no calipers), so the design is checked with a 0.98 lip, not a 0.8 one.

### F2. MAJOR: the pleats are held on one face only; ruling 10.29 item 9 is not confirmed

The comb bars are gone. The pitch is held by two sealant beads across the **dirty** face only (definition 10.6
item 2). On the clean face the fold tips are free, except where the three spokes lie on them (r 45 to 66.6 only;
nothing inside r 45). The air pushes each wall from the channel open to the dirty side into the channel open to the
clean side, so the clean-side channels close at their mouths.

One wall as a plate 10 mm long from the beaded fold, 0.45 thick, loaded by the pack's loss at High (34.7 Pa, first
build) [`rc_calc.out` item 6]: tip deflection **0.10 / 0.26 / 1.04 mm** for a media bending modulus of 50 / 20 / 5 MPa
(est.; no figure exists), against a free half-width of about 1.05 mm. The Filtrete media is soft, holds a crease
poorly and creeps (R12 1.4), and it loses the wire backing it has in the furnace filter (use 3.3 step 1). Hot, it is
softer still. So I cannot confirm that "the pleats stand under the High flow when the media is hot".

**Fix:** two beads of DOWSIL 748 on the **clean** face as well, 2 mm wide, 1.0 high at most, laid while the strip is
still in the female comb (before the disc is cut), skin-cured 24 h (est.). They must pass **between** the spokes, or
they would lift the pack: 1.0 lower would cut the named "dirty plenum over the flange" (r 50, 14.61 cm2) by 21 %.
With the folds parallel to the 0-degree spoke (the disc guide's tongues set this), beads across the folds at
**x = +-15** pass under the spokes and the cup's feet with 1.14 mm of room or more; at x = +-20 or +-30 they would
touch [`rc_calc.out` item 10]. The free spans of each fold tip are then 49, 30 and 49 mm. Add the warm test to the procedure: one finished pack, 110 C for 1 h in the oven
standing on its flange, then the lamp check; leaning pleats show as dark bands.

### F3. MAJOR: the two files describe two different cartridges

`R4_cartridge_use.md` was written from the baseline and still gives the founder the baseline's sizes. Followed as
written, it makes a cartridge that does not fit the design:

| Item | Use file (sections) | Design (sections) | Effect if the use file is followed |
|---|---|---|---|
| Pack | dia 138, 46 pleats, strip 940, guide M-X01 dia 138 (3.3 to 3.5) | dia 134, 44 pleats (see F7: 45), strip 900 | A 138 pack does not enter the 134.4 bore |
| Frame colour | JLC3DP PA12 **black** (2.1, 8.1) | **natural grey** (2.0, 10.29 item 10) | The tell-tale shows black on black: useless |
| Carbon | **six** 3.2 mm discs, 20 mm, cut round the cup **dia 66.7** (3.7) | **five** discs, 15.5 mm, cut round M-C11 **dia 64.0** | Six discs (19.2) do not fit the 15.5 room; the grid cannot close |
| Cup top | snap-in grid ring "until it clicks" (3.7) | grid M-C11 bonded with three dabs (2.1, 10.29 item 8) | No snap exists |
| Seal | outer band in two 221 mm pieces in a groove, inner band on the cup, dots of 748 (3.8) | one lip G11, no adhesive, nothing on the cup | Wrong part, glued: the lip would not fold |
| Key | "the key at its mark" (4.2 step 7) | no key, any angle (10.29 item 6) | The cook hunts for a mark that is not there |
| Pleat ribs under the spokes | assumed (3.5 step 4) | none | - |
| Reset | USB plugged in, hold **5 s** (5, 8.3) | head definition 10.5 item 4: hold **10 s** with USB power | The founder's guide and the firmware disagree |
| Cure order | bands fitted before the cure (3.8) | lip dry, fitted after | - |

**Fix:** the closing revision rewrites use sections 2.1 (frame row), 3.1, 3.3 to 3.9, 4.2 and 8.1 to the design's
numbers (with F1, F2, F7, F10 applied), and the reset to the head definition's 10 s.

### F4. MAJOR: gas is not treated; the first-build cartridge cannot take a gas flame

The definition and the use file treat 87 to 104 C (induction). On gas, the lid breathes flame gas of 131 C at a
medium flame (brief 10.5), and the r3 gas study puts the cartridge at 160 to 166 C (R9 item 8). Against that:
polypropylene media softens above about 100 C (10.24 item 1; its own oven gate is 110 C) and melts at about 160 C
(est.); DOWSIL 748 is taken as safe to 149 C (use 2.1); the cup's gap closes: 0.08 mm at 165 C, -0.07 with the print
large [`rc_calc.out` item 8], so the cup may stick in the chimney. Since 10.12 no sensor or firmware rule protects it.
The founder's standing wish "not steam meat on gas too" makes this a question that will be asked.

**Fix:** both files and the guide say in plain words: "P1 with the first-build (Filtrete) cartridge: induction and
electric hobs only. Not on gas." The product media's gate (24 h at 120 C) does not cover 160 C either; the product
section records gas as an open requirement. The physics review found the same.

### F5. MAJOR (needs the lead's ruling): two places cannot be reached for cleaning (brief 10.16 item 6 not met)

The use file finds that the fan wheel's blade passages (F-1) and the drum's inside (F-2) cannot be reached, and
proposes to accept that for P1. Brief 10.16 item 6 says: "A part that cannot be reached for cleaning is redesigned."
This belongs to the joint and drum package, not the cartridge, but as written the brief is not met. The lead rules:
redesign (a wheel that comes off by hand) or a written exception for P1.

### F6. MINOR: pulled by one tab, the cup jams in the chimney

Drawer rule: a pin of engaged length L jams when the pull acts more than L / (2 mu) off its axis. L = 18.7 mm
[`rc_calc.out` item 4]: it jams beyond 31 / 19 / 12 mm for mu 0.3 / 0.5 / 0.8. The tabs are at r 68.5. A one-handed
pull on one tab always jams it; with both tabs the two pulls may differ by 17 to 45 % only. The hands review found the
same. **Fix:** the change step says "one finger behind each tab, pull both straight up together"; the guide's picture
shows it. If the first frame shows sticking: a printed bail (a 0.8 strap from tab to tab across the dirty face, about
2 % of the pack's face) gives one central pull.

### F7. MINOR: 44 pleats do not fill dia 134

44 x 3.0 = 132 mm. At the two sides across the folds a crescent 23 mm long and 1.0 deep has no media, only
sealant [`rc_calc.out` item 3]. **Fix:** 45 pleats, strip 150 x 920 mm (the Filtrete plan of use 3.3 still fits:
the strips there are 940).

### F8. MINOR: the two potting beads stand inside the pack's outline; small features under the print's edge size

The bead crests are at r 66.7; the pack's edge at r 67.0. The pack enters from the flange side and must pass 0.30 mm
of interference over the first bead for 7.5 mm, then over the second, with soft pleat ends that fold over.
MJF rounds edges to R0.3 to 0.5 (R1 6.1), so a 0.5 bead with 45 degree flanks prints as a low bump; the 0.4 grip
ridges on the tabs likewise. **Fix:** pack dia 133.4 (edge at the bead crests; open face -0.9 %, 129.5 cm2) or beads
0.8 high with the pack at 133.0; grip ridges 0.8 high or drop them (the tabs' 2.0 x 14 faces are enough).

### F9. MINOR: the spokes are loaded beyond the shock limit while the cartridge is made

My spoke sections along the definition's lines: 2.0 x 4.0 at the cup, 5.0 x 2.21 at the web (r 64.5); the smallest
side is 2.0 or more where it carries load (10.15 met; at r 64.5 to 66.6 the spoke sits on the web). Stress
[`rc_calc.out` items 2 and 9]: 1.1 MPa for the cup's 30 g with shock factor 3 (confirmed); **12.8 MPa** at the web for
the definition's 10 N push (over 12). The making step stands the cartridge **on its cup** to pot the dirty face
(definition 10.6 item 1, use 8.5 item 1). A 5 N push of the nozzle near one spoke gives 9 to 15 MPa at the cup end
(guided to free). **Fix:** a potting stand printed at home (FDM, any filament): a tube r 67.3 to 68.3, 32 mm tall, that
carries the ring's top face so that the spokes carry nothing while the pack is potted. Optionally spokes 2.5 wide
from the cup to r 50 (entry outside the cup 14.87 cm2, -1.1 %; the feet stay 2.0).

### F10. MINOR: pad discs at dia 64.0 leave an edge gap; the use file cuts them at 66.7

Design: pad discs cut round M-C11 (dia 64.0) in the 64.5 bore. Air past the carbon through the annulus
[`rc_calc.out` item 5]: 0.1 to 0.8 % with a 0.25 gap; with a disc cut 0.5 small and a stack loss of 50 Pa (the physics
review finds the pad loss unknown, up to hundreds of Pa) **6 % centred, 15 % off centre**. **Fix:** pad discs cut
**dia 65.0** (draw round M-C11, cut 0.5 outside the line), squeezed into the 64.5 bore; the honeycomb stays 64.0.

### F11. MINOR: nothing holds the lip in its groove when it is pulled out tip first

G11's inside dia 136.8 equals the groove's bottom: no stretch. It is held only by ribs 0.6 and 0.8 proud. On the way
out the lip is dragged tip first (risk 2 of the definition) and can roll out of the groove and stay in the bore.
The next cartridge then goes in under a loose ring. **Fix:** cut G11's inside at **dia 134.0** (2 % stretch on the
groove bottom, 3.4 % to pass the upper rib); add to the change step: "look into the skirt: no loose ring".

### F12. MINOR: the tell-tale notch is an 8 x 8.5 cut in a clear basket, seen through the glass

The basket is clear-anodised and is seen from the side through the clear dome. The notch shows a dark slot with red
and grey behind it: the kind of "cut-off feature" 10.14 item 5 forbids, and of "looks like a missing part" the founder
complained about at the inlet (est.: no picture was rendered). Machining: the definition says it is cut with "the
1.5 mm cutter that makes the key notches", but those notches are 1.3 wide (`params.py` bk_key_notch); the notch is a
plain job for a 4 to 6 mm end mill from above, with bottom corners R1.0 (R1 6.3). **Fix:** render the side view
through the glass before modelling; if it is seen, 5.0 wide instead of 8.0.

### F13. MINOR: making order, cure and the carbon

The design's step list (10.4) does not say when the carbon goes in relative to the 48 h cure and the 2 h bake. The
cure gives off methanol, which carbon takes up (est.). The top grid's three dabs need their own cure. **Fix:** order:
pack potted, 48 h, bake 2 h at 60 to 70 C, then carbon and grid, dabs 24 h (est.), lip last.

### F14. MINOR: rulings the use file adds without a ruling

The counter weighted by speed (4 / 5 / 7 per second, "Medium hours"; use 5) changes 10.24 item 5 ("20 hours of fan
running"): at High only it gives 14 h. Four frames instead of three and two tubes of 748: reasonable. The lead rules.
The first-build pad carbon holds about 2.2 g and passes smell after about 3 h of frying (use 4.3, est.), so the 20 h
counter is right only for the honeycomb: the guide must say so where the counter is explained.

### F15. MINOR: part numbers and the silicone sheet

- **M-X07 is taken:** it is the r3 dome gauge (`params.py` gauge; the glass RFQ still names it, lines 89 and 105).
  The lip template needs a new number (M-X08).
- **Sheet:** four G11 rings of dia 143.6 fill a 305 x 305 sheet (2 x 2 = 287 mm). Line 10 also feeds G2 and G6.
  Buy two sheets (est. USD 15 more) or show the nesting. Line 10's text still names G7 and G8 (deleted).
- **Disc guide M-X01** (JLCCNC sheet, dia 138): it must become dia 134 with three tongues 6 x 3 for the web notches.
  Printing it at home (FDM, 3 mm) removes one JLCCNC line (10.12: a short list).

### F16. MINOR: the procedure has no pictures; the food statement is weaker than the ruling says

Brief 10.16 item 5 asks for a written procedure **with pictures**. The use file has none ("to be photographed at the
first build"). The founder makes the first cartridge before any photo exists. **Fix:** CAD pictures of the press, the
disc guide, the potting stand (F9), the section of a finished cartridge and the change step, in `FILTER_CARTRIDGE.md`.
Ruling 10.24 item 1 says "no glass fibre (maker's statement)". The use file found that 3M does not say "no fibreglass"
in words and that its two listings disagree (polypropylene or polyester); the lighter test stands in for the statement.
The lead should know the ruling's premise is a test, not a statement.

## 2. The rulings, line by line

| Ruling | Met? | Evidence |
|---|---|---|
| 10.15 height, drum outside, glass, boards, motor, battery | met | Nothing above the cap changes |
| 10.15 air path: named sections within 2 % | met by ruling | Pack media -5.9 %, carbon face -2.9 %, entry inside the cup -3.9 % (my numbers agree: 130.7 / 32.67 / 14.45 cm2), accepted in 10.29 items 1 and 5. The dirty plenum over the flange (r 50, 14.61) is unchanged: the tabs stand outside the pack (r 67.5 to 69.5) |
| 10.15 simplification: no sensors, magnets, extras | met | Tell-tale only; the fan-speed idea is "an idea, not checked" |
| 10.15 basic hand tools, no soldering | met | Knife, scissors, ruler, oven; thermometer and scale are optional |
| 10.15 no loaded nylon cantilever under 2.0 | met | Spokes 2.0 x 4.0 at the cup, 5.0 x 2.21 at the web; tabs 2.0. The lip ribs (1.0 thick, 0.6 to 0.8 proud) are stubs, not cantilevers |
| 10.15 3 MPa long, 12 MPa shock | partly | 1.1 MPa service; 12.8 MPa at the 10 N push and 9 to 15 MPa in the making step (F9) |
| 10.15 root radii 0.5 | met on paper | Stated for webs, spokes, tabs; also needed where the spoke's foot meets the cup's floor. The mock-up has none |
| 10.15 no wall under the process minimum | met, at the limit | Cup wall, floor grid, ribs 1.0 (MJF 1.0); beads and ridges under the edge size (F8) |
| 10.15 parts that only fix a mistake are designed out; deleted parts listed | met | M-C04, G7, G8, comb bars deleted and listed |
| 10.15 method: definition before model | met | Mock-up only |
| 10.16.1 no glass or mineral fibre | met | Every element listed; Filtrete by lighter test (F16) |
| 10.16.2 synthetic media, two grades, honest efficiency | met | Filtrete MPR 1900 and Pleatex E-Flow; discharged figures stated |
| 10.16.3 carbon after the pack, closed both faces | met | Wire discs plus floor grid and M-C11 |
| 10.16.4 one unit, bare hands, one way only, no sealant at a change, three cartridges' worth | met, with F1, F6, F11 | Upside down it cannot enter (flange dia 145 against bore 141.7); any angle clears (my 12-angle sweep) |
| 10.16.5 written procedure with pictures; life in fan hours; firmware counts | partly | No pictures (F16); the procedure is the baseline's (F3) |
| 10.16.6 everything dirty can be cleaned | not met | F-1, F-2 (F5) |
| 10.18 no visible fastener | not applicable | The cartridge has none |
| 10.21.1 exact product pages | partly | Carbon pad: "exact Amazon page not found" (use 8.1 line 19); Filtrete pages from search results, said plainly |
| 10.22 numbers M-C10 upward; guides FILTER_CARTRIDGE.md, CLEANING.md | partly | M-X07 reused (F15) |
| 10.23 fasteners | not applicable | - |
| 10.24.1 Filtrete, oven check 110 C 1 h | met | Use 3.2; gas not covered (F4) |
| 10.24.2 product media by sample request | met | Use 8.1 line 18b |
| 10.24.3 carbon pad discs closed by scrim or mesh; honeycomb upgrade | met | Size per 10.29 item 4 |
| 10.24.4 DOWSIL 748 | met | - |
| 10.24.5 20 h, reset by long press off the pan | partly | Weighting added (F14); 5 s against the head's 10 s (F3) |
| 10.24.6 product frame material chosen | met | PBT, ruled 10.29 item 11 |
| 10.29.1 to 10.29.8, 10.29.10, 10.29.11 | met as written in the design | The use file does not yet follow them (F3) |
| 10.29.9 pitch beads accepted if the pleats stand hot at High | not confirmed | F2 |
| 10.31.4 45 min auto-off | no conflict | It stops the fan; the counter only counts running |

## 3. Manufacturability and fasteners

- **Frame M-C10, MJF PA12 (R1 6.1):** walls 1.0 (minimum); static gaps 0.5 to 2.45 (over the 0.2 to 0.4 rule); the
  cup is a hand fit that slides once per change, 0.5 per side (R1 asks 0.6 for moving printed parts; this is printed
  in machined aluminium and moves only cold: accepted). No closed cavity. Envelope 145 x 145 x 40: fits. Bow of the
  ring up to 0.4 is taken by the lip (definition 4.1). Undyed grey: UNCONFIRMED on JLC3DP's form (definition risk 5).
  Edge size against beads and ridges: F8.
- **Top grid M-C11:** 1.2 thick, bars 1.5: fine.
- **Basket notch, JLCCNC:** pocket 8.0 wide x 8.5 deep is inside R1 6.3's "4 to 6 x width"; see F12 for the cutter.
  The notch leaves the basket's grip on the cord unchanged in my estimate: the soft element is the cord S5; the 1.0
  wall cantilevered 7 mm from the ledge is still about 1,000 N/mm per bead (est.).
- **Lip G11:** cut by hand round a printed template from 0.8 +-0.18 sheet; F1 and F11 cover thickness and retention.
- **Fasteners (R13, fasteners.py):** the cartridge, the basket's change and the change step use none. The cap's lock
  set screw (r3, 10.23 item 4) is untouched. Nothing to check.

## 4. Walk-through of the steps

**Making (founder, kitchen table):** fold (45 pleats, F7) -> clean-face beads in the comb (F2) -> cut the disc and
three notches on a dia 134 guide with tongues (F15) -> pack into the ring from the flange side, notches on the webs
(F8) -> ring on the potting stand (F9) -> dirty face potted, pitch beads -> clean face potted between the spokes
(room checked: the cap's cone is 2.9 to 3.2 above the pack at r 64.5 to 67, so a flush fillet is safe) -> 48 h -> bake
-> carbon (pads at 65.0, F10) and grid -> 24 h -> lip on (F11) -> lamp check. Every step needs only the listed tools.
The step that cannot be done as the use file writes it today: the 138 disc into the 134.4 ring (F3).

**Changing (cook, bare hands):** lid upside down; basket off (36 to 74 N, r3, unchanged); cartridge out by both tabs
(F6); look for a loose lip (F11); new one in, cup first, any angle (confirmed: every angle clears); push on the flange;
basket on; look for the grey band (only if the frames are grey: F3); reset 10 s on USB (F3). In this order it works.

**Cleaning:** basket by hand (anodised), wipe-only for glass, rim, nut and cap, cartridge never washed: consistent
with 10.16 item 6, except F-1 and F-2 (F5). The cap's chimney bore and the clean plenum, closed in r3, are now wiped
at every change: a real gain.

## 5. The founder's complaints coming back in another form

- "Parts structurally sound": the spokes are the weak point in making and when dropped (F9).
- "Make sure ... we can make replacement filter cartridges and what that looks like": two files describe two
  cartridges and there is no picture of the procedure (F3, F16).
- "Looks like a missing gap" / "not professional": the 8 mm notch in the clear basket (F12).
- "Foolproof ... work the first time": the seal's margin is set by print tolerance (F1); the first frame is the test
  and the frames are a JLC3DP order with long lead time. The adjustable element is the hand-cut lip, which is the right
  place for it; F1 gives it room.
- "Cannot have glass fibre near food": met; gas would melt the first-build media instead (F4).

## 6. Confirmed by recomputation

- The r3 faces the definition uses, probed on the model: cap roof z -21.000 at r 68.0; cap cone matches the
  definition's line within 0.007 at 192 probes (r 36 to 66.5, every 15 degrees); skirt bore r 70.85 (z -24 and
  -26.9); chimney bore r 33.75; plug stops z 5.75 to 8.25 at 30 / 150 / 270 only; basket bore r 73.65; ledge top
  z -31.05 from r 71.0; basket inner face z -36.38 / -36.46 at r 67.5 / 69.5.
- Frame from 10.2, at 12 angles: up stop 0.400, flange to ledge 0.050, cord 1.335, nut 2.250, hub 2.200, nozzle ring
  2.003, mesh 14.15; no overlap at any angle. The lip as cut overlaps the cap by exactly its squeeze ring (340.6 mm3).
- Flow: entry outside the cup 14.93 cm2 (-0.7 %), inside the cup wall 14.45 (-3.9 %), carbon face 32.67 (-2.9 %),
  pack open face 130.7 against 138.9 (-5.9 %); carbon face velocity 1.56 m/s at Medium; suction on the pack 0.49 N.
- Thermal gaps (110 / 150 ppm/K): upper rib 1.15 / 0.92, flange 0.62 / 0.38, cup 0.26 / 0.15 (0.00 with print large).
- Spoke stress 1.1 MPa for 30 g x 3; 12.8 MPa at the 10 N push (the definition's 12.9).
- Air past the cup without a seal, 0.2 to 1.4 % (definition calc B): same method, same order.
- "Upside down it cannot go in": flange dia 145.0 against the skirt bore 141.7.

## 7. Verdict

**Ready to model after the listed fixes.** No part needs a redesign. Before modelling: F1 (raise the lip group 0.7),
F2 (beads on both faces), F7 (45 pleats), F8 (pack 133.4 or taller beads), F10, F11 (lip and pad sizes), and the
new checks. Before the founder's guide: F3 (one cartridge in both files) and F16 (pictures). For the lead to rule:
F4 (first-build cartridge not for gas), F5 (fan wheel and drum inside cannot be cleaned), F14 (weighted counter),
F12 (notch width after a picture).
