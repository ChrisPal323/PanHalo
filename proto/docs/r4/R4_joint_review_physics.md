# R4 joint: lens review, strength, physics and tolerances

Independent audit of the numbers in `R4_joint.md` (the twist-lock, the fresh-air inlet, the drum's screw columns), before
anything is modelled. Written 30 November 2026. The general review is `R4_joint_review_hands.md`; this one goes deep on
the engineering numbers only. Model modules were not changed.

- **What was reviewed:** the text of `R4_joint.md` as read at 19:02 (commit 956c2c3: blocks 26 / 20 degrees, stop webs 5
  degrees, ring beam from r 57.3) and the parameter block `joint/r4_joint_params.py` as committed at 19:15 (683511f: the
  author has since narrowed the blocks to **22 / 16 degrees**, made the stop web an 8 degree block from z 5.3 up, moved the
  ring beam to r 56.6 and added a lead shelf; the text does not say so yet). The solids below were built from the 19:15
  parameters; strength rows are given for the narrowest lug (16 degrees) and agree with the text's rows at 20 degrees.
- **How:** two scripts of my own in `review/joint_physics/`. `jp_calc.py` recomputes every number by hand formulas
  (written out in the script) from the parameter block, `params.py` and `fits.ALPHA`, without using `joint/r4_joint_calc.py`.
  `jp_geom.py` builds the r4 hub and lower drum with the definition's own mock builders (so that the definition is
  checked as written) and measures on the solids: seat and stop contact, the drum's free sideways travel (24 directions,
  least-distance bisection), the hot fits (drum scaled by the PA12-over-aluminium growth), the column stubs against the
  seam entry, the deck round the plunger. Outputs: `jp_calc.out`, `jp_geom.out` (and `.json`). `jp_seat_probe.py` was
  used to explain one measurement (OCC booleans on touching faces are unreliable; contact areas were confirmed with a 1
  degree overlap and by hand).
