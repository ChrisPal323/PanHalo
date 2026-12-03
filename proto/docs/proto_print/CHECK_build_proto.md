# Check of BUILD_PROTO.md (job T-check)

3 December 2026. I wrote nothing of BUILD_PROTO.md. I read it as the founder will: print the files, buy the parts, build from this one
page. Checked against DEFINITION.md, LEAD_NOTES.md (to ruling 89), the seven hand-overs, the three audits, the print table, the
zip and the solids in `proto/cad/p1/fdm/out/brep/`. Ruling 71 (the wheel's screw seats) is not reported again.
Scratch scripts: `proto/cad/p1/fdm/out/audit_tcheck/` (`doc_check.py`, `measure.py`, `thread_hand.py`, `cap_upside_down.py`).

**Verdict:** the page is complete and its references are clean (every link, file, buy line and step number checks out), but three
steps will mislead the founder once the lid is closed: the cartridge cap's lock check is untrue with the lid upside down, and the
next-day screw check and the "back the plungers out" remedy ask for screws and plungers that cannot be reached without taking the
head and the drum apart. 0 BLOCKER, 3 MAJOR, 13 MINOR.

## Findings

| id | severity | where | what | evidence | corrected sentence |
|---|---|---|---|---|---|
| T-1 | MAJOR | 3, Lower lid, steps 46 and 50 | The cap's lock is checked with the lid upside down on the spanner. Upside down, gravity pulls the cap towards the dome, off the nut's floors: the ears cannot "drop" into their dips and the cap turns back freely. The check "it does not turn back without being lifted first" then fails on a correct build. Worse: a founder who turns it back to test it, and leaves it at the entry, loses cap, frame and basket out of the nut when he turns the lid right way up in step 50. | Nut floors face lid +z (dip floor z -11.2, pass floor z -10.8, HANDOVER_hubnut "For the cart package"); the ear can rise 0.4 off its floor before the next face (BAY-03). Measured on the assembled solids (`cap_upside_down.py`): seated, the cap turned back 3 / 8 deg overlaps the nut 1.1 / 5.4 mm3 (locked, as meant); lifted 0.2 to 0.6 towards the dome it is free (0 mm3 with nut, hub, dome; it meets the nut only at 0.8: 46 mm3); lifted 0.5 or 0.6 it turns back 3, 8 and the whole 20 deg with 0 mm3 against nut and hub. The loose nozzle ring was not in this run (est.: it lies on the dome about 0.7 over the cap's rests, so it does not stop the lift before 0.4). | Step 46: "...push, turn 20 degrees clockwise until it stops. Upside down it cannot lock yet: keep it at the stop." Step 50: "Hold the cap at its stop with one hand, lift the lid off the spanner and turn it right way up: the cap drops into its locked place and the nozzle ring onto the cap's six rests. Check now: the cap does not turn back without being lifted first." |
| T-2 | MAJOR | 3, First fitting, step 89 | The next-day check names screws that are closed in by then: the 4 head screws and the 4 light-tray screws (under the board), the 3 fan board screws (under the head base), the 4 motor screws (under the fan board), the 2 wheel screws (inside the closed drum). The page gives no way to reach them, and "opening the head" (step 90) comes after this step. The 4 light-tray M2 x 6 (into inserts through PLA, head hand-over line 6b) are missing from the list. | Head base bosses at r 30.96 (measured, `measure.py`) under the board; fan board z 30.5-31.5 under the head base z 37.0 (HANDOVER_top); motor passes in the hat at z 28.3 under the board; wheel inside the drum (step 93 needs caps and drum screws out). HANDOVER_head 6b, HANDOVER_top line 9. | "The next day, check the screws you can reach: the 12 rim screws (lower lid upside down in the bowl stand) and the 4 drum screws (screw caps out with a knife tip, then back in). If one has gone slack, turn it until its head sits again, then stop. The 2 wheel screws are checked after the first run (step 93); check the head, light tray, fan board and motor screws the first time the head is opened for another reason." (Or, if the lead wants them all checked: insert a numbered take-apart order, head first, then drum.) |
| T-3 | MAJOR | 3, First fitting, step 88 | "If it is too stiff, back each plunger out a quarter turn": the plungers' slotted ends are inside the closed drum (holes from the deck top z 14.3, under the drum top; plugged in step 69). The step cannot be done as written. | Plunger holes dia 3.6 from z 4.9 to 14.3 at r 47.6 (measured); drum top sits over them from z 17.0. | "If it is too stiff: first a drop of grease (#22, optional) under each of the hub's three blocks. If it is still stiff, open the drum as in step 93, pull the three plugs with a pick, back each plunger out a quarter turn, put the plugs back and close the drum." |
| T-4 | MINOR | 2, fit test, ribbed-hole line | "Ten fits in the lid are made with ribs like these" lists nine. | Count of the list (pilot sleeve, plugs, screw caps, hat, shroud, button keeper, USB plug, window segments, top grid); AUDIT_fit A-fit-1 lists the same nine. | "Nine kinds of fit in the lid are made with ribs like these (...)". |
| T-5 | MINOR | 2, table row 10 (filter frame) | Special setting says only "brim 5 mm". The part's notes and ruling 82 also ask for a clean bed and glue stick: it stands 40 mm tall on two finger tabs. | `print_table.json` row 10 notes: "clean bed, glue stick"; LEAD_NOTES 82. | "brim 5 mm; clean bed, glue stick" |
| T-6 | MINOR | 2, table rows 15, 16, 29 | The file names end "_x3", "_x4", but each file holds ONE piece (1 body in the table; sizes 5.2 x 5.2, 7.0 x 6.7, 8.7 x 45.5). A reader may think the copies are already in the file. The page does not say how to make copies. | `print_table.json` "bodies": 1 for all three. | Under the slicer settings: "Files 15, 16 and 29 hold one piece: add copies in the slicer (PrusaSlicer: right-click the part > Set number of instances) up to the Qty." |
| T-7 | MINOR | 3, Upper lid, step 66 | The lower drum alone has no LOCK word (it is on the drum top): the step does not say how to find the one place where it drops onto the hub. | Twist-lock: drops in at one place only (step 87). | "...set it on the hub and turn it slowly until it drops (it drops at one place only), then clockwise to the stop." |
| T-8 | MINOR | 3, Upper lid, step 65 | The plunger's start height is copied from BUILD.md ("ball level with the end of the post"), but the printed post's end is 0.4 mm higher than r4's: the ball starts 0.4 mm short and the knock in step 66 will be larger than he expects. | HANDOVER_drum: boss faces z 4.9 (r4 4.5), "the plunger stands 0.4 further out of its boss"; plunger pitch 0.7, a quarter turn 0.18 (est.). | Add to step 67: "Expect two or three quarter turns before the knock goes (est.)." |
| T-9 | MINOR | 3, Upper lid, step 54 | He holds the motor in its pocket with one hand while turning the drum top over onto the mug, motor first, with the same hand in the way. | Pocket opens downward once the drum top is right way up (hat printed right way up, pocket from below, HANDOVER_top). | "...leads through the slot. Hold it in with a strip of masking tape across the pocket, stand the drum top right way up on the mug, drive the four screws, then pull the tape off." |
| T-10 | MINOR | 3, Upper lid, step 52 | Staking the tenons: no tip and no temperature named (step 22's 200 C is for inserts). | HANDOVER_top line 3 "soldering iron (PLA setting)". | "Touch each tenon's tip with the iron (the M3 insert tip, about 200 C, est.)..." |
| T-11 | MINOR | 3, Upper lid, step 60 | "Under 0.3 mm of wobble" cannot be judged with a pencil by eye. | Ruling 59 text. | "...hold a pencil tip just clear of its rim and spin it: the gap must not visibly open and close. If it does, loosen both screws, ..." |
| T-12 | MINOR | 2 and 3, steps 4 and 5 | Fit test and dome slice are told twice (section 2 and steps 4, 5) with different pass words for the slice (section 2 leaves out "the stair's edges are not curled up"). The fit-test insert line comes before the page explains how to set an insert (steps 22-23). | Section 2 lines on file 01 and "Inserts"; steps 5, 22, 23. | Section 2: "Then the dome's test slice (file 01, about 3 hours): take its web out as step 5 says before you print the dome." Fit test "Inserts" line: "...set as steps 22 and 23 say...". |
| T-13 | MINOR | 3, many steps | Words a person outside engineering does not know, with no plain word next to them: tenons (51, 52), pilasters (16), stair (5), web (5, 8), land (5, 8), bosses (25, 33, 74), lug channels (14, 63), lugs (9), flange (9, 38, 62), register. | Text. | Add the plain word once at first use: "tenons (the small pegs on the blade tips)", "pilasters (the four ribs inside the drum top's wall)", "web (the orange support)", "land (the flat ring round the hole)", "bosses (the raised screw blocks)". |
| T-14 | MINOR | 3, step 20 | One step does two unrelated things: support removal and a dry fit of the cap on the head base. | Step text. | Split: "20. Head cap (file 28), 8 pieces: ..." and a new step "Set the cap on the head base (file 23) once and turn it: any rub is a stub to file off." |
| T-15 | MINOR | 3, step 77 | "Six-wire cable into socket J5 from below": J5 of the head board has no plain name, unlike every other socket on the page. | Step 77; steps 56, 57 name each socket. | "Six-wire cable into head board socket J5 (FAN CABLE, as printed on the board) from below." (lead: use the name printed on the board) |
| T-16 | MINOR | 3, before the hat and wheel are printed | The motor's screw pattern is not measured in r4 (`bought/motor.py`: base screws "4 x M2 on dia 12.0 UNCONFIRMED: '12 x 12' read as a 12 mm circle", bell screws "on 5.0 UNCONFIRMED"). The printed hat has its four passes on a 11.9 circle (measured). If the motor differs he finds out only at step 54. | `measure.py`: hat M2 passes r 5.94 at 45/135/225/315 deg. | New line in "Before you start": "4. Motor (#1): the four screw holes in its base are on a 12 mm circle (opposite holes 12 mm apart, centre to centre), and the two in the bell face 5 mm apart. If not, stop and report before you print files 19 and 20." |

## What I verified, and how

By script (`doc_check.py`, run on BUILD_PROTO.md, the print table, the zip and `build_proto/stl/`):
- 66 links; all 44 local links resolve to a file (the 22 shop links were not opened: no web).
- The zip holds exactly the 36 files of the print table, byte for byte the same as `build_proto/stl/` (md5 per file).
- Every print-table row (00a to 35, 36 files) is named in section 3; no step names a file that is not in the table.
- Every buy line of section 1 (1, 2, 3, 3b, 4, 5a to 5k, 6a to 6c, 32; optional 22, 31) is named in at least one step; no step
  names a line that is not in the tables.
- Steps run 1 to 102 without a gap.
- Quantities in steps against the packs: rim screws 5a 14 of 100 (12 + 2 practice); 5b 4 of 50; 5c 6 of 100 (fit test 1,
  practice 1, head 4); 5d 4 of 100 (fit test 1, fan board 3); washers 5e 7 of 100; 5f 7 of 100 (fit test 2, practice 1, tray 4);
  M3 inserts 5g 11 of 50 (fit test 1, practice 2, drum top 8); M2 inserts 5h 7 of 50; plungers 5i 3 of 3 (the practice one is
  re-used, no spare); 6a 1 of 10; 6b 4 of 20; 6c 2 of 10. All within the packs.
- Table against `print_table.json`: quantities, numbers, support piece counts (every "After printing" step adds up to the table:
  cap 12 + 3 + 3 = 18, frame 4 + 12 + 3 + 3 = 22, drum 12 + 3, drum top 4 + 12 + 4, head base 4 + 1, head cap 4 + 3 + 1),
  times (04: 1928 min = 32.1 h; 01: 177 min), brims and the hub's settings. Sum of all files once each (02b left out): 106.3 h and
  1217 g, as the page says. Section 1 total 332 = section 5's 288 + 44. Buy lines and links equal BUILD.md's lines.

On the solids (`measure.py`, `thread_hand.py`, assembled BREPs of `fdm/out/brep/`):
- Hole counts the steps rely on: drum top 8 insert holes dia 4.1 (4 column ends z 17.5-22.8, 4 neck z 31.2-36.5); hat 3 self-cut
  M3 dia 2.7 for the fan board, 4 M2 passes dia 2.5; head base 4 M2 insert holes dia 3.3 and 4 M3 passes dia 3.5; lower drum
  3 plunger holes dia 3.6 (r 47.6, z 4.9-14.3, right through), 4 pockets dia 7.0 with passes dia 3.5; nut 3 lock holes dia 2.7
  at 10 / 110 / 240 deg (10, 20 and 0 deg past a 30 deg notch pitch: "one meets a notch every 10 degrees" holds).
- Practice block layout as step 24 says: back row M3, M3, M2, M2; front row M3 self-cut, M2 self-cut, plunger; the two
  countersunk rim copies at the right end.
- The hub thread is right-handed (crest at 210.1 / 240.1 / 270.1 deg at z -4.00 / -3.75 / -3.50: counter-clockwise going up,
  30 deg per 0.25 mm = pitch 3). With the lid upside down the nut therefore goes on and tightens clockwise seen from above:
  steps 40 and 41 are right. The cap's 20 deg turn (counter-clockwise seen from above in the lid frame, HANDOVER_hubnut) is
  clockwise with the lid upside down: step 46's direction is right (its check is not: T-1).
- Lower lid right way up stands on the seat ring (z -73.0); the basket's lowest point is z -43.0: it does not carry the lid.

By reading (hand-overs, audits, rulings):
- Each step's screw size, key and count matches the hand-overs: rim 5a 2.0 key, drum 5b 2.0, head 5c 2.5 with washers, fan board
  5d with washers, tray 5f 1.3, motor 6b 1.3, wheel 6c 1.3, lock 6a 1.5. One tightening rule everywhere (ruling 74); no
  "one eighth" left on the page.
- Gaskets, sealant, cure times, foil, thread glue, column sleeves, floor spacers, sponge, thermal pad, the filter cartridge
  and the pan seal of BUILD.md are all gone; BUILD.md's dry rim fit with screws is replaced by the paper check (ruling 22);
  the "does not rock" check of the nozzle ring is gone (ruling 79).
- Present: PLA and heat (top line, steps 94, 95), cold tests only, firmware not written (top, 91, 96), fit test first, the dome's
  slice before the 32 h dome, charging with the cap off (101), lift gently (98), check before closing (52, 60), the battery line
  of ruling 72 (78, 79), the plunger rule of ruling 89 (67), the nut posture of ruling 43 (38 to 42), the cap order of ruling
  51 (45, 46, 50; but see T-1), the wheel line of ruling 69 (58), the grid line of ruling 70 (47), the basket of rulings 48 and
  84 (12, 49, 100), white PLA for tray and segments (row 27, 29; step 85 note), the shroud fixed before the fan runs (52).
- Order needed by the printed parts is right: supports off before inserts; drum top ears cut before its inserts; hat before
  motor before wheel; guard before sleeve; plungers set before plugs; bolt in before the head base goes on; keeper after the
  button.

Not checked: the shop links and prices (no web), the hex key set's contents, whether the soldering iron takes the McMaster
insert tips, any print or assembly in the real world. Section 4 was read for truth against the rulings only (69, 77, 79, 41,
A-pla-10): no finding.

Length: 102 steps and two tables is a manual more than a page; ruling 73 asks for one step per part after printing, so I do not
report the length itself.
