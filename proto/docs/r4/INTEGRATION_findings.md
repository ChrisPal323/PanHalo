# Round r4, release step: findings of the model integration (I-model integration, 1 December 2026)

Findings about parts and files that are not the integration engineer's (part modules, `params.py`, drawings, order sheets).
Each has its numbers and how it was found. The lead rules on them. Small plain mistakes that the integration engineer corrected
himself (five lines or fewer) are listed at the end.

## Findings

**Ruled by the lead in brief 10.45 (1 December):** I-1 family numbers for r4 (row now information); I-2 (a) fan-board screws are
McMaster 92095A177 with washers 93475A210 (`puck_fan.py` changed by the lead), (b) clamp-ring screws under the exception of 10.23
item 4; I-3 the figures of record are `checks.py` section 7 (127.60 / 132.80 / 133.53); I-5 stays, listed; I-6 the 0.55 lips
accepted; I-4 and I-7 are steps of the release. `checks.py` follows these rulings (rows and comments name 10.45).

### I-1. Two BP numbers each name several different screws (audit HG-15; LEAD_NOTES_release item 2)

Found by the new row in `checks.py` section 10 ("one BP number per different bought screw") on the built model.

| BP number | Sets in the model | What each one is |
|---|---|---|
| BP-16 | column-screws | McMaster 92855A309, M3 x 8 low socket head, 18-8 (4) (brief 10.42 item 2) |
| BP-16 | collar-screws | McMaster 91292A112, M3 x 8 socket head, with washer 93475A210 (4): a different screw since brief 10.42 |
| BP-16 | fan-board-screws | M3 x 5 button head + washer, from `fits.M3` (no McMaster number: see I-2) (3) |
| BP-59 | motor-screws | M2 x 4 countersunk (4), stated exception of brief 10.23 item 4 |
| BP-59 | cup-screws | M2 x 3 countersunk (2), stated exception of brief 10.23 item 4 |
| BP-59 | clamp-screws | M2 x 4 countersunk (3), from `fits.M2` (no McMaster number: see I-2) |
| BP-59 | tray-screws | McMaster 92125A052, M2 x 6 flat head, 18-8 (4) |

Renaming a part number is more than one line per part: the number is used in `checks.py` ALLOWED and KEYS, in the r4 check
modules, in `order.py`, `part_list.py`, the drawings and the guides. **Not changed.** Proposal for the lead: keep BP-16 for the
column screws (92855A309) and BP-59 for the motor screws; give the others new numbers from BP-73 upward
(collar screws BP-73, fan-board screws BP-74, cup screws BP-75, clamp screws BP-76, tray screws BP-77), in one pass by the order-package engineer with the
modules' owners. Until then every fastener set is named in the STEP by its McMaster number (part_style.py), so the founder
can tell them apart.

### I-2. Two screw sets still take their geometry from `fits.M3` / `fits.M2`, not from `bought/fasteners.py` (brief 10.23)

Found by the new row in `checks.py` section 10: during the build every call of `fits.ScrewFamily.screw_solid / nut_solid /
washer_solid` is recorded with its file and line, and matched to the Part it builds.

- `puck_fan.py` line 265: `BP-59 clamp-screws`, 3 x M2 x 4 countersunk (clamp ring into the cup flange). Not covered by the
  exception of brief 10.23 item 4 (that names only the motor's base and bell-face screws). McMaster's M2 flat head in the
  family is 92125A052 (M2 x 6): 6 mm does not fit the 1.5 mm tapped flange without a longer hole; a shorter M2 flat head needs
  a McMaster number the research could confirm. **For the lead:** extend the exception of 10.23 item 4 to these three screws,
  or have R13 find an M2 x 4 flat head.
- `puck_fan.py` lines 278-279: `BP-16 fan-board-screws`, 3 x M3 x 5 button head with washers (fan board into the hat posts).
  The family of 10.23 item 2 has 92095A177 (M3 x 5 button, 18-8) and washer 93475A210. The change is in the part module
  (`puck_fan.py`, about six lines: two calls, the title, the material, the mass), so it is not made here. Its row stays FAILED.
- Stated exceptions seen (not failures): `puck_fan.py` line 240 (motor screws), line 256 (cup screws).

### I-3. `params.height_budget()` is still the r3 height stack (head_check F15)

`python3 params.py` prints worst 133.226 mm and 132.50 with the design glass: the r3 stack (printed cap bosses). The r4 stack
of `R4_head.md` section 2 (select-fit tray pads, cap plate) gives **132.80 mm** with the design glass and **133.53 mm** with
the most unfavourable glass. `checks.py` section 7 now computes the r4 stack itself (table `HEIGHT_R4_WORST`, the same
tolerances as R4_head 2) on the model's head top; `params.py` is not changed (not the integration engineer's file).

### I-4. Drawings and order sheets carry r3 / r2 names until they are regenerated

`revision.py` now gives every changed or new part the tag r4. The drawing title blocks ("release r3") and the file names of
the drawings (`lid_drawings.py`, `puck_drawings.py`) and of the order sheets (`order.py`) follow `revision.py` only when those
scripts are run again. They were not run here (they rewrite every sheet and drawing of other owners): the order-package job
runs `python3 lid_drawings.py`, `python3 puck_drawings.py`, `python3 order.py` after this release.

### I-5. F5g of the joint check: the bellmouth's 0.95 mm place (r 26.9, z 15.8)

R3 geometry from `params.py` `bm`. Not changed (not the integration engineer's file; HANDOVER_joint 9.3 leaves it to the lead).

### I-6. Head cap M-G02: declared wall 0.55 mm (the lips at the bolt's slot) under the MJF rule of 1.0 mm

`puck_head.py` declares `rules=dict(wall=0.55)` for the cap; its note says "the lips 0.55 at the slot: ruled / on the JLC3DP
question list". Brief 10.31 item 1 accepts the 0.8 skin outside the pockets; no ruling names the 0.55 lips. The row in `checks.py`
section 5 stays FAILED until the lead rules (accept with the question to JLC3DP, or thicken). The other thin walls of the head's
printed parts are written in the rows with the ruling that accepts each (`checks.PROCESS_RULED`).

### I-7. Head package not finished at release time

See `RELEASE_r4.md` section 0: the release holds the head as it was at 00:44; brief 10.44 (crush lands, grip ribs, plate) is not
in it. Re-run `python3 export.py` and `python3 checks.py` when the head job writes its FINISHED line.

## Plain mistakes corrected by the integration engineer (five lines or fewer each)

- (none yet)