- **Material data used (est. unless a source is named):** PA12 MJF: E 1,700 MPa at 23 C (R1), 300 MPa short-time at
  110 to 130 C, creep modulus 120 MPa at 1,000 h hot (80 MPa as a pessimistic case); tensile about 48 MPa at 23 C, about
  half at 110 to 130 C; brief 10.15 limits 12 MPa in a shock and 3 MPa for long (shear 0.58 of those). Expansion PA12
  100e-6 /K, 6061 23e-6 /K (`fits.ALPHA`); 20 to 110 C. 6061-T6 215 MPa at 130 C. 18-8 screw proof 450 MPa. RTV108 cured
  Shore A 25, E about 0.9 MPa (Gent's relation). Friction as in the definition (est.). Plunger 4.0 N at first touch,
  10.2 N flush, 0.8 mm travel: UNCONFIRMED (lead's note A2: design with 4 to 10 N).
- **Two settings examined:** "flush" (the definition's nominal) and **"rigid"** (the lead's answer to Q1/Q2: the plunger's
  steel body turned in until it touches the hub, then backed off 1/8 turn = 0.0875 mm). In the rigid setting the ball is
  pushed in 0.71 mm on the track (0.09 mm of travel left) and the force no longer depends on the printed step.

## 0. In plain words

- **Lifting by the head is safe with a large margin.** Every section from the drum's feet to the glass is at 0.3 to
  4.4 MPa against 12 (nylon) or 215 (aluminium). The definition's strength rows check out.
- **But the drum is not held sideways.** Nothing locates the drum across the hub except friction and the detent balls
  until a gap of 0.3 to 0.5 mm closes (measured on the solids; more with bad prints or hot). With a greasy seat it starts to
  slide at about 6 N at the seat; carried tilted by its head, the lower lid's own weight gives that. That is the
  "clunk" the lead wants gone, and it is bigger than the tilt the definition discusses.
- **The "rigid" down-stop cannot be set or kept as written.** The plunger cannot be turned with the upper lid assembled,
  and the 1.3 mm thick deck that carries it creeps: the 0.09 mm play grows to about 0.35 mm after a long hot life (est.).
- **Hot, the plunger boss rubs the hub's post.** The nylon drum grows 0.35 mm more than the hub at the boss; the 0.50 mm
  gap closes to 0.15, and to -0.20 (a jam) with a bad print.
- **The detent does not pull the drum against its stop when dry.** The stop and the pocket are 0.15 mm apart; the ball's
  slope there (4.9 degrees) is less than its friction angle.
- Fixes with numbers are in section 2. Two need the lead's ruling (findings 1 and 5).

## 1. The numbers

| # | Quantity | Definition says | Recomputed (method) | Limit | Verdict |
|---|---|---|---|---|---|
| 1 | Preload, flush, nominal (3 plungers + soft sponge - upper lid) | 22.7 N push, 20.6 N on the seat | 22.7 / 20.6 N (spring line 4.0 + 7.75 N/mm x 0.25) | 10.17: 25 N; lead: 20 N or more | Reproduced; under the lead's 20 N at likely-low prints (14.5 N) |
| 2 | Preload, rigid (body 0.0875 over the track) | 31 N push ("half a turn in") | 29.0 N on the seat (26.2 + 4.9 - 2.1); 21 to 31.5 N plungers with +-20 % spring scatter (est.) | lead: 20 N or more | Holds |
| 3 | Preload over the +-0.35 mm stack | likely 16.5 to 29.0 N; worst 0 to 40 N | Same chain reproduced (+-0.20 RSS, +-0.53 sum); rigid setting removes the print from the ball | 10.17 item 2 | Flush: fails at the worst stack (definition says so); rigid: passes |
| 4 | Twist, flush, soft sponge (lock / unlock) | greasy 0.36 / 0.44, dry 0.70 / 0.74, dry 100 C 0.87 / 0.91 N m | Identical by my own formula | 0.3 to 0.8 (lead: up to 1.0 RT, 1.3 dry 100 C) | Holds under the lead's limits |
| 5 | Twist, rigid, soft sponge | 0.49-0.62 / 0.94-1.04 / 1.17-1.26 | greasy 0.49 / 0.62, dry 0.94 / **1.05**, dry 100 C 1.18 / 1.28 N m | 1.0 RT, 1.3 hot | **Unlock dry RT 0.05 over**; hot 0.02 under |
| 6 | Twist, rigid, spring +20 % or medium sponge (likely high) | not given | +20 %: 1.11 / 1.24 RT, 1.39 / 1.50 hot; medium sponge: 1.17 / 1.28 RT, 1.49 / 1.58 hot | 1.0 / 1.3 | **Fails** (finding 5) |
| 7 | Detent: tangential force out of the pockets (flush) | 5.7 / 7.1 / 7.7 N | 5.7 / 7.1 / 7.7 N; steepest slope 14.84 deg, reached 0.448 mm from the pocket centre | felt | Holds |
| 8 | Ball's pull into the stop, ball 0.15 before the centre | 2.0 to 3.8 N, "no play in angle" | Slope there 4.9 deg: rigid 0.94 N greasy, **0 dry** (friction angle 6.8 to 8.5 deg). At the definition's own likely range -0.05 to 0.35 the ball can sit past the centre and push the drum off the stop | no angular play | **Wrong** (finding 4) |
| 9 | Ball's remaining travel (lead A3: must not bottom) | 0.45 on the track | flush 0.45; rigid 0.09 on the track, 0.19 in the pocket; free ball tip 0.09 above the flange top at r 48.3 in the rigid setting | > 0 | Holds, small in the rigid setting |
| 10 | Hertz pressure, ball on the track | 1,400 MPa | 1,400 (flush); 1,570 MPa rigid (scales with F^1/3) | anodise wears a line | As the definition states (R1 risk) |
| 11 | Tilt starts (push at z 46 / at the head's top z 54.6) | 13.7 N at z 46 | flush 13.7 / 11.3 N; rigid 19.4 / 16.0 N (holding 0.56 / 0.79 N m) | lead: no movement to 20 N | **Fails** both (finding 1) |
| 12 | Tilt at 50 N, head's top | 0.23 mm flush; 0.07 rigid | rigid: play 0.0875 + deck 0.012 (20 C) / 0.136 (130 C) at r 48.3, lever 74 mm -> 0.07 / 0.15 mm at the head's top; after creep (row 25) 0.24 to 0.33 mm | lead: 0.15 at 50 N | Marginal new, **fails** after creep |
| 13 | Sideways slip of the whole drum on its seat starts at | not considered ("three flank contacts fix the drum's place") | rigid: about 6 N greasy, 14 N dry, 18 N dry 100 C at the seat (est.: seat friction + ball friction + detent) | lead: no movement to 20 N | **Fails** (finding 1) |
| 14 | Free sideways travel of the drum, nominal, cold | 0 ("within 0.35 of centre") | **0.29 to 0.47 mm** (solids, 24 directions); stops: lug end/thick wall 0.50, foot end/post 0.60, boss/post 0.50 | lead: 0.15 at 50 N | **Fails** (finding 1) |
| 15 | The same, worst prints / hot | not given | about 0.6 to 0.9 mm with the worst prints (+0.38 radial, est.); hot the wall and foot gaps open to 0.91 / 0.98 while the boss gap closes | | **Fails** |
| 16 | Head's top at 50 N, rigid setting, all causes | 0.07 mm | translation 0.29 to 0.47 + tilt 0.07 to 0.15 = **0.36 to 0.62 mm** new and cold-to-hot | lead: 0.15 | **Fails** |
| 17 | Seat contact per lug | 53 mm2 (20 deg) | 54.8 mm2 key (22 deg), **43.4 mm2** at 16 deg (solids, 0.05 overlap; by hand 2.7 x arc: 58.6 / 42.6); bearing 0.35 MPa lift | J4: 50 mm2; 12 MPa | Bearing holds; **J4 fails** with the new widths (finding 9) |
| 18 | Stop contact per lug | 11.7 mm2 | 11.3 mm2 on each of the three (solids, 1 deg overlap / arc) | - | Holds; all three touch |
| 19 | Foot root bending, lift (R1.0, Kt 1.6) | 1.2 (1.8 with Kt 1.5) MPa | 1.49 (2.38) MPa at 16 deg | 12 | Holds |
| 20 | Skirt wall 2.5 above a foot: lift / permanent rigid preload | 2.5 / 1.2 MPa | 3.17 / 2.04 MPa at 16 deg | 12 / 3 | Holds (factor 1.5 long-term) |
| 21 | Hub lug root / post (6061) | 1.35 / 3.5 MPa | 1.69 / 4.40 MPa at 16 deg | 215 | Holds |
| 22 | Stop at 5 N m on one web: bearing / as a rib | 7.6 / 6.8 MPa | 7.56 / 2.64 MPa (rib now 7.9 thick) | 12 | Holds (bearing factor 1.6) |
| 23 | **Deck round the plunger boss** (1.3 thick, measured on the solid), rigid preload 8.75 N, long | not checked (only the hole's end, 1.1 MPa) | clamped annular plate with a rigid boss, own derivation: **3.4 to 3.9 MPa** (plate radius 8 to 9 mm) | 3 MPa long | **Fails** (finding 2) |
| 24 | The same under the 17 N down-stop load at a 50 N push, 130 C | - | 7.6 MPa; the boss gives 0.14 mm | 12 | Holds in strength; adds play |
| 25 | Creep of the down-stop's play (1,000 h hot) | seat sinks 0.07, plungers lose 9 % | rigid preload: wall 0.09 + deck 0.18 -> play **0.09 -> 0.35 mm** (E 120); 0.49 mm (E 80) | lead: 0.10 at the claw | **Fails** (finding 2) |
| 26 | Plunger boss wall round the M4 thread | 1.1 "thinnest new wall" | 0.80 mm from the thread's crest; boss 1.4 x the thread dia (thread-forming in nylon: 2 to 2.5 x, est.) | process min 1.0 | **Too thin** (finding 3) |
| 27 | Boss to post, 20 -> 110 C | 0.50 (worst 0.15) | hot 0.15 (worst **-0.20**); solids: 0.430 -> 0.146 mm | > 0 while turning | **Jams hot** at a bad print (finding 3) |
| 28 | Lug end to thick wall / foot end to post, hot | 0.50 / 0.60 | 0.91 / 0.98 hot (open up) | > 0 | Hold (they loosen) |
| 29 | Slip ring on the well rim, contact band | 0.70 (0.35 worst) | hot 0.45 (worst 0.10), before the drum's sideways shift and the hand-bonding offset | > 0 all round | **At risk** (finding 6) |
| 30 | Ball against the pocket hot | - | ball moves 0.33 mm radially: pocket seen 0.068 deep instead of 0.10 (est.); detent about a third weaker hot | felt | Note |
| 31 | Hot sweep, locked to 30 deg | - | 0 mm3 common at 0, 10, 20, 30 deg (nominal, solids) | 0 | Holds (nominal) |
| 32 | Column screw (lead Q5: 18-8 91292A112) at 0.5 N m | 12.9 steel 2.5 MPa added | 168 MPa total (clamp 833 N, K 0.2 est.) | 450 | Holds |
| 33 | Lower drum on cured RTV under the flanges | "cannot move" | drops 0.07 mm hanging, **0.22 mm** in the lift shock at the nominal 0.40 layer; 0.18 / 0.58 at 0.70 | - | **Overstated** (finding 7) |
| 34 | Column stub outer reach vs seam entry r 55.87 | 0.47 inside (J22 asks 0.4) | stub dia 9.4 to z 15.3 reaches **r 55.90**: 0.03 outside, at the lip's edge (z 15.20); 0.41 mm3 of drum at the entry (solids) | J22: 0.4 inside | **J22 fails** (finding 8) |
| 35 | Drum-top skin at the neck's foot, lead's Q6 (R3.5): lift / 50 N at z 46 / at z 54.6 | 7 / 9 to 10 MPa | 7.1 / 9.6 / **13.8 MPa** (definition's plate formulas, est.) | 12 | Fails if pushed at the head's top (finding 10) |
| 36 | Glass round the hole; G1 edge pressure (push at z 54.6) | 4.7 MPa; 0.07 of 0.14 MPa | 5.6 MPa; 0.086 of 0.14 MPa (scaled by the moment 2.81 / 2.37) | 40; > 0 | Hold |
| 37 | Inserts M3 (collar, columns) pull-out | 12.4 N each | 12.35 N | 200 N hot (est.) | Hold |
| 38 | Flow: shadow gap, under-skirt, r 42, annulus entry, seam entry | 19.51, 18.47, 17.15, 12.41, 13.77 cm2 | Unchanged by geometry (nothing new outside r 60 or below z 2.3; parameters of the formulas untouched) | -2 % | Hold |
| 39 | Under-deck at r 47 (not named) | 19.20 -> 18.15 (-5.4 %) | 19.19 gross - 3 bosses (4.96 mm chord x 6.05 high) = 18.29 (-4.7 %) by hand | lead's Q3: accepted | Agrees within 0.8 % |

## 2. Findings

**1. BLOCKER. The drum has no sideways location; the lead's rigidity rule cannot be met.**
Evidence: rows 11 to 16. The three stop faces push in one turning sense only, so a sideways force moves the drum as
soon as it overcomes seat friction, ball friction and the detent (the drum turns back a little, unlock-wise, as it
slides). That is 6 N greasy to 18 N dry and hot at the seat; carried tilted 30 degrees by its head, the lower lid alone
puts 6.9 N across the joint. The drum then moves 0.29 to 0.47 mm (solids, nominal) until a lug end, a foot end or a boss
meets the hub; 0.6 to 0.9 mm with the worst prints (est.). At 50 N the head's top moves 0.36 to 0.62 mm, against 0.15.
Fix (proposed, needs a mock-up check): **make the seat self-centring.** Turn the lug undersides and the feet's top faces
into cones at **45 degrees** to the horizontal (the lug thicker at its root), so that the upward preload pulls the drum
into the middle at three places, and keep the plunger bodies as the hard down-stop (play 0.0875). A sideways move then
needs one claw to go down: travel at most 0.0875 / (tan 45 x 0.5) = **0.18 mm** in the worst direction, typically 0.1;
before that, the cones hold 29 N x tan(45 - 17) = **15 N dry, 23 N greasy** with no movement at all (est.). Cost: a
printed radius error of +-0.33 becomes a seat height error of +-0.33 per claw, which the three plungers' individual setting
takes up (the drum may lean up to 0.4 degrees: not visible). The cone raises the seat's share of the twist by
1 / cos 45 = 1.41, so finding 5 (a) becomes necessary; 30 degree cones cost only 1.15 but allow 0.30 mm. If the lead does not want cones, the rule of Q2 must be
rewritten to what flat seats can do: no movement to 5 N, at most 0.6 mm at the head's top at 50 N.

**2. MAJOR. The rigid down-stop cannot be reached, and it does not stay at 0.1 mm.**
Evidence: rows 23 to 25. (a) Access: the plunger's slot is assumed at the ball end (U2), which faces the hub when the drum
is on it; from above, the boss top is inside the closed fan chamber. "Turn in until the drum cannot be rocked" is
therefore impossible on the assembled upper lid, and so is "checked after the first heat cycles" without opening it (four
screws and the RTV under the flanges, finding 7). (b) Keeping: the plunger pushes on a 1.3 mm deck (measured), 3.4 to
3.9 MPa for good against 3; with the wall above the foot, creep opens the play from 0.09 to about 0.35 mm (est.).
Fix: (1) a radial rib under the deck at each boss, from the boss to the ring beam, **4.0 wide, z 8.7 to 10.2** (it passes
0.4 over the post and lug tops like the ring beam): deck stress about 0.8 MPa, creep under 0.02 mm (est.; the r 54 section
loses 0.18 cm2, -0.7 %; with finding 3 the rib runs from r 50.8 to the ring beam at r 56.6). (2) Buy the plunger with a slot or hex at its back end (to be read on the page with U1) and open
the top vent to **dia 3.2**; set the plungers from above with the **lower drum alone locked on the hub** before the drum
top goes on. (3) Write the procedure: "turn each plunger in until the drum cannot be rocked at any point of its edge,
then back it off 1/8 turn (the slot turns through half a right angle)"; check again by rocking
after the first two cooks; re-setting means taking the drum top off, so the RTV of finding 7 should not be used.

**3. MAJOR. The plunger boss rubs the post when hot, and its wall is too thin for a thread.**
Evidence: rows 26, 27. Fix (one change for both): **ball track, pocket and boss at r 47.6, boss dia 6.4** (wall 1.2 round
the thread crest, 1.6 x d). Fit to the post: 0.80 cold, 0.45 hot, 0.10 hot at the worst print. The track r 47.6 +- 1.25
stays on the tongue (r 46.0 to 51.6) also hot (+0.33); the ramp's low end is re-cut to meet the flange top at the new
radius (z 3.33 there). The section at r 45 loses about 0.7 cm2 and stays at about 17.3 cm2, just above the stretch's
smallest 17.15 (est.; the scan must be re-run). If the lead wants more margin there, move the post's inner face out instead.

**4. MAJOR. The detent's pocket and the stop do not work together over the print tolerance.**
Evidence: row 8. Spherical pocket R3.0, 0.10 deep: the ball only pulls the drum to its stop between 0.35 and 0.45 mm before
the centre (dry, 100 C, 1 N or more), a 0.10 mm window against a likely +-0.20. Fix: a **straight 15 degree flank on the
lock side of the pocket, 0.8 mm long** (0.21 deep at its low end), the stop placed so the ball sits mid-flank: pull
3 x 8.75 x tan(15 - 8.5) = **3.0 N dry at 100 C** and 5.6 N greasy over +-0.35 mm. Unlocking climbs the same flank, so
the detent's feel stays as now (14.8 degrees); the ball's force varies by +-0.7 N along the flank.

**5. MAJOR. The rigid setting's twist torque leaves the lead's band at the likely-high end.**
Evidence: rows 5, 6. Unlock dry at room temperature 1.05 N m nominal; 1.24 with a 20 % stronger spring, 1.28 with a medium
sponge; hot 1.50 / 1.58. The seat friction under 29 N is half of it. Choices for the lead: (a) **make the PTFE grease on the
three seat faces an assembly and care step** (greasy: 0.62 to 0.83 N m in every case above); (b) cut the sponge ring
0.6 wide (halves its 5 to 13 N); (c) with finding 1's cones the same seat force gives the same torque, so (a) or (b) is
needed either way. On a pan the lid turns on its rim at about 1.1 N m: "hold the basket" stays in the guide.

**6. MINOR (depends on 1). The fresh-air seal can open on one side.**
Evidence: row 29. Hot band 0.45; minus the drum off centre (0.35 est.), minus the hand-bonded ring's offset (est. 0.3).
Fix: finding 1 centres the drum; bond the slip ring into a **0.5 deep recess** in the sponge's carrier (or print the ring
with a locating lip) so it cannot be glued off centre.

**7. MINOR. The lower drum does not hang "rigidly" on cured RTV.** Evidence: row 33 (E 0.9 MPa, shape factor 0.5 to 3).
Fix: accept and say it (0.07 mm hanging, 0.22 mm in a shock at the nominal gap; r3 was 0.1 to 0.7 free), or leave the
RTV out if finding 2 needs the upper lid to be opened.

**8. MINOR. The lower column stubs stand at the seam entry.** Evidence: row 34; the definition's own J22 fails. Fix: the
stub's cone from dia 9.4 starts at **z 13.4** (below the lip's underside at the edge, z 13.47) and reaches dia 8.4 at
z 15.1: reach r 55.4 at the lip edge, 0.47 inside as in r3. The wall round the 7.0 pocket stays 0.9 or more at its
floor (z 14.3); below z 13.4 the stub stands under the lip, in the fan chamber, not in the seam.

**9. MINOR. Check J4 and the strength rows must follow the narrowed lugs.** With 16 degree blocks the seat is 43 mm2
(J4 asks 50) and the section rows rise by a factor 1.25 (rows 19 to 21, all still far inside). Fix: J4 "40 mm2 or more";
the closing revision states the 22 / 16 degree widths in the text, the fit table and the keying checks.

**10. MINOR. The skin at the neck's foot depends on where the 50 N acts.** Row 35. The lead's movement rule is at the
head's top; a push there gives 13.8 MPa with Q6's R3.5 (est., the plate coefficients were recalled, not looked up).
Fix: the lead names the push point; if at the top, the drum-top engineer makes the skin **1.8 mm** at the foot (about
9.6 MPa) or confirms by a finite-element run.

## 3. The lead's points A1 to A4 (closing revision)

- **A1 (rocking both ways):** the plunger body as the down-stop is right for tilt (0.07 mm at the head's top when new),
  but only with finding 2's rib and access, and it does nothing for the sideways shift (finding 1), which is the larger
  movement.
- **A2 (plunger force):** with 4 to 10 N per plunger the rigid setting gives 26 N from three (21 to 31.5 with spring
  scatter): the lead's 20 N is met without a larger plunger. Data still UNCONFIRMED (U1).
- **A3 (what the ball runs on):** ball never bottoms (0.09 mm left on the track in the rigid setting); Hertz 1,570 MPa,
  a polished line as the definition says; it cannot drop into the lug's edge: at r 48.3 the ramp's low edge (z 2.90) meets
  the flange top at the same height, and the free ball tip passes 0.45 (flush) or 0.09 (rigid) above it.
- **A4 (thread in nylon):** accepted by the lead (Q4); the boss must grow as in finding 3.

## 4. What I could not check, and why

- **Plunger force, travel, slot position; insert hole; sponge firmness:** no shop page can be opened from here and the
  web-search allowance is used up. All marked UNCONFIRMED; the numbers above move with them (`jp_calc.py`, dict at top).
- **Friction of PA12 and of the steel ball on black anodise, dry and at 100 C:** estimates of the definition kept; they
  set rows 4 to 6 and 13. A bench test on the first parts (spring scale on the head, or a known weight on a lever) is
  the only real check.
- **Creep modulus of MJF PA12 at 100 to 130 C:** not found in the research files; 120 and 80 MPa are estimates.
- **The cone seat of finding 1** was not built as a mock-up here (my job ends at the audit); its numbers are hand
  estimates and must be confirmed with the sweep and keying checks before modelling.
- **Plate coefficients for the drum-top skin** (rows 35, 36) are the definition's recalled values; not verified.
- **Flow sections between r 45 and r 57** were not re-scanned on the solids; one hand check at r 47 agrees within 0.8 %.
