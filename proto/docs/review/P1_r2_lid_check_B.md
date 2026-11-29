# Check B of the P1 lower lid (second revision): building it, using it, heat, safety, faults

Checker B, 28 November 2026. Document under check: `proto/docs/P1_r2_lid_group.md` (with its check script, numbers, figures, glass drawing and request for quotes). I have not changed any of the author's files.

- My own numbers: `python3 proto/docs/review/P1_r2_lid_check_B_calcs.py` (it loads the author's geometry functions so that we argue about the design, not about two different spheres; everything else is computed independently). Section numbers B1 to B17 below refer to its printout.
- Tags as in the document: **(est.)** an estimate made here; **UNCONFIRMED** a fact nobody has checked; **(recalled)** a value I remember from a standard or datasheet but could not open here.
- The author's script runs and passes (exit 0). Its numbers that I re-derived agree (list in section 9). Where I disagree, it is because the script does not check something, not because it computes it wrongly.

---

## In plain words

**The lower lid is a good, well-reasoned design with one fault that stops the order and a handful that would make the first build fail or the first cook go wrong.** All of them can be fixed on paper before anything is bought. The glass request can go out today after two small edits.

1. **Blocker: the filter cartridge cannot lock.** Its three steel pins are 2.0 mm thick, but the slots they must slide into in the clamp nut are only 1.6 mm high. As drawn, the cartridge goes up into the lid and will not turn. Fix: 1.5 mm pins, or a 2.3 mm slot (section 8, F1).
2. **The founder cannot tighten the hub nut with the tool in the order.** The nut sits inside the dome. The spanner is a flat 140 mm plate with a 130 mm handle: at the height of the nut's posts the glass comes down to it at 70 mm from the centre, so the plate and its handle cannot get there (F2).
3. **Two machining mistakes:** the magnet pockets leave a wall of 0.125 mm (JLC's minimum is 0.8), and the screws of the rim can bottom in their threads before the ring closes (F3, F15).
4. **The rule for thick seat gaskets is unsafe for thick or wide glass.** With the 3.2 mm gasket the rubber tube round the glass edge is squeezed past its limit and the aluminium top ring comes to 0.28 mm from the glass. Take the extra thickness under the seat ring instead (a 3 mm pan silicone), and keep the glass gasket at 1.6 mm (F5).
5. **The glass request's "option B" would let a factory send a dome 7 mm taller or lower at the hole** than ours (the lid then breaks the 133 mm limit or the food room drops to 23 mm), and a 3 degree slope error crushes the nut's gasket so that metal touches the glass. Delete that rule or tighten it before sending (F4).
6. **Several ways to put the cartridge back wrongly are silent**: nozzle ring left off or upside down, spring pads lost, filter frame or basket left out, mesh left out of the basket. The cartridge sensor only knows that the cartridge is locked. Your own earlier ruling (lead decisions 12.5 item 7) says the flame-trap mesh must be fixed in the basket for exactly this reason; P1 makes it removable (F6, F7).
7. **Nothing tells the cook how to use it safely.** The rim is bare aluminium out to 329 mm across: about 80 to 115 C on induction and 160 to 245 C on gas (est.); bare metal burns in about one second above about 65 C. There are no instructions for lifting, waiting, washing (anodised aluminium must not go in a dishwasher), the turn direction, or what to do if the glass breaks, when the centre unit with its battery falls into the hot pan (F11, F12, F14).
8. **A stuck cartridge unscrews the hub nut.** Turning the cartridge out turns the nut the loosening way; a greasy, stuck cartridge can take 3 to 10 N m by hand, and the nut holds about 1.6 to 7.9 N m (est.) (F8).

What is right, and checked: the glass edge and stack, the height margin (no glass the arrival check accepts pushes the head past 133 mm, with or without shims), the nozzle set inside one part, the float of the nozzle ring, the cartridge sensor (it reads "locked" only within about 6 to 8 degrees of the lock, well inside the 13 degrees where the pins are already held), the clamp force on the glass (a hand on the spanner cannot crack it: 2 to 19 MPa against at least 69 MPa of tempering), the three-fold symmetry (a cartridge or basket 120 degrees round is fine, 60 degrees round will not go in), the frame cannot go in upside down, and the rim's edge lips stay clear of the pans.

---

## 1. Building it, step by step (document section 11)

Tools the document lists: 2.0 mm hex key, the two spanners M-X06, craft knife and cutting mat, the templates M-X03, calipers, a steel rule, feeler gauges, smooth-jaw pliers, a kitchen scale.

### 1.1 The arrival checks (11.1)

| Part | Can a student do it with the listed tools? | Is the pass band right? |
|---|---|---|
| Glass: thickness, hole, flatness, height, chips, tempering | Mostly. **Missing:** the polarising filters (not in the tool list; a phone screen and polarised sunglasses work); a flat reference surface (a kitchen table is not flat to 0.5 mm: use a glass shelf or a stone worktop). **Height:** "rule across the hole, calipers' depth rod" reads from the top of the rule: **subtract the rule's thickness** (about 0.5 to 1 mm; not said) and measure at three places 120 degrees apart. The rule rests on the hole's arris, which reads about 0.2 mm low (slope 15.5 degrees over 0.5 to 1.0 of arris) | **Thickness 3.0 to 4.2 rejects good glass.** A "3 mm" float glass may measure 2.8 (EN 572 ±0.2, recalled). At 2.8 every clearance stays positive: spokes and bayonet ring to the hub 0.29 (0.50 at 3.0), chimney to guard 1.04 (B7). Pass band 2.8 to 4.2. Height 66.3 to 70.3: right (it is the drawing's ±2.0) |
| Choice of S2 from H and t | The formula (H − 68.25) − 1.05 (t − 3.0) is correct: I derived the same from the geometry. **The rule is unsafe at its thick end and incomplete at its low end**: see 7.3 and F5 | Below −1.6 no gasket restores 30 mm; the rule does not say what to do (the document's text says "that dome is then the spare", the table does not) |
| Dome gauge M-X07 | Its use is not described. As drawn (profile with a foot and "go and no-go steps at 66.3 and 70.3") it gives pass/fail only, not the 0.8 mm bands the S2 rule needs | Describe: stand the gauge over the dome on its foot; read the gap at the top (or under the foot) with feeler gauges |
| Seat ring wall 8.48 ±0.05 | Calipers' depth rod: at the limit of a caliper's accuracy (±0.02 to 0.03); acceptable | Right |
| Seat ring flat, rocks < 0.5 | Yes, on a flat reference (see above) | Right |
| Hub and nut run together | Yes | Right |
| Cap: chimney in the well, pin holes | Yes | Right |
| Nozzle rings: rib height 2.00 ±0.05 | **The method does not measure it.** A rule laid across two ribs 30 degrees apart passes over r 72.4 at its middle, inside the lip; a pin on the crest is not under it. Use the calipers' depth rod from a rib top down to the crest beside the rib, or rely on JLC's inspection report (ask for the 12 rib heights) | Right |
| Basket slots: 1.4 pin passes, 1.6 does not | **Gauge pins not listed** (drill shanks of 1.4 and 1.6 serve) | Right |
| Silicone tube, cord, sheet | Yes (calipers; do not squeeze the tube) | Right |

### 1.2 The assembly steps (11.2)

| Step | Can it be done as written? | Can it be done wrong, and would it be noticed? | Missing tool, material, hand or skill | Is the check measurable, is the band right? |
|---|---|---|---|---|
| 1. Cut the silicone; join cord and tube ends | Mostly. **G7 (5 × 441 mm) cannot be cut in one piece from the 305 × 305 sheet BP-45** (its diagonal is 431 mm; B17). Knife accuracy along a 1.5 mm template on 2 mm silicone: about ±0.3 to 0.5 mm, with a slanted cut face (est.). Enough for every part except S1, whose template equals the recess exactly (zero clearance, F16). The templates cannot be "two nested rings" (ring B, r 133 to 142.6, lies inside ring A's band, r 124.2 to 163.3): order them as separate parts | A cord joint made in the air and then stretched 1.9 % over the skirt can open later; joining it in place in the groove is safer. G8 cut 208 mm leaves a 1.9 mm butt gap on the plug (cut 210) | **Cutting mat A2 (600 × 450) or larger**: the S1 ring is 327 mm across and does not fit an A3 mat. Isopropyl alcohol and a lint-free cloth (to degrease before RTV). Nitrile gloves | "Joints hold a firm pull": a pull can break a fresh RTV butt joint; say "a gentle 10 % stretch after 24 h" |
| 2. Bond S1 under the seat ring | **3 g of RTV108 makes a 0.08 mm film over 353 cm² (B5): it cannot be spread that thin before it skins (about 10 to 20 min).** 24 h is short for a film sealed under 2 mm of silicone; allow 72 h (est.) | Voids and dry patches: not visible (the sheet covers them); a peel test on an offcut shows the bond | A board of 340 mm or more and a weight of 2 to 5 kg (not listed); a notched spreader or a plan of three beads | "1.0 proud of the lips": measurable with the depth rod at 6 places. Right |
| 3. Seat ring up, S2 on the land | Yes | S2 off centre: noticed in step 4 | - | - |
| 4. Dome in, tube in the gap | Yes, two hands | Tube twisted or its joint at a boss: noticed | Cotton gloves (fingerprints on the glass) | Right |
| 5. Top ring and 12 screws to metal | Yes; 30 to 47 N per screw is light. **A screw can bottom in its thread before the ring meets the wall** (tip 7.55 to 8.39 mm below the ring against 8.0 mm of full thread, B4) | A screw that bottoms leaves a gap at its boss: the 0.05 feeler finds it, but the founder then has to shorten a screw. A tube pinched under the ring's inner edge is not covered by the checks | - | Feeler between ring and wall: possible between the bosses. **"Gap ring to glass 1.2 to 3"**: with valid glass on the standard S2 the smallest is 1.14 (B6), so the band should be 1.0 to 3.0; with S2 2.4 it falls to 0.72 and with S2 3.2 to 0.28 (F5) |
| 6. Hub in; band, G2 and nut from below | **The lid sits on its rim on the table; its underside cannot be reached.** Turned over, the hub falls out of the hole. A stand that raises the lid about 100 mm (three tins under the brim) is needed. Starting a fine M87.6 × 1.5 thread blind from below while holding G2 and the band on the nut is fiddly; cross-threading is possible | **The centring band G6 can be forgotten and nothing shows it**: it is hidden in the hole. Without it, a knock on the drum puts the aluminium collar against the glass hole edge, the most fragile place of tempered glass (F6) | Stand or three tins; a third hand helps | "Turns freely to touch-down": right; it also catches a cross-thread |
| 7. A quarter turn with two spanners | **Not as written.** (a) The nut spanner cannot reach the posts inside the dome (F2, B3). (b) After the gaskets touch fully, a quarter turn would need about 17 kN and 300 N m (est., B9): the founder will reach the 4 N m "firm pull" after a few degrees, or will lean on it. The angle is not a control; the pull is | Over-tightening with the listed spanner cannot crack the glass: even 39 N m (two hands, 200 N at the end of the handle) gives 2.2 kN and about 19 MPa of bending at the hub (upper bound, est.) against 69 MPa or more of tempering. What cracks glass here is metal or grit on it, not torque | A nut key that fits inside the dome (F2) | "Hub cannot be turned by hand": right. "Stops before 3.0 turns": right. "Collar 2.1 mm below the flange": **not measurable** after assembly (hidden); it is guaranteed by the parts |
| 8. Pins and magnets | **The pins' protrusion is set by nothing.** Pliers press a 3 mm pin until something stops it; the drawing wants 1.1 proud outside and 0.4 inside the bore. Pressed flush inside, a pin stands 1.5 proud and hits the slot bottom by 0.15 (B1). "All the same pole up" is not needed: the Hall switch is omnipolar (`pcb/hall_board/DESIGN.md`) | A pin pressed too far binds the bayonet: noticed at step 14. A pin left out: the cartridge locks on two pins and hangs tilted, the nozzle uneven: silent | Wipe off excess compound (uncured anaerobic stays tacky outside the joint); 24 h cure | **The pin check is muddled**: "a pin gauge of 0.8 does not pass between the pin and a rule laid on the chimney" does not measure the protrusion. Better: trial-fit the bare cap into the nut (before the dome) and turn it to the lock |
| 9. Pads and nozzle ring | Yes | Pads left out, ring upside down: **silent** after assembly (F6) | - | Kitchen-scale check: right, roughly |
| 10. Carbon plug | Yes, but the three pin ends stand 0.4 mm into the bore and scrape the 0.8 mm wrap as the plug passes them (0.45 mm interference, B1). The hand-cored plug (±0.3 to 0.5, est.) decides whether the wrap is loose or too tight | Plug left out: silent (smell only) | - | Right |
| 11. Pack, potting, frame into the skirt | Potting a cut pleated disc into a round frame is a skill step (syringe, masking). **The frame band G7 does not grip**: 0.8 band in a 0.9 space (the 0.2 groove is not in the author's check, F10). The frame is then held only by the basket | Frame left out of the cap: **silent** (F6). Upside down: **prevented** (flange Ø146 cannot enter the skirt bore Ø142) | Syringe or nozzle for the sealant; kitchen oven for the bake (60 to 70 C, 2 h [R5]) | "Flange 3.2 below the skirt's end": measurable. Right |
| 12. Cord into the groove | Yes | Cord left out: the basket will not stay on: noticed | - | - |
| 13. Mesh, retainer, basket | Cutting 40-mesh stainless cloth to the cone's development needs **tin snips and a paper or laser-cut pattern** (not listed); the retainer goes in and out with **a pick** (not listed) | Mesh or retainer left out: **silent** (F7) | Snips, pattern, pick | "A pull of 2 to 5 kg": needs a **luggage scale** (not listed) |
| 14. Cartridge into the lid | Yes, but "lid upright or on its back": upright means holding it in the air; on its back it rests on the grip head (button, light ring) once the upper lid is on, and on the hub before. A stand is needed (F11). "Clockwise seen from below" becomes "clockwise as you look into it" when the lid is upside down: say so | Not turned fully: if it is in the horizontal leg, it is held and the sensor reads "locked" only within about 6 to 8 degrees of the lock (B8): fine. Not turned at all: it falls out | Gauge pins 1.8 and 2.2 (drill shanks) as go and no-go for the nozzle | **"The ring's top within 0.8 of the cap's cone" and "the posts do not touch the cap (0.5 feeler passes)" cannot be measured** with the cartridge in (the slot is reached only through the 2 mm nozzle). Replace by: "1.8 mm pin enters the nozzle between two ribs, 2.2 mm does not, at four places; seen from above through the glass, all 12 ribs touch the glass" |

**What section 11 does not have at all:** the stand (or bowl) that holds the lid upside down without loading the head or the hub; a final "nothing left out" list; the first warm run (RTV fully cured, potting baked, silicone post-cured before food: see 4.1); re-tightening the hub nut after the first three heat cycles (silicone takes a set and the clamp falls, B9); the cook's procedure (section 2).

---

## 2. Using it: the cook's side

The document does not describe it. This is what the parts as drawn ask of the cook.

### 2.1 Taking the cartridge and basket out, and putting them back

| Action | Force, grip, heat (est. unless sourced) | What it needs that is not there |
|---|---|---|
| Lift the lid off the pan | By the grip head only. Air round the head 47 C on induction, 130 C on a medium gas flame; the forearm passes air at 61 / 158 C [gas_exterior, section 3]. The rim is bare aluminium at about 80 to 115 C on induction (est. [R1]) and 160 to 245 C on gas (document section 8) | The instruction "lift by the head; on gas wear oven gloves; keep the lid level" (lead decisions 12.4 item 9: the dish spills through the slots when the lid is tilted) |
| Put it down to work on it | Upside down, the lid rests on the grip head (button, light ring, battery) with 1.2 to 1.4 kg on top, and rocks | A stand: a mixing bowl or pot 20 to 26 cm across and at least 9 cm deep, with a towel on its rim, so that the glass rests on the bowl and the head hangs inside without touching (the head stands about 80 mm above the glass at r 100) (or a printed ring stand) |
| Wait | Basket dish 92 to 117 C on induction [V4 CFD]; on gas unknown (document assumes 150 to 200 C). The rim ring alone cools from 110 to 50 C in about 2 to 5 min in still air (B15; the glass and S1 slow it) | "Wait 10 minutes (15 on gas) before touching the rim or the basket" |
| Unlock the cartridge | Push the basket in about 1.0 to 1.3 kg (pads 10 to 13 N), turn it 20 degrees anticlockwise as you look into the lid (with the bayonet as drawn; F8 proposes the opposite hand), let it come down. The detent is a 0.3 mm drop under 10 N: a soft feel, no click | The direction and the push, written; a mark to aim at |
| Pull the basket off the cap | About 35 N (3.5 kg, est. [document 7.5]); hold the cartridge by its chimney, not by the nozzle ring | Say where to hold. With the frame band as drawn (F10) the frame and pack fall out at this moment |
| Wash | Basket and mesh: warm water and dish soap by hand. **Anodised aluminium must not go in a dishwasher**: alkaline dishwasher detergent dissolves the anodic film, the dye fades and the bare metal then darkens and pits (R1 says hand wash only; the brief 7.10 says P1 does not show dishwasher life). The filter pack and the carbon must stay dry | All of this, written; and which parts the cook may take apart (I recommend: the basket only; the nozzle ring, pads, frame and carbon are the founder's) |
| Put back | Basket onto the cap: three notches on the keys, push until it clicks. Cartridge: pins into the entry legs (find them by turning while pushing; they repeat every 120 degrees), push in about 1.3 kg, turn 20 degrees clockwise as you look into the lid | **What tells the cook it is locked?** Only the soft detent. Nothing is visible from inside. From above, through the glass, the black nut lip (r 62) and the cartridge's flange (r 75.5) are both visible: three engraved marks on each, lined up when locked, would show it. The cartridge sensor could also make the light ring blink once when it closes (a firmware request to the upper lid) |

### 2.2 Every wrong way to put it back

| Mistake | Prevented by a key? | Seen by the sensor? | What happens | Verdict |
|---|---|---|---|---|
| Cartridge not turned | - | Yes: pins in the entry leg, magnet 11.4 mm off, 0.4 mT (B8) | It falls out at once | Safe |
| Cartridge half turned (pins in the horizontal leg, short of the detent) | Held by the slot from 13.4 degrees before the lock | Reads "locked" only within about 6 to 8 degrees of the lock (B8) | Held; pads keep it there | Safe |
| Cartridge 120 degrees round | Three-fold symmetric: same as correct | - | Nothing | Safe |
| Cartridge 60 degrees round | Yes: pins meet the bayonet ring's underside | - | Will not go in | Safe |
| Basket 60 degrees round | Yes: the keys stop the bead (but see F19: the keys only just engage) | - | Will not go on | Safe |
| Frame upside down | Yes: flange Ø146 against the skirt bore Ø142 | - | Will not go in | Safe |
| **Nozzle ring left off** | No | No | Nozzle about 5.9 mm instead of 2.0 at r 75.5 (cap flange top z -20.4 to the glass at z -14.5): the air-wash jet becomes a slow, wide stream | **Silent, changes the air path** |
| **Nozzle ring upside down** | No (it still slides on the land) | No | Its 12 ribs fall between the six pad pockets (ribs at 15 + 30k degrees, pockets 7.5 degrees wide at 0 + 60k), so it stands on its ribs on the bare flange; its flat face then lies about 1.2 mm under the glass at r 75.5: a plain slit of about 1 mm with no ribs, about 5 cm² instead of 9.1 (est.) | **Silent, changes the air path** |
| **Pads missing (some or all)** | No | No | With none the ring drops 1.2 mm onto the flange: nozzle about 3.2 mm. With some, the ring tilts: uneven jet round the dome | **Silent, changes the air path** |
| **Frame with pack left out** | No | No | Fumes go from the basket straight to the carbon and the fan: no particle filter, grease on the carbon and the wheel | **Silent, changes the air path** |
| **Basket left out** | No | No | No grease trap, no flame trap; fumes straight into the pack's dirty face | **Silent, changes the air path** |
| **Mesh sleeve or its retainer left out of the basket** | No | No | The flame trap is gone; with the retainer out, the mesh can lift and let grease past | **Silent** (lead decisions 12.5 item 7 foresaw exactly this) |
| Carbon plug left out | No | No | No smell removal; the chimney is open | Silent (smell only; air path changes little) |
| One ear pin lost | No | No: the other two still lock it, and it reads "locked" | The cartridge hangs tilted on two pins; nozzle uneven | **Silent** |
| One magnet lost | No | In one of three orientations the fan will not start | Confusing, but safe | Safe |
| Gaskets G1 and G2 swapped (founder) | Partly: G2 (Ø124) sticks out 8 mm from under the hub flange (Ø108) | No | Hub 0.75 lower (smaller fresh-air gap), cartridge 0.8 lower: pad squeeze falls from 1.0 to about 0.2, the ring may leave the glass | Visible if the founder looks; say so in step 6 |
| **Centring band G6 forgotten (founder)** | No | No | Aluminium collar 1.0 mm from the glass hole edge; a knock on the drum puts metal on glass | **Silent; glass-breakage risk** |

The silent ones are finding F6 (with F7 for the mesh). Two cheap rules remove most of them for the cook: **the cook takes off only the basket**, and **before every cook, two looks**: into the lid (metal basket with its mesh, no white pack showing), and down through the glass (all 12 ribs of the nozzle ring touching the glass all round).

---

## 3. What happens when something goes wrong (failure table)

Likelihood and severity are my estimates for a prototype used for tens of cooks by its builder. "Notice" says how the cook or founder would find out.

| Part or joint | Fault | Effect | Notice | How bad | Change that removes or reduces it |
|---|---|---|---|---|---|
| Ear pin | Works loose (1.5 mm of grip in anodised aluminium; compound at 131 to 138 C on gas against 180 C) | Installed, it is trapped: 0.25 mm to the slot bottom outside, the carbon wrap inside. Out of the lid it can fall out; refitted on two pins the cartridge hangs tilted, nozzle uneven | Only if the cook counts pins | Medium | Pins flush with the bore (length 2.6) so the carbon traps them; "three pins?" on the before-use list; pins as a part of the cap (F9) |
| Magnet | Comes unstuck (compound at its 180 C limit on the clean side on gas) | Sits loose 1.35 mm under the guard. The guard's holes are Ø4 [arch r2, V4]: a Ø3.18 magnet passes. The motor's bell (steel, N52SH inside) is about 6 mm above the chimney top and pulls it hard at that range (est.): it can be pulled through onto the spinning bell and hub cup and thrown into the wheel | Rattle, noise, imbalance; or the fan will not start in one orientation | Medium (wheel damage; no harm to the cook) | A strip of polyimide tape (BP-26, rated about 260 C) over the three pockets after bonding; or stake each pocket rim at three points; guard holes over r 31 to 35 no larger than 2.5 mm (interface) |
| Spring pads S4 | Lost (they lie loose in open pockets) or harden | Lost: ring drops or tilts (2.2). Hardened by heat (compression set): preload falls from about 10 N toward 2 N (est.); detent hold weakens | Not noticed | Medium (air path) | Bond each pad into its pocket with a dot of RTV108; the cook never takes the ring off |
| Basket cord S5 | Lost, joint opens, hardens | Basket will not stay on (noticed); hardened: pull-off falls from about 35 N toward 20 N (est.), still about 18 times the basket | Basket comes off too easily | Low | Join it in place in the groove; a bought 2 mm silicone O-ring of about 143 mm inside (UNCONFIRMED size) |
| Edge tube S3 | Joint opens | A 10 to 20 mm gap in the hold-down; the other 98 % holds the glass | A gap visible between the top ring and the glass | Low | Plug length 20 mm with RTV, joint between two bosses (as written) |
| Pan silicone S1 | Lets go at the hot outer edge on gas (S1 230 C, RTV108 204 C continuous; brim up to 245 C, est.) | The edge hangs below the outer lip; folds under when the lid is set down: a local leak; on gas, hot flue gas seeps in | A flap visible under the brim | Low to medium | Re-bond; a 260 C sheet if found; never on a high flame (brief 10.5) |
| Rim screw | Backs out | Ring held by the other eleven; head stands proud | Visible, and catches a cloth | Low | Check heads flush every 10 cooks; the screws are well preloaded because the ring sits metal to metal |
| Hub nut | Loosens: (a) heat cycles (silicone set lowers the clamp from about 230 N toward 50 N, est.); (b) fan vibration on a low clamp; (c) a hand twists a stuck cartridge (3 to 10 N m against 1.6 to 7.9 N m, B9) or the drum (direction not yet defined) | (a, b) the hub rocks; G1, G2 leak; (c) the nut unscrews with the cartridge; after 4.3 turns hub, drum and head are held by nothing but the cook's hand | The hub turns or rocks against the glass | High in case (c) | Re-tighten after the first three heat cycles; before each cook "the drum does not turn on the glass"; make the cartridge's release turn and the drum's release turn the tightening direction of nut and hub (F8); "if the cartridge is stuck, warm it and soak, never force it" |
| Glass | Breaks (impact, edge chip, thermal shock from a cold splash, inclusion) | Tempered glass dices into pieces of about 5 to 10 mm: they fall into the pan and over the hob. The rim ring (329 g) stays on the pan. The centre unit (hub, nut, cartridge, basket, drum, neck and head with the battery, about 566 g, largest Ø149) falls through the ring's Ø246 opening into the pan: dish on the food, head about 55 to 85 mm above the pan floor inside the pan wall (B13, est.) | Loud | **High**: a lithium pack in a 230 C pan (induction) or in the flame's gas (gas) | Gas: dummy cell only (brief 10.7, keep it). Induction: attended, a fire blanket at hand; written action: "hob off, lift the centre unit out by the head with an oven glove, set it on a stone or metal surface away from anything that burns, watch the head for 30 min; throw away the food" (F12) |
| Seat ring | Arrives warped (96 % of a 12 mm plate machined away) | The S1 underside is not flat: leaks where it stands proud. The glass's tube force does not pull it flat (it is internal to the rim); the wall makes the ring stiff, so it keeps its shape | Arrival check: rocks more than 0.5 | Medium | Specify 6061-T651 (stress-relieved plate) and flatness 0.5 after anodising on the drawing; reject over 0.5 |
| Nozzle ring, bayonet | Glued by grease or burnt oil (the slot breathes fumes and steam when the fan is off) | Ring stuck high: the cartridge will not lock (noticed). Ring stuck low: nozzle opens (silent). Bayonet stuck: see hub nut (c) | Partly | Medium | Clean the ring and land; the "look through the glass" check; never force a stuck cartridge |
| Carbon | Swells or its wrap swells in oil | Plug tight in the chimney (hard to change); no effect on the air | When changing it | Low | Measure the cored plug, choose the wrap from 0.8 or 1.6 sheet to fit |
| Water after washing | Rim gland: water enters through the 2.3 mm gap and stands in the trough under the tube at the glass edge (closed at the bottom by the glass on S2). Pad pockets, cord groove, under the nut's lip, in the thread: small amounts | When the lid next heats (rim 80 to 245 C), the gland water boils off past the tube: a puff of steam and a hiss at the rim for a minute; the thread water drains into the slot and leaves as fog on the glass. Detergent and minerals build a white crust in the gland over time | Steam at the rim at the start | Low | Do not immerse the rim; wipe it; dry upside down for an hour; first minute of a cook with the fan on |
| Corrosion | Anodised 6061 with A2 screws and pins; salt in condensate; heat | Anodise is an insulator, but it is thin or absent in tapped threads and broken where pins are pressed: a galvanic couple in salty water. White powder at the screw holes and pin bores over months; screws can seize | White deposits | Low for a prototype | Rinse with fresh water and dry; a film of silicone grease on the rim screws' threads (outside the food zone) |
| Dishwasher | Alkaline detergent on anodised aluminium | Film dissolves, dye fades (black parts go grey), bare metal darkens and pits; filter pack and carbon destroyed if wet | Visible after one or two cycles | Medium (cost, looks) | Hand wash only, written on the first page of the guide (F11) |
| Drop from the counter (0.9 m) onto tiles | 12.5 J (1.42 kg) to 14 J (1.60 kg) | On the brim's edge: the 1.0 mm web bends; if the wall moves 2.6 mm the glass edge is hit and the dome shatters. Flat on the rim: S1 cushions, but the 566 g centre unit decelerates at roughly 450 to 900 g in 1 to 2 mm (B14, est.) and loads the glass at the hole: breakage likely (not computed). On the head: the nylon hooks may break, the hub is levered against the hole, the battery pouch can be crushed | Obvious; a crushed pouch may not be | High | After any drop: check the glass for chips at the hole and the edge, the rim flat on a table, the hub not turning; if the head took the blow, replace the battery pack and do not charge the old one |

---

## 4. Food and people

### 4.1 Every material above the food or touching a pan

Temperatures: induction from the V4 simulations as quoted in the document and [R1]; gas at a medium flame from `analysis/cfd/gas/gas_exterior.md` sections 3 and 6. **The interior gas study (`gas_interior.md`, `P1_gas_thermal.md`) does not exist yet**, so the inside-the-dome values on gas are the document's assumptions. Food cooked under P1 is not eaten (brief 8.12); the column "food-contact grade" says what would be needed if it were.

| Material, where | Induction | Gas, medium flame | Rating | Food-contact grade? | Drip or shed into the pan? | Smell? |
|---|---|---|---|---|---|---|
| Tempered soda-lime glass, dome | Inner face 87 to 104 C | Outer up to 154 C | About 250 C, shock 180 to 200 K [R4] | Glass is inert | Condensate runs down it into the pan (accepted, lead 12.3 item 8). Pieces if it breaks | No |
| S1 pan silicone, RS PRO 205-543 white 2 mm (the only part that touches the pan) | 154 C at the pan, 182 C on a 260 C pan [R1] | Up to 245 C at the outer edge (upper bound) | 230 C | "Suitable for food processing gaskets"; FDA on the white version UNCONFIRMED [R2] | Hardens and can crack at the outer edge on gas; that edge lies outside a 12.5 in pan rim (r 159 to 163) | New peroxide-cured silicone can smell on first heating: post-cure (below) |
| RTV108 film under S1 | As S1 | As S1, near its edge | 204 C continuous, 260 C short [R2] | FDA 21 CFR 177.2600, NSF 51 [R2] | No, once cured | Vinegar (acetic acid) while curing: **fully cured (72 h) before the first heat** |
| 6061 anodised: seat ring and top ring (clear), hub, nut, cap (black), frame, basket (clear) | Rim 80 to 115 C (est. [R1]); basket dish 92 to 117 C; cap 72 to 102 C | Rim 160 to 245 C; cap and frame 131 to 172 C (assumed) | Aluminium: no limit here. Anodise crazes above about 100 C (cosmetic); black dye fades above about 200 C | Sealed anodised aluminium is used for cookware; the black dye has no food listing (UNCONFIRMED at JLCCNC) | Condensate from the air-wash slot runs over the black cap and nut and drips from the nozzle lip into the pan (lead 12.3 item 8): traces of dye possible. The basket's dish holds grease that runs out if the lid is tilted | No |
| A2 / 304 stainless: rim screws, ear pins, mesh, retainer | As their parts | As their parts | No limit | Stainless: yes | No | No |
| PEEK natural nozzle ring | 60 to 105 C | 131 to 138 C | About 250 C | Food grades exist; JLCCNC's grade UNCONFIRMED (and its stock) | In the drip path from the lip | No |
| POM-C acetal spare ring | 60 to 105 C | 131 to 138 C | About 100 to 110 C continuous | Food grades exist; grade UNCONFIRMED | In the drip path | Long hot use gives off formaldehyde smell: **induction only**; mark it (black) so it is never left in for a gas run |
| S2, G1, G2, bands, tube, pads, cord (silicone sheet, tube and cord BP-08, BP-43 to BP-46) | About 96 C (rim lip), 37 to 102 C inside | 131 to 172 C; rim lip 137 C | 200 to 230 C | BP-08 FDA [P04]; BP-43 to BP-46 "food grade" UNCONFIRMED (no listing checked) | S2 is inside the dome at the glass edge (condensate) | As S1: post-cure |
| Retaining compound (Loctite 648 class) on pins and magnets | To 80 C | Pins about 131 to 138 C; magnets up to 172 C | 180 C | No food listing | Uncured excess outside the joint stays tacky: wipe it off | Can smell when overheated |
| DOWSIL 748 potting of the pack | 63 to 89 C | 85 to 172 C (assumed) | 177 C, 204 C short [R5] | FDA 177.2600, NSF 51 [R5] | No | Methanol while curing: cure 24 to 48 h and bake 2 h at 60 to 70 C [R5] |
| Carbon honeycomb | 63 to 89 C | To 172 C (assumed) | Survives 125 C [R5] | Binder UNCONFIRMED [R5] | Black dust from cutting and coring: blow it off before fitting; it sits above the pack, not over the food. On gas it gives back held smells [R5] | Yes, on gas |
| Filter media | 63 to 89 C | 85 to 172 C | Gas media 130 C or more [R5] | Not food parts | Glass-fibre media can shed fibres into the basket (not the food: mesh and dish between) | Possible when new |

**Before the first cook (missing from the document):** all silicone parts post-cured in the kitchen oven, about 2 h at 200 C (the rim can go in whole once S1's RTV has cured 72 h; aluminium and RTV108 take it), then a 15 min empty run on a medium pan with the fan on, outdoors or under the hood. This removes most of the new-silicone and curing smells (est.: common practice for peroxide-cured silicone; check the sheet seller's advice).

### 4.2 What the cook's hand meets

Contact burn thresholds (EN ISO 13732-1, **recalled, approximate: check the standard**): bare or anodised metal about 65 C for 1 s, 58 C for 4 s, 55 C for 10 s; glass about 75 / 66 / 62 C; plastics and silicone about 80 / 72 / 67 C (B15).

| Surface | Induction | Gas, medium flame | Verdict |
|---|---|---|---|
| Seat ring, brim, top ring and its 12 screw heads (bare aluminium and stainless, out to Ø329) | 80 to 115 C (est.) | 160 to 245 C (est.) | **Never a grip.** Burns in under a second on either hob. The production design's rim was silicone-covered (it could be touched briefly at about 80 to 95 C); this one is bare metal |
| Outer glass | 69 mean, 87 hottest | 135 mean, 154 hottest | Never |
| Grip head (nylon) | Air round it 47 C | Air round it 130 C; air on the forearm beside it up to 158 C | Induction: hold it. Gas: oven gloves, and lift from the side, not over the top |
| Basket dish after cooking | 92 to 117 C | Unknown (150 to 200 C assumed) | Wait or gloves |

**What the founder needs written, on the first page of the guide:**
1. Lift and carry the lid by the grip head only. Never by the rim or the glass, on any hob.
2. On gas: oven gloves (silicone or aramid) for the head too; reach in from the side.
3. Keep the lid level when you lift it (the dish holds grease that runs out through the slots when tilted).
4. Set it down on a trivet or a stone surface, never on plastic or a laminate worktop (the rim can be at 245 C on gas).
5. Wait 10 minutes (15 after gas) before touching the rim, or before taking out the basket.
6. Hand wash only: no dishwasher, no oven cleaner, no long soaking. Keep the filter pack and the carbon dry.
7. Before every cook: look into the lid (the metal basket with its mesh is there) and down through the glass (all 12 ribs touch the glass); check that the drum does not turn on the glass.
8. If the glass breaks: switch the hob off, lift the centre unit out by the head with an oven glove, put it on a stone or metal surface away from anything that burns, and watch it for 30 minutes. Throw the food away. Gas tests are run with the dummy cell only (brief 10.7).

---

## 5. The binding brief: every ruling that concerns the lower lid

Status: **met**; **departed, stated** (the document says so); **departed, not stated**; **missed**.

### 5.1 Ruling by ruling

| Where | Ruling (short) | Status | Evidence |
|---|---|---|---|
| Brief 2 | Custom parts by JLC; everything else bought, with a link; real sizes in the CAD | Met for the JLC parts; the glass from a lid factory is ruled (10.5.2). **Missed for BP-43 to BP-49** | Document 12.3 item 3: "no listing was checked"; no links, no second sources |
| Brief 2, 3.8, 9.3 | Screws, snaps and plugs; no glue | **Departed, not stated** | RTV bond of S1, RTV joints of cord and tube, retaining compound on pins and magnets. (The pack potting is ruled by R5 and 10.5.5.) Acceptable, but list them as the departures they are |
| Brief 2 | V2 air path and V4 sizes kept | Met within 3 % except three rows, stated (checker A's field) | Document section 6 |
| Brief 3.6 | Bought food-grade 230 C sheet as one flat ring, clamped by screws to a rigid JLC ring; dome held through a gasket; one flat seat for 10 to 12.5 in | Met, with a stated change (S1 is glued, not clamped) | S1 r 124.2 to 163.3, flat; pan limits in 5.2 |
| Brief 3.10, 10.7 | Cartridge-presence interlock, hardware | Met | Magnets and Hall switch; it cannot see the faults of 2.2 |
| Brief 4.1 | Link and second source for every bought part | **Missed** for BP-43 to BP-49 | as above |
| Brief 4.2 | JLC design rules checked (wall, hole, gap, thread, size), fits from JLC's accuracy | **Missed in three places** | Magnet pocket wall 0.125 (F3); slot height against the pin (F1); M3 thread depth (F15). PEEK, anodising and the undercut are rightly listed as UNCONFIRMED |
| Brief 4.3 | No interference; assembly sweeps; tool access for every screw | **Missed** | Pin in slot (F1); the nut spanner cannot reach (F2); the frame band does not grip (F10) |
| Brief 4.6 | Assembly guide, first-power-on list, not-verified list | Partly | Steps and a not-verified list exist; no cook's procedure; pictures wait for the CAD |
| Brief 5 | No model names; SI; pan sizes in inches; plain words; unconfirmed marked | Met | - |
| Brief 7.2 | Frame takes packs 10 to 12 mm deep | Met, with a cost not stated | A 12 mm pack cuts the clean plenum entry from 15.0 to 10.9 cm² (B12) |
| Brief 7.2, 10.1 | Food room 30 mm under the dish may not shrink | Met at nominal; **departed, stated** for real glass | Decision 2; 27.3 to 28.9 worst; with every dome the arrival check accepts: 28.5 with the document's shim rule (which overloads the rim, F5), 27.9 with my safe rule (B6) |
| Brief 7.3 | Carbon 20 mm | Met | - |
| Brief 7.8 | Seat plane and food room kept; the dome's edge or the ring pays for the stack | Met | The square-edge analysis is right and well found |
| Brief 7.10 | P1 does not show dishwasher life | Knowingly, but **the founder is not told** "hand wash only" | F11 |
| Brief 8 | Mass 1,300 g or less | **Departed, stated** (decision 1) | Whole lid with the upper lid's 243 g: 1,424 / 1,458 / 1,596 / 1,630 g (3.0 / 3.2 / 4.0 / 4.2 mm glass; B11), not the 1,390 to 1,560 g of the document |
| Brief 8 | Basket machined 6061, walls 1.0 to 1.2, clear anodised, 1.5 mm milled slots, 12.7 cm² or more, mesh sleeve and retainer | Met | 12.89 cm² [DN] |
| Brief 8 | Rim: 1.0 mm seat ring, 2 mm silicone, 1.0 mm bands and ring; report its mass | **Departed, stated** (decision 5); mass reported | Machined ring with an 8.5 mm wall, 2.0 mm top ring; 328 g |
| Brief 8.8, 10.5.3 | Nozzle preload from a bought spring element | Met | Silicone tube pads |
| Brief 8.9 | Taped-shut hole ring in the dome | **Departed, stated** (decision 6) | Right: holes must exist before tempering and start cracks [R4] |
| Brief 8.12 | Food under P1 is not eaten; the guide says so first | Not restated in this document | Section 8 (materials) should cite it |
| Brief 8, every job | The look: V2 language, clear dome, slim rim, pristine | **Departed, not stated** | See 5.4 |
| Brief 9.3 | Simple assembly; every step checked in the model | Partly | Two steps cannot be done as written (F1, F2); no model yet |
| Brief 9.4 | A cheaper alternative for each expensive part | Partly | Rim (sheet stack), nozzle ring (POM), basket ([DN]): yes. Hub, nut and cap (about $300 to $600 for the three, est.): none considered |
| Brief 9.5 | Nothing "to be designed" | Partly | Nut key, stand, cook's procedure, the S2 rule's low end, the gauge's use |
| Brief 10.1 | Head top 133.0 or lower (target 128); dome and rim 73.0; dome shape, hole plane and food room not used to save height | Met | Tallest accepted glass with any shim: 130.7 with a head built to z 55.0 (B6) |
| Brief 10.4 | Nozzle set by the cap's ribs | **Departed, stated** (decision 3) | Ribs on a separate floating ring |
| Brief 10.4 | Goes: PC dome, flange, clamp ring, 99 mm hole, printed thread | Met | - |
| Brief 10.5.2 | Tempered glass, 3.0 mm, R 172, hole 92, lid factory, our drawing | Met; 3.0 to 4.2 accepted (stated) | Accept 2.8 too (B7) |
| Brief 10.5.3 | Machined anodised 6061 hub, nut (fine thread, 92 hole), cap, frame, chimney | Met | - |
| Brief 10.5.4 | Never on a high gas flame; first page of the guide | Met in section 8 | The guide is still to be written |
| Brief 10.5.5 | Gas filter: glass-fibre media, silicone sealant | Met | - |
| Brief 10.5.7, 10.7 | Intake-air temperature in the fresh-air path, on M-E03 | **Departed, not stated** | The document proposes a bought bead BP-04 clipped to the deck (F24) |
| Brief 10.7 | Gas tests without a lithium cell | Keep | It is what makes glass breakage on gas survivable (F12) |
| Lead decisions 12.5 item 7 | Mesh sleeve fixed in the basket (a loose flame trap can be left out and the interlock cannot tell); lower edge a solid band, no open mesh within 1.0 mm of the dish floor (oil climbs open mesh about 30 mm) | **Missed** | P1 takes [DN] 2.3 unchanged: sleeve laid "from the dish floor", retainer "levered out with a pick for cleaning" (F7) |
| Lead decisions 12.4 item 9 | Lift level or tip away from the food: user instruction | **Missed** | No user instructions |
| Lead decisions 12.4 items 10, 11 | Ribs the only hard stop on the glass; G10 joint land 2.0, gap under 0.5 | Met | Ring ribs; land 2.0, gap 0.05 |
| Founder (lead decisions, section 9) | Food above the rim must not hit the basket; seal 10 to 12.5 in; washable parts come off the centre module (and go in the dishwasher) | Food room met at nominal. Seal met within 5.2. Off without tools: basket and cartridge yes; **the mesh retainer needs a pick**. Dishwasher: not for P1 (brief 7.10) | - |
| This task | Nothing can be assembled the wrong way round | **Missed** for the silent faults of 2.2 | F6 |

### 5.2 Does the rim seal pans of 10 to 12.5 in?

Silicone S1 covers r 124.2 to 163.3 at the seat plane; the two aluminium lips (r 123.0 to 124.2 and 163.3 to 164.5) stop 1.0 mm above it; the band the lead ruled free of hard parts is r 125 to 162 (B16).

- **Thin rolled rims (stainless, aluminium), 10 to 12.5 in:** the whole rim top lies on S1. Right.
- **Cast iron 10 in (rim about 5 mm wide, r 122 to 127):** seals on S1 from r 124.2 to 127 (2.8 mm). The inner lip passes 1.0 mm over the inner part of the rim. Enough.
- **The 1.0 mm under the lips is enough:** the lid's weight on a rim is about 0.015 N per mm; it presses 2 mm silicone by about 0.01 mm (est.); a hand pressing down 50 N adds a few hundredths. Hot, silicone grows about 0.09 mm. Only a pan rim that is warped or a lid set off-centre by more than about 3 mm on a 10 in pan brings a lip down to the rim.
- **Too small a pan:** a 24 cm (9.4 in) pan, sold in many kitchens as a "10 in", has its rim at r 117 to 120, inside the ring's opening (r 123): the lid drops in until the glass rests on the pan rim, and the basket's dish falls toward the food. The guide must give a number: **outer rim diameter 250 to 318 mm** (measure it).
- **Pouring spouts:** a spout dips 1 to 3 mm below the rim; 2 mm silicone under a 14 N lid does not follow it. Two small leaks; on gas, flue gas at 200 to 300 C seeps in there (est.). Say so; test on a pan without spouts first.
- **Handles and rivets:** rivets sit on the pan wall below the rim: nothing reaches them. But the brim reaches 38 mm beyond a 10 in rim (6 mm beyond a 12.5 in rim). A handle that rises steeply from the wall can stand above the rim plane within those 38 mm and carry the brim: the lid then tilts and opens on the far side. The founder should check each 10 in pan: lay a straight edge across the rim over the handle root.
- **Nothing hard below the seat plane:** met (lips 1.0 above; screws end inside the ring; the glass is 4.75 above).

### 5.3 The basket and the food

Nothing of the basket comes below the dish's underside (z -43.0): 30.0 mm above the seat plane at nominal, 36.35 / 35.35 mm under the flange ([DN] open point, 0.65 mm less than V4 on the food side: stated). With real glass that passes the arrival check, the smallest is 27.9 mm with the safe shim rule of 7.3 (28.5 with the document's rule, which overloads the rim) (B6). The glass itself comes closer to food near the pan wall (26 mm above the seat plane at r 120): that is the dome's shape, which the brief keeps.

### 5.4 The look, honestly

From above: the clear dome, then a matt silver ring 11.4 mm wide (the top ring) with **12 bright stainless screw heads**, a 2 mm line of silicone tube in the gap between the ring and the glass, and outside it a second, lower silver annulus (the brim, 13.5 mm). From the side: a 13.7 mm tall aluminium band with a 1 mm white stripe of silicone under it. In all, about 24 mm of bare machined metal from the glass edge outward, in two levels. It will read as a well-made laboratory fixture, not as the V2's "one slim band". The black hub, nut and cap are inside or hidden by the drum. Cheap improvements that cost no function: black-oxide A2 screws; a tube of the same colour as S1 (or black); bead blast both rings to one even finish. Black anodising of the rings would match the head, but the dye fades above about 200 C on gas, which is why the document chose clear: keep clear.

---

## 6. The interface upward (document section 10) against the upper-lid work as it exists

What exists: `P1_architecture_r2.md` sections 0 to 2 (part list, fits, screws), `P1_r2_checks.py` (its interface table, load path and mass), `P1_r2_figs.py` and `fig/arch_drum.svg`, the arch work log, `pcb/hall_board/DESIGN.md`. Sections 3 onward of the architecture (the drum's detail) are not written yet.

| Item | Lower lid offers | Upper lid as it stands | Match? |
|---|---|---|---|
| Hub top (drum seat) | z 3.7 ±0.2, flat, r 35.45 to 47.0 | `hub_top_z=3.7` | Yes |
| Lugs and hooks | 3 lugs at 90, 205, 330 degrees, r 47.5 to 55.5, z 3.0 to 4.2; asks nylon or stainless hooks, design for 45 N | Nylon hooks, class M (0.6 per side); load path checked at **15 N static with a factor of 4 against PA12 yield at 130 C (about 10 MPa, est.)**, i.e. failure near 60 N | Material yes. Load: the lower lid hanging on the hooks is 11.6 to 13.6 N (1,181 to 1,387 g, 3.0 to 4.2 mm glass). The two documents use different design cases (45 N "3 ×" against 15 N × 4): agree one, with a carrying jerk (2 to 3 g) on a hot lid, and the pull test on arrival that the architecture already names |
| Drum's turn direction | not stated | not stated | **Open, and it matters**: the drum's release turn must be the hub's tightening direction (clockwise seen from above for a right-hand thread on the hub), so that a stiff drum tightens the hub instead of loosening it (F8) |
| Fresh/clean seal on the well rim (V4 "G3") | Land r 35.45 to 36.6 (1.15 wide), z 3.7 | "G3 ring on the guard tube" (3.2 mm silicone sponge). In `P1_r2_figs.py` the guard tube's foot is r 37.1 to 38.6, down to z 4.3 | **Mismatch (as sketched).** A foot at r 37.1 to 38.6 misses the well rim entirely (it ends at r 36.6) and stands over the fresh-air annulus (r 36.6 to 42.0), closing about 28 % of its width at the entry. The fresh air would then have a short path under the sponge, between the ribs, into the clean side round the chimney: a direct leak to the fan that bypasses the dome. V4's G3 lip was r 36.0 to 37.4 on a rim of r 35.2 to 36.5. Agree: foot and sponge over r 35.5 to 37.0 (overlap 1.1 with the rim, 0.4 over the annulus), with a check of the sponge's squeeze (F13) |
| Annulus | r 36.6 to 42.0, 13.01 cm², ribs at 30 + 60k degrees, tops z 3.2 | Under-deck channel and annulus taken from the lid's numbers | Yes, once the guard tube is clear of it |
| Chimney top against the guard | z 8.25 at 3.0 mm glass, 7.14 at 4.0, 6.91 at 4.2 (and 8.46 at 2.8) | Guard z 9.5 to 10.0 | Yes: 1.04 (2.8 mm) to 2.6 mm (4.2 mm) |
| Magnets against the Hall switch | Magnets r 32.75, face z 8.15, at 270 / 30 / 150 degrees; asks the Hall element at r 32.75, z 11.7 or lower | Kept at r 33.25, z 12.2 (`hall_r`, `hall_z`); the board lies in a 0.5 mm pocket on the deck top, and V4's pocket floor was only 0.45 mm above the gap over the guard | **Open.** At z 12.2 the worst case is 7.2 mT against a 4.0 mT maximum operate point (1.8 ×) with 4.2 mm glass hot, 3 × or more with 3.0 to 3.2 mm glass (B8): workable. Lowering it 0.5 mm may break through the pocket floor. If 4.2 mm glass is not ordered, accept 12.2 |
| Guard holes and a loose magnet | - | Guard Ø73.9, Ø4 holes on a 4.8 mm hexagonal pitch | **Mismatch for the fault case**: a Ø3.18 magnet passes a Ø4 hole (F20) |
| Intake-air probe | A bought glass bead BP-04 at r 46, z 7, clipped under the deck, 2 mm or more off the hub; no holes in the lower lid | Brief 10.7 and the architecture: M-E03 is the "Hall-and-intake board", its bead standing down through the deck | **Mismatch in the part, not the place.** Use M-E03's bead (no extra bought probe, no clip); keep the lower lid's advice on the place (3.3 mm above the hub top at z 7; away from the seam's service wires). On gas, shield the bead from the glass below (154 C), or it reads high |
| Drum foot | z 0.30 gives 19.51 cm² (+3 %); 0.14 gives V4's 18.93 | `drum_z0=0.3`, `frit_off=0.0`, 19.51 accepted | Yes (the upper lid has chosen 0.30) |
| Height | The lower lid adds up to 4.1 mm with any allowed glass | `tol_lid=4.1`; head top 127.6 nominal, 133.0 worst | Yes. My S1 route (F5) adds nothing to the worst case (B6) |
| Mass | Uses 210 g for the upper lid | 243 g | Update the lower-lid document: 1,424 to 1,630 g in all |
| "Cartridge locked" signal | - | - | Request: the head blinks the light ring once when the Hall switch closes (F11) |

**Could not check:** the drum's hook detent and turn direction, the guard tube's final section and the G3 sponge's squeeze, the Hall board's final height and the deck's pocket floor, whether the drum is meant to come off for washing, and anything in the architecture's unwritten sections 3 onward.

---

## 7. The founder's papers

### 7.1 The request for quotes, read as the founder and as a sales clerk

**Can it be sent today?** Yes, after these edits (each is a line or two):

1. **Delete or replace question c and note 9 of the drawing.** "We can accept it if the inside height at radius 100 mm is within 5 mm of ours and the slope at the hole edge within 3 degrees" is written as an acceptance. For a spherical mould it allows a dome 7.3 mm lower or 7.0 mm taller at the hole (B10): food room 22.7 mm, or a head at 135 mm, over the 133 limit. A 3 degree slope error leaves a 1.2 mm wedge across the 0.8 mm nut gasket: the nut's lip lands on the glass. What the parts actually take is about ±2 mm of height at the hole and about ±0.5 degree of slope (B10: 1.0 degree already gives a 0.39 mm wedge). Replacement text: "If you have an existing high-dome mould of 28 cm, send its section with the heights at the radii of our table. We will tell you in writing whether we can use it; please do not make samples from it before that."
2. **Add to the text:** "Please number each sample (a small fired mark at the edge is fine) and send us, before shipping, its measured outside diameter, height C, thickness at the hole and hole diameter." (It is in the founder's table, not in the text the factory receives.)
3. **Make dimension C and the table agree:** C is 68.3, the table says 68.2 at r 46 (both are 68.25 rounded two ways). Write 68.25 in both, or 68.3 in both.
4. **The drawing:** the labels "F hole edge ground..." and "D OUTER surface spherical..." print on top of each other; move one. Attach a DXF of the section as well (R4 2.2 asks for it; the author's log lists it as not done).
5. **Thickness:** add "If you can only make 5 mm, please tell us: we cannot use 5 mm." (Meanco's high domes are 5 mm [R4].)

**The clerk's view:** the request is clear, polite and short; the bold points are the right ones (one hole, no band, no other hole, thickness options, edge sketch, written answers). "Edge plane" and "top surface at the hole edge" are clear with the drawing. The prices at 100, 500 and 1,000 pieces make a sample order worth answering.

**"What to do with the answers": rows that are missing** (numbers from my script, est.):

| Answer | What it means | Action |
|---|---|---|
| "Only 5 mm" | Glass 870 g (lid about 1.8 kg); the nut engages 2.9 turns (under the 3-turn rule); the cartridge sits 2.1 mm lower (Hall margin and food room shrink). The rim itself would hold it (tube 32 to 48 %) | Not usable without the lead; ask the next factory |
| "Hole only 95 to 100 mm" | The 0.8 mm band cannot fill a 2.5 to 4 mm gap round the collar | Not usable as drawn; tell the lead (a thicker band or a new collar) |
| "Diameter ±1.5 or ±2" | The rim takes 279 to 283 mm (tube 17 to 46 %, ring 1.0 to 3.1 mm from the glass) | Accept; measure each dome |
| "We form against the inner surface" | Thick domes are 1 mm larger outside; inside the ranges (document 12.3 item 5) | Accept; tell the lead |
| No answer in 2 weeks, or samples later than 6 weeks | The longest lead of P1 | Start R4's insurance routes (6.5) |

### 7.2 The gate: what may be ordered before a factory confirms the dome in writing

**Do NOT order until a factory has confirmed in writing** the mould (outer surface R 172, or a section the lead has accepted), the outside diameter, the hole (92.0 +0.5 / 0), the thickness it will deliver, and the edge section:
- M-D02 seat ring and M-D05 top ring (gland set by the diameter, edge type and slope);
- M-H01 hub and M-H02 nut (cones to the outer and inner sphere, collar to the hole, thread engagement by thickness);
- M-C01 cap and M-C02 / M-C02b nozzle rings (rib tops on the inner sphere; pad travel);
- M-X03 templates (S2, G1, G2 follow the ring and the hub), M-X06 spanners (redesign first, F2), M-X07 dome gauge (R 172 profile).

**And not before F1, F3, F5, F9, F10 and F15 are corrected on the drawings**, whatever the glass says.

**May go ahead now** (they do not depend on the glass): M-K01 basket and M-K02 retainer (after the mesh decision, F7), M-C04 frame (after the band fix, F10), M-X01 cutting guide, M-X02 pleating press, M-X04 coring jig; every bought part (silicone sheets, tubes and cord, pins, magnets, screws, RTV108, DOWSIL 748, retaining compound, media, carbon), after the founder has opened each listing. The architecture's gate G3 ("dome quote and sample accepted") holds the whole JLC order until the samples arrive; for the lower lid a written confirmation of the shape is enough to release the hub, nut, cap and rings, and the samples then only choose the shim per dome. That saves 3 to 6 weeks, at the risk of one set of rings if the delivered glass is outside its own written tolerance.

### 7.3 The arrival check of the glass and the choice of the shim

- **A student can do it** with calipers, a steel rule, feeler gauges and the dome gauge, once these are added: polarising filters (or a phone screen and polarised sunglasses), a flat reference surface, and the outside diameter (steel rule across two diameters, ±0.5; it is not in the table now). Subtract the rule's thickness from the height reading; measure at three places.
- **Thickness band:** 2.8 to 4.2, not 3.0 to 4.2 (B7).
- **The shim rule works in its middle and fails at its ends.** With S2 at 3.2 mm, thick or wide glass sits 1.6 mm higher in the gland: tube squeeze up to 57 % (limit about 55 %), the top ring 0.28 mm from the glass (the author's own minimum is 0.4), and the tube bearing on the glass's corner instead of its face (B6). Keep S2 at 1.6 (2.4 at most) and take the shim under the seat ring: **S1 from 3.0 mm sheet instead of 2.0 when the food-room change is below 0** (RS PRO makes the same sheet 3 mm thick [R2]; +42 g). The gland then never changes: squeeze 18 to 44 %, ring 1.14 mm or more from the glass (B6). S2 2.4 may be added on top only when the change is below −1.0 and the glass is 3.4 mm or thinner and 281.5 mm or narrower (the gland stays inside its limits, B6). Food room is then 27.9 mm or more for every dome the arrival check accepts (the document's rule reaches 28.5 only by squeezing the tube past its range). The S1 is bonded after the dome is measured, so the order of work allows it.
- **The low end:** when the change is below −2.0 no allowed shim brings the food room to 28 mm; the rule must say "use this dome for tests on a deep pan only, or keep it as a spare" (the document says so in section 5 but not in the table of 11.1).
- Even without any shim, a thick, small and low dome (4.2 mm, Ø280, 2 mm low, wavy edge) puts the tube's contact 0.69 mm above the glass's corner, under the author's 1.0 limit (the author's script tests only nominal-height spheres). Harmless with a soft tube on a ground arris, but the check should include low moulds.

---

## 8. Findings, most severe first

Each: what is wrong, the evidence, the fix the author can apply. "B" numbers refer to my script.

**F1. Blocker. The ear pins do not fit the bayonet slots.** Pins Ø2.0 with their axis at z -9.6 span z -10.6 to -8.6; the horizontal legs of the L-slots are z -10.6 to -9.0 (1.6 high, cut by a "Ø6 × 1.6" keyseat cutter), and the entry legs end at z -9.0. The pin is 0.4 mm taller than the slot; the "0.3 axial play" of document 2.1 and 7.2 does not exist. The author's script checks only the radial engagement (B1). *Fix (preferred):* pins Ø1.5 m6 (ISO 2338, A2), holes Ø1.5 H7, pin axis z -9.85, horizontal and entry legs z -10.6 to -8.8 (1.8 high, 0.3 play), keyseat cutter 1.8 wide; 0.8 mm of ring stays above the slot; shear in the pin 3.4 MPa at the 18 N maximum. *Or:* keep Ø2.0 and cut the slot z -10.6 to -8.3 (2.3 high), leaving only 0.3 mm of ring above it (too thin to recommend). Add an axial pin-in-slot check to the script.

**F2. Major. The nut spanner cannot reach the nut.** M-X06 is a flat 140 × 140 plate with a 130 mm handle; on the nut it must sit at the posts' height inside the dome (posts z -9.4 to -14.8). With its top face at z -12, the glass's inner surface comes down to it at r 70 (B3): the plate's corners (r 99) and its handle would be inside the glass. Step 7 cannot be done as written. *Fix:* a nut key that fits under the glass: a disc of Ø124 or less with the six Ø3.3 holes, a centre opening for the bayonet ring, and its lever below the glass (for example a printed MJF cup with a hexagon at its bottom for a spanner, or a disc with a bent-down tab and a T-bar). Or the simplest: the founder holds two posts with a screwdriver across them while the hub spanner turns the hub from above (state the torque, F8). Re-check tool access for every fastener (brief 4.3).

**F3. Major. Magnet pockets leave a 0.125 mm wall.** Pocket Ø3.25 centred at r 32.75 in a boss that reaches inward only to r 31.0: inner wall 0.125 mm against JLCCNC's 0.8 mm minimum; it breaks through or is refused (B2). *Fix:* extend the three bosses inward to r 30.0 (wall 1.125); the carbon face loses 0.15 cm² (0.4 %).

**F4. Major. The glass request and drawing accept a dome that does not fit.** Question c and drawing note 9 accept "inside height at r 100 within 5 mm, slope at the hole within 3 degrees". For a spherical mould that is −7.3 / +7.0 mm at the hole (food room 22.7 mm, or a head at 135 mm), and 3 degrees of slope puts a 1.2 mm wedge across the 0.8 mm nut gasket: metal on glass (B10). *Fix:* replace by "send its section; we confirm in writing before any samples are made", and if a numeric rule is wanted: heights within ±1.5 mm at every radius of the table and slope at the hole within ±0.5 degree. Add the first-article measurements to the text (7.1).

**F5. Major. The seat-gasket shim rule overloads the rim on thick or wide glass.** S2 at 3.2 mm lifts the glass 1.6 mm in the gland: with domes the arrival check accepts, tube squeeze up to 56.8 % (limit about 55 %), top ring 0.28 mm from the glass (the author's minimum 0.4; step 5's band 1.2), tube contact 0.24 mm below the glass corner (B6). *Fix:* take the food-room shim under the seat ring: S1 from 3.0 mm sheet when the change is below 0; S2 2.4 on top only for glass 3.4 mm or thinner and 281.5 mm or narrower when the change is below −1.0; S2 3.2 deleted. Gland unchanged (18 to 44 %, 1.14 mm); food room 27.9 mm or more; height unchanged in the worst case. Step 5's ring-to-glass band becomes 1.0 to 3.1.

**F6. Major. Silent misassembly that changes the air path or removes the flame and grease traps** (section 2.2): nozzle ring left off (nozzle about 5.9 mm) or upside down (a slit of about 1 mm), pads missing (nozzle about 3.2 mm or uneven), frame with pack left out, basket left out, mesh or retainer left out, one ear pin lost; and for the founder, the centring band G6 forgotten (aluminium 1.0 mm from the glass hole edge). None is keyed or sensed. *Fix:* (1) the cook removes only the basket; the nozzle ring, pads, frame and carbon are the founder's, and the pads are bonded into their pockets with RTV108; (2) the two looks before every cook, written; (3) three engraved marks on the nut lip and the cap flange, seen through the glass; (4) the light ring blinks when the cartridge sensor closes (request to the upper lid); (5) bond G6 to the collar with a dot of RTV in step 6 and tick it on a checklist; (6) an upside-down ring is then the founder's case only, and the step-14 go / no-go check catches it (a 1.8 mm pin will not enter a 1 mm slit); the look from above catches it too (no ribs on the glass). A geometric key is possible but not needed if the cook never takes the ring off.

**F7. Major. Lead decision 12.5 item 7 is missed: the flame-trap mesh is removable and reaches the dish floor.** The ruling: the sleeve stays fixed in the basket (a loose flame trap can be left out and the interlock cannot tell), and its lower edge is a solid band with no open mesh within 1.0 mm of the dish floor (cooking oil climbs open 40-mesh about 30 mm and would bypass the slots' 1.0 mm margin). P1 takes [DN] 2.3 unchanged: the sleeve is laid "from the dish floor", the retainer "levered out with a pick for cleaning". *Fix:* in step 13, bond the sleeve's lower edge and top edge to the basket with a continuous bead of RTV108 (food grade, 204 C), which also closes the open mesh near the dish floor; the cook washes basket and mesh together with a brush; no pick needed.

**F8. Major. A stuck cartridge unscrews the hub nut; the drum's direction is not set.** Unlocking the cartridge turns the nut its loosening way. Holding torque of the nut about 7.9 N m at the 230 N clamp, about 1.7 N m after heat cycles have set the silicone (est.); a cook twisting a greasy, stuck cartridge through a Ø149 basket can apply 3 to 10 N m (B9). After 4.3 turns the hub, drum and head are held by nothing. *Fix:* reverse the bayonet's hand (enter at 65 / 185 / 305 degrees, lock at 45 / 165 / 285, turn clockwise seen from above to lock), so that releasing a stuck cartridge tightens the nut; end the lock at the detent, with the end wall 2 degrees beyond it, so that normal locking does not push on the end wall. Ask the upper lid for a drum release turn that tightens the hub (clockwise seen from above). Write: re-tighten the nut after the first three heat cycles; check before each cook that the drum does not turn on the glass; never force a stuck cartridge (warm it and soak the basket end).

**F9. Major. The ear pins' protrusion is not controlled, and they snag the carbon.** A Ø2 × 3 pin in a 1.5 mm wall pressed with pliers stops wherever the pliers stop: the drawing wants 1.1 proud outside and 0.4 inside; pressed flush inside it stands 1.5 proud and hits the slot bottom by 0.15 mm (B1). The 0.4 mm inside scrapes the carbon's wrap (0.45 mm interference). Ø2 × 3 may also not be a standard ISO 2338 length (the standard range for Ø2 starts at about 6 mm, recalled; UNCONFIRMED). The step-8 check does not measure the protrusion. *Fix:* pin length = wall + protrusion (with F1: Ø1.5 × 2.6, a made-to-length precision pin, UNCONFIRMED stock), pressed until flush with the bore (the inner jaw of the pliers on the bore stops it): self-setting, and the carbon then holds the pins in. Check by trial-fitting the bare cap into the nut before the dome is assembled.

**F10. Major. The frame band does not grip, and cannot be cut from the sheet.** G7 (0.8 mm) lies in a 0.2 mm deep groove on the frame: from the groove bottom (r 70.1) to the skirt bore (r 71.0) is 0.9 mm, so the band has 0.1 mm of clearance, not 0.1 mm of squeeze (the author's script, `frame.band_squeeze`, leaves out the groove). The frame is then held only by the basket, falls out when the cook pulls the basket off, and the band does not seal the frame to the skirt. G7 is 441 mm long; BP-45 is 305 × 305 (diagonal 431) (B17). *Fix:* groove 0.1 deep and frame wall outside r 70.4 (band squeezed 0.1, 12 %), or a 1.0 to 1.1 mm band; buy BP-45 as 500 × 500 or cut G7 in two pieces butted at the comb bars.

**F11. Major. The cook's side is not written.** No procedure to take out, wash and refit the cartridge and basket; no turn direction or push; nothing that shows "locked"; no stand to hold the lid upside down (on its back it rests 1.2 to 1.4 kg on the grip head's button and light ring); no "hand wash only" (anodised aluminium in a dishwasher loses its film and dye; brief 7.10 knows P1 is not dishwasher-proof but the founder is not told); no "lift level" (lead 12.4 item 9). *Fix:* the cook's page of 2.1 and 4.2 in the guide; a stand (a bowl 20 to 26 cm across with a towel, or a printed ring) in the tool list; the marks and the light-ring signal of F6.

**F12. Major. If the glass breaks, the centre unit with the battery falls into the pan.** Tempered glass dices completely; the rim ring stays on the pan; hub, nut, cartridge, basket, drum and head with the pack (about 566 g, largest Ø149) fall through the ring's Ø246 opening, the head ending some 55 to 85 mm above a 230 C pan floor, inside the pan wall (B13, est.). Document R-14 names the drop but not the battery. *Fix:* keep the dummy cell for every gas test (brief 10.7); on induction, attended tests with a fire blanket; the written action of 4.2 item 8.

**F13. Major (interface, as sketched). The drum's seal misses the well rim.** The upper lid's sketch puts the guard tube's foot (with the G3 sponge) at r 37.1 to 38.6, z 4.3; the well rim is r 35.45 to 36.6 (1.15 wide). The seal would stand on the fresh-air annulus instead of the rim, closing about 28 % of its width and opening a direct path from the fresh air to the fan round the chimney. *Fix:* agree with the upper lid: foot and sponge over r 35.5 to 37.0, sponge squeeze stated, and a leak check in the first smoke test.

**F14. Major. The rim is bare metal and very hot; no instruction says so.** Seat ring, brim, top ring and screw heads out to Ø329: about 80 to 115 C on induction and 160 to 245 C on gas (est.); bare metal burns in about 1 s above about 65 C (EN ISO 13732-1, recalled). *Fix:* the instructions of 4.2 (lift by the head only; gloves on gas; wait 10 to 15 minutes; set down on a trivet), on the first page of the guide.

**F15. Minor. Rim screws can bottom before the ring closes; countersinks too small.** M3 × 10 countersunk (head height included) in a 2.0 mm ring reaches 7.55 to 8.39 mm into a boss with 8.0 mm of full thread (length tolerance ±0.29; head 0.16 proud in a Ø6.4 countersink, 0.10 deep in a flush one) (B4). A Ø2.5 drill 9.0 deep with its point also nearly breaks through the 0.68 mm left. *Fix:* drill and tap the 12 holes right through the web (S1 covers them from below; the thread is then full to the bottom); countersink Ø6.9 (ISO 10642 M3 head up to 6.72, recalled) so the heads sit flush.

**F16. Minor. The S1 bond as written will not work well.** 3 g of RTV108 is a 0.08 mm film over 353 cm² (B5): it cannot be spread before it skins; 24 h is short for a film covered by 2 mm of silicone; no degreaser or primer is listed; S1's template equals the recess (zero clearance against a ±0.3 to 0.5 knife). *Fix:* 8 to 10 g as three concentric beads (r about 130, 144, 158) pressed flat under the board, or spread with a notched spatula; isopropyl alcohol on both faces; 72 h before heat; a peel test on an offcut bonded at the same time; template ring A 0.3 mm smaller on each edge (r 124.5 to 163.0, still covering the pan band r 125 to 162).

**F17. Minor. The arrival check rejects good glass and leaves gaps.** Thickness 3.0 to 4.2 rejects 2.8 to 2.99 mm glass that fits (B7); the outside diameter is not measured; the rule's thickness must be subtracted from the height reading; polarisers and a flat reference surface are not listed; the dome gauge's use is not described; the nozzle-ring rib check by "a rule across two ribs" does not measure the rib height (the chord passes inside the lip). *Fix:* as 1.1 and 7.3.

**F18. Minor. Tools, materials and checks missing from section 11.** Not listed: stand or blocks, A2 cutting mat, board and 2 to 5 kg weight, isopropyl alcohol, nitrile and cotton gloves, gauge pins 1.4 / 1.6 / 1.8 / 2.0 / 2.2 (drill shanks), polarising filters, tin snips and the mesh pattern, a pick, a luggage scale, a sealant syringe, the kitchen oven for baking. Not measurable as written: step 7 "collar 2.1 below the flange", step 14 "ring top within 0.8 of the cone" and "posts: 0.5 feeler passes". *Fix:* add them; replace the step-14 checks by the go / no-go pins and the look from above.

**F19. Minor. The basket's keys barely engage.** Keys reach r 73.55; the basket's bore is r 73.65: they engage only where the detent bead (inner r 73.25, z -24.2 to -23.2) overlaps them, about 0.3 mm radially over 0.8 mm of height. Torque still passes through the cord's friction (about 6 N m, est.), but the keys hardly hold the alignment the notches are for. *Fix:* keys to r 74.2 (into the notches through the wall).

**F20. Minor. A loose magnet can reach the motor.** The compound (180 C) runs at its limit on the clean side on gas (up to 172 C, assumed); a loose Ø3.18 magnet passes the guard's Ø4 holes and is pulled toward the motor's bell about 6 mm above (est.). *Fix:* polyimide tape over the three pockets after bonding (BP-26), or stake each pocket rim; ask the upper lid for guard holes of 2.5 mm or less over r 31 to 35.

**F21. Minor. A 12 mm pack has a flow cost not stated.** The frame takes 10 to 12 mm packs (brief 7.2), but a 12 mm pack stands 2 mm higher and cuts the clean plenum entry at the carbon from 15.0 to 10.9 cm², 28 % (B12). *Fix:* state it; prefer 10 mm packs; checker A to judge the pressure.

**F22. Minor. Mass and the savings list.** The whole lid is 1,424 / 1,458 / 1,596 / 1,630 g with the upper lid's 243 g (B11), not 1,390 to 1,560 g. Of the proposed savings: (1) a 1.5 mm top ring sags 0.26 mm between screws, against the document's own 0.15 mm limit (sag grows with 1/t³); (2) cutting the brim to r 163.0 removes the outer lip that protects and hides S1's edge; (4) a 1.5 mm S1 is against ruling 8 and halves the lips' clearance. Only (3) and (5) cost nothing. *Fix:* update the figures and the list.

**F23. Minor. The intake-air probe is a different part from the brief's.** The document proposes a bought bead BP-04 clipped under the deck; brief 10.7 and the architecture put the bead on M-E03. *Fix:* use M-E03's bead at the place the document proposes; drop BP-04 from the lower lid.

**F24. Minor. Carbon wrap and pack depend on hand work.** The wrap G8 squeezes 0.05 mm on a nominal Ø66 plug; a hand-cored plug (±0.3 to 0.5, est.) is either loose (falls out) or will not go in; G8 cut 208 leaves a 1.9 mm butt gap. *Fix:* measure the cored plug, choose 0.8 or 1.6 mm wrap to suit, cut 210.

**F25. Minor. Editorial and script.** The seven decisions are in 12.2, but the text points to "section 11" four times (plain words, 2.1, 5, 9). The check script still carries notes from an earlier version ("3 screws" in the small parts, "screw heads stop the ring 0.9 above nominal"). Section 8 relies on the 130 C exhaust stop of brief 10.5; 10.7 now stops the fan at 115 C on the hat (about 100 C of exhaust), which helps the magnets and the compound. The arris check in the script covers only nominal-height spheres (0.69 mm with a low mould, B6). The drawing's labels F and D overlap. *Fix:* correct the references, notes and labels; add low moulds to the arris check.

---

## 9. Checked and right

- **The author's script** runs and passes; the numbers I re-derived agree: glass mass (a spherical-zone check gives about 533 g at 3.0 mm against 529), edge points and the square-edge argument, nozzle area 9.13 cm², annulus 13.01 cm², thread wall 0.88 mm and engagement 4.3 / 3.4 turns, tube squeeze 19 to 44 % on the standard gasket (I get 18 to 44 % including 2.8 mm glass and low moulds), float ±0.79 worst / ±0.29 root-sum-square against ±0.85, the S2 formula (H − 68.25) − 1.05 (t − 3.0) (derived independently).
- **Height:** no dome the arrival check accepts, with any shim of either rule, puts a head built to z 55.0 above 130.7 mm (B6). The lower lid's 4.1 mm allowance to the upper lid holds.
- **Clamping the glass at the hub cannot crack it with the listed spanner:** about 2 MPa of bending at the 4 N m the document intends, about 19 MPa at an abusive 39 N m (upper bound, est.), against 69 MPa or more of tempering; no metal touches the glass as long as G1, G2 and the band are in (B9).
- **The cartridge sensor:** it reads "locked" only within about 6 to 8 degrees of the lock (3.0 mm glass) and down to 7.2 mT at the lock with 4.2 mm glass hot (1.8 times the 4.0 mT maximum operate point); 0.4 mT when unlocked (B8). The pins are already held by the slot from 13.4 degrees before the lock, so a "locked" reading always means a held cartridge. The switch is omnipolar: magnet polarity does not matter.
- **Symmetry and keys:** cartridge and basket are three-fold symmetric (120 degrees round is the same as right); 60 degrees round, neither goes in; the frame cannot go in upside down (flange Ø146 against bore Ø142).
- **Thinner glass:** 2.8 mm glass leaves every clearance positive (B7).
- **The rim:** edge lips 1.0 mm above the seat plane are enough (the lid presses S1 about 0.01 mm); nothing hard comes below the seat plane; a 10 in cast-iron rim still seals on 2.8 mm of S1; the glass rests on its lowest corner whatever the factory's edge type; the rim takes 279 to 283 mm of outside diameter (tube 17 to 46 %), so a factory's ±1.5 to 2 mm is usable.
- **Thermal growth:** the PEEK ring loosens on its land when hot (no binding); the aluminium collar closes only 0.07 mm of its 1.0 mm gap to the glass at 100 K; the gland opens on gas but still squeezes 12 % or more (author's check).
- **Gas rules for the dome and filter** follow the brief (tempered glass, glass-fibre media and DOWSIL 748, never on a high flame).
- **No holes in the glass** (decision 6) is right [R4].

---

## 10. Opinion on the lead's seven provisional rulings

1. **Mass: agree,** a glass and aluminium P1 cannot meet 1,300 g. Use the current figures: 1,424 / 1,458 / 1,596 / 1,630 g with 3.0 / 3.2 / 4.0 / 4.2 mm glass. Ask for 3.0 or 3.2 mm first. Of the savings listed only the cap's wall (3) and thinner glass (5) cost nothing: the 1.5 mm top ring breaks the document's own sag limit (0.26 against 0.15 mm), cutting the brim removes the lip that protects S1's edge, and 1.5 mm pan silicone is against ruling 8 (F22). The heavier lid also loads the drum's nylon hooks on a hot lid: agree one load case with the upper lid (section 6).
2. **Glass drawing 68.3 ±2.0, head at the 128 target, shim per measured dome: agree with the first two, change the third.** A 3.2 mm seat gasket overloads the rim on thick or wide glass (57 % squeeze, top ring 0.28 mm from the glass). Take the shim under the seat ring (S1 from 3 mm sheet), keep S2 at 1.6 (2.4 only on thin, narrow glass) (F5). Also accept 2.8 mm glass and fix option B in the request (F4).
3. **Cartridge on the nut and a floating nozzle ring: the idea is sound** (the float, the springs' travel and the sensor check out), **but not as drawn:** the pins do not fit the slots (F1), the pins' protrusion is not set (F9), the magnet pockets break through (F3), a stuck cartridge unscrews the nut (F8), and the loose ring and pads make silent faults (F6). Accept after these are fixed and the script checks the pin in its slot.
4. **PEEK ring, one acetal ring as the induction spare: agree.** Mark the acetal ring (black) and write "never on gas"; on a medium flame it sits at 131 to 138 C against its 100 to 110 C rating. If JLCCNC has no PEEK, a turned PEEK ring from another shop is a simple part.
5. **Machined seat ring, not the sheet stack: agree.** A 1.0 mm web over Ø329 is at JLCCNC's metal minimum (0.8); accept 1.2 mm if they ask (+25 g; the food room and height are not affected because the web is not in the stack under the glass: the 1.2 mm land is). Put 6061-T651 (stress-relieved plate) and "flat within 0.5 after anodising" on the drawing, tap the screw holes through (F15), and widen the countersinks.
6. **No holes in the glass: agree.** Holes must exist before tempering and are where cracks start [R4]; sensors are taped on.
7. **Drum side to be settled with the upper lid: agree, but before the hub is ordered,** because three items cross the joint: the drum's seal over the well rim (the sketch misses it, F13), the drum's turn direction (it must tighten the hub, F8), and the guard's 4 mm holes against a loose magnet (F20). The Hall height can stay at z 12.2 if 4.2 mm glass is not ordered; the intake bead belongs on M-E03 (F23).

---

## 11. What I could not check

- **No CAD exists** for the lower lid: every interference, sweep and tool access here is from the document's dimensions and my script, not from solids.
- **The upper lid is half written** (architecture r2 sections 0 to 2): the drum's hooks and their detent and turn direction, the guard tube and G3 seal, the Hall board's final height and pocket floor, whether the drum comes off for washing.
- **Temperatures inside the dome on gas:** `gas_interior.md` and `P1_gas_thermal.md` do not exist yet; the document's assumed values are used.
- **The rim's temperature** on induction (80 to 115 C, [R1] est.) and on gas (160 to 245 C, document est.): not modelled for a bare aluminium ring.
- **Contact burn thresholds** are recalled from EN ISO 13732-1, not read.
- **Standards recalled, not read:** ISO 10642 head sizes, ISO 2338 pin lengths, EN 572 thickness tolerance, js15 length tolerance.
- **JLCCNC:** PEEK stock, anodising and bead blasting, the keyseat undercut, the 1.0 mm web over Ø329, threads in anodised parts, made-to-length pins elsewhere.
- **Bought silicone parts** (BP-43 to BP-46): no listing checked; their hardness and the forces of the tube (370 N), pads (10 N) and cord (35 N) are estimates (±50 %).
- **RTV108's bond** to anodised aluminium and to the silicone sheet, and its cure time under a 2 mm sheet.
- **The gasket stiffness behind the quarter-turn figures** (shape-factor model, est.); the founder's real feel will decide.
- **Drop and breakage behaviour** (no impact analysis); the magnet's pull toward the motor (order-of-magnitude estimate).
- **The founder's own pans** (rim widths, spouts, handles).

---

## 12. Files

| File | What |
|---|---|
| `proto/docs/review/P1_r2_lid_check_B.md` | This report |
| `proto/docs/review/P1_r2_lid_check_B_calcs.py` | My numbers (B1 to B17); reuses the author's glass geometry |
| `proto/docs/review/P1_r2_lid_check_B_WORKLOG.md` | Work log of this check |
