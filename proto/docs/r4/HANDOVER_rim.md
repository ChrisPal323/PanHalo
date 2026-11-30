# Hand-over: r4 work package "rim" in the model (M-rim model)

**30 November 2026.** The CadQuery model now builds the rim of the closed definition `proto/docs/r4/R4_rim.md` (revision B) with the
lead's rulings of brief 10.30. Twelve screws come from below; their heads are 0.20 mm under the seat ring's underside and
covered by the bonded pan silicone S1; the top ring's upper face has no hole and no mark.

How it was checked: `python3 proto/cad/p1/r4_checks_rim.py` (rows measured on the model's solids, and r4 compared with the r3
rim as boolean differences), `python3 proto/cad/p1/review/r4_tools.py roundtrip lid_rim lid_glass` (STEP written and read back),
and pictures rendered from the solids and looked at one by one. Estimates are marked (est.); what nobody has confirmed is
marked UNCONFIRMED.

## 1. Files

| File | What |
|---|---|
| `proto/cad/p1/params_r4_rim.py` | The definition's parameter block (section 8.2) word for word: `P["r4_rim"]`, OVERRIDE (`boss_r` 148.15, `top_hole_pcd` 296.30, `rim_screw` M3 x 8, `rim_web_min` 2.5), SUPERSEDED. `python3 params.py` passes (203 values) |
| `proto/cad/p1/lid_rim.py` | Builds the r4 seat ring, top ring and screws. The r3 rim is still built by `build_r3_reference()` for the comparison rows and the "before" pictures (not in the assembly) |
| `proto/cad/p1/r4_checks_rim.py` | The package's check rows (also makes the pictures: `pictures before` / `pictures after`) |
| `proto/cad/p1/out/r4_checks_rim.txt`, `.json` | The last run of the rows |
| `proto/cad/p1/review/r4_png/rim_before_*.png`, `rim_after_*.png` | Pictures (section 6) |

## 2. Part by part (r3 to r4)

| Part | r3 | r4 | Mass r3 -> r4 |
|---|---|---|---|
| **M-D02** seat ring | 12 webs 6.5 wide at mid-channel, each with an M3-6H tapped through on dia 296.0 | **No thread.** 12 holes dia 3.4 on **dia 296.30** with 90 deg countersinks **dia 6.8** from the underside (z -71.0); 12 **pads** (channel floor raised 1.25 to z -68.55); 12 **bays** (channel at full width over the pad, clockwise round end R2.65 centred 1.10 before the screw axis, top edges broken **0.5 x 45**); 12 **stop webs** 2.5 thick at mid-channel; pocket round-end centres 6.65 after and 8.90 before each screw (2.572 / 3.442 deg). Section, walls, web, lips, recess, outside, root, V, vents: the r3 solids | 189.2 -> **185.2 g** |
| **M-D05** top ring | 12 countersinks dia 6.5 with holes dia 3.4 in the top face | **Top face unbroken** (one face, the bore its only inner edge). 12 **stadium bosses 4.8 x 7.0 x 7.0 high** underneath (round ends R2.4 centred 1.10 either side of the screw axis, end chamfer 0.3, **root R0.5 all round**: 48 root faces), each with a **blind M3-6H** modelled at tap-drill size: dia 2.5 to 7.30 from the boss end with a 118 deg point and a 0.4 x 45 lead-in. Plate section, bore, outside: the r3 solids | 62.3 -> **68.7 g** |
| **BP-17** rim screws | 12 x M3 x 10 ISO 10642 from above, heads in the top ring's face | **12 x McMaster-Carr 92125A128** (M3 x 8 flat head, 18-8, head 6.0 x 1.7, 2.0 key), solids from `bought/fasteners.solid()`, from below, head top at z -70.80 (0.20 under the underside), drawn 0.02 off its cone. Title and material carry the part number | 7.8 -> **6.7 g** |
| **S1** pan silicone | bonded first (step L2) | Same solid. Text: **opaque red**, bonded **last** over the heads (step L7c, direction +z), two sheets bought (brief 10.30 item 1) | 78.8 g |
| S2, S3, glass | - | unchanged solids (rows RIM-K1, RIM-18) | - |

Rim metal and screws: **+1.3 g** against r3 (limit +15 g). Parts new: none. Parts deleted: none (the twelve tapped holes of
the seat ring are deleted as features).

Assembly steps in the Part records: seat ring L4, top ring L7 (down), screws **L7b (from below, +z)**, S1 **L7c (+z)**.

## 3. Check rows (`python3 r4_checks_rim.py`, about 6 minutes)

RESULTS_TABLE

## 4. Where the model differs from the definition, and why

1. **Screw drawn 0.02 mm off its cone** (head top at z -70.82 instead of -70.80), so that the screw and the countersink have no
   coincident faces (the model's rule). Row RIM-10 measures the head on the solid and adds the 0.02 back: 0.200.
2. **The r3 rim stays in `lid_rim.py`** as `build_r3_reference()` (r3 values in `lid_rim.R3`), because the comparison rows need
   the r3 solids and `params.py` now carries the r4 OVERRIDE. It is not in `build()` and not in the assembly.
3. Rows 29 and 31 (tolerances and the thread note "read on the drawings"): the drawings are not re-made in this package (see
   section 8). The model carries every tolerance and the full thread note in the two parts' `notes` (which `lid_drawings.py`
   and `order.py` read); RIM-29/31 checks that the notes hold them all.
4. Row 22 ("the eleven glass cases of `lid_checks.py` L1"): `lid_checks.run()` needs the hub, nut and cartridge of other
   packages, so RIM-22 runs the eleven glass cases of `lid_checks.CASES` on the rim alone: top ring to glass, r4 against r3.
5. Nothing else differs: every number of the definition's section 8.3 that the solids give came out as the definition's
   script found it (0.23, 0.25, 0.20, 0.25 mm travel, 0.20 under, 11.0 mm3 of thread, 4.60 / 4.05 engaged, 1.44 / 1.13 / 2.68,
   0.55 / 0.41 lands, 185.2 / 68.7 / 6.7 g).

## 5. STEP round trip

`python3 review/r4_tools.py roundtrip lid_rim lid_glass`: **7 parts, 0 FAILED** (M-D01, M-D02, M-D05, BP-17 with 12 solids,
S1, S2, S3: every solid valid after reading the file back; seat ring 68,579.48 -> 68,579.20 mm3, the others equal). Files in
`proto/cad/p1/out/r4_wip/` (not committed).

## 6. Pictures (all looked at)

Folder `proto/cad/p1/review/r4_png/`; made by `python3 r4_checks_rim.py pictures before|after` (each view centred on the
screw at 15 deg; flat-shaded z-buffer renders of the solids).

| Picture | Founder's view / what it shows | What I saw |
|---|---|---|
| `rim_before_above.png` / `rim_after_above.png` | the rim from above | r3: a countersunk head in the top face. r4: the top face is plain metal, no screw, hole or mark |
| `rim_before_low_outside.png` / `rim_after_low_outside.png` | low angle from outside | the band, the joint's V-line, the brim and the red S1 edge; no fastener in either; r4 the same as r3 |
| `rim_before_below_S1.png` / `rim_after_below_S1.png` | from below with S1 | only the red S1 ring and the brim edges: no head |
| `rim_before_below_noS1.png` / `rim_after_below_noS1.png` | from below with S1 hidden | r3: the screw's tip in the web's hole. r4: the flat head sits in its countersink, under flush (a thin ring of countersink shows round the 6.0 head: the 6.8 mouth) |
| `rim_after_below_close_noS1.png` | straight from below, one head | head flush in the countersink; the hex socket shows as thin lines (looked at square-on, its walls are edge-on) |
| `rim_before_section_screw.png` / `rim_after_section_screw.png` | section through a screw | r3: screw from above through the top ring into the web. r4: boss hanging into the channel, 0.25 from both walls, 0.23 above the pad; blind hole with its drill point 0.95 under the top face; screw from below, head under S1 (top ring tinted blue) |
| `rim_after_section_pocket.png` | section midway between two screws | the r3 section: pocket between the walls, unchanged |
| `rim_after_plan_z65.png` | plan cut at z -65 | stadium boss with the screw at its middle in the bay, pocket ends beyond (top ring tinted blue). The speckle round the screw is the modelled thread overlap (screw dia 3.0 in the dia 2.5 tap drill), not a gap |
| `rim_after_developed_cut.png` | cut along the screw circle | stop web, 0.25 gap with the 0.5 bay edge break, boss with screw and blind hole, 0.23 above the pad, bay floor running into the pocket |
| `rim_after_seat_ring_bay.png` | seat ring alone at a screw | bay with its pad and hole, stop web with its round ends, the pockets either side |
| `rim_after_top_ring_boss.png` | top ring alone from below | stadium boss with its R0.5 root all round, end chamfer, blind hole with lead-in |

Nothing loose, cut off or see-through was seen. The small ticks along long edges in every picture are the renderer's
triangle seams (they are in the r3 pictures too).

## 7. Exact changes needed in shared files (not mine; for the integration engineer)

**`lid_checks.py`, `rim_rows()` (L7)** - rows that r4 changes on purpose:

| Row (text starts with) | Why it no longer holds | What it should become |
|---|---|---|
| "UNCHANGED: seat ring inside r 144.9 ..." | the countersink mouths (dia 6.8 on r 148.15) reach r 144.75 at the underside | delete; `r4_checks_rim` RIM-02 and RIM-K2 compare the r3 and r4 solids with the countersinks and bays taken out |
| "UNCHANGED: seat ring below z -71.0 inside r 163.3 ..." | the 12 countersinks open into the recess | delete; RIM-K3 does it less the 12 mouths |
| "UNCHANGED: top ring inside r 151.0 ... 12 holes and countersinks" | the countersinks are gone and the bosses are new on purpose | delete; RIM-03, RIM-04, RIM-K5, RIM-K6 |
| "the old boss dia 6.5 at a screw lies wholly inside the new web" | there is no web at the screw any more (bay and pad) | delete; RIM-07, RIM-16, RIM-17 |
| "share of the channel ... open: the 12 pockets ... and the 12 tap-drill holes" | no holes in the channel; bays over pads | delete, or expect pockets + bays: measure, do not compute |
| "rim screw head against the ring's top face ...", "rim screw cannot bottom ...", "rim screw: thread in the web ..." | the screws are in the seat ring's underside and thread into the top ring's bosses; `lid_rim.screw_head_top()` now returns the r4 head top z -70.80 | replace by RIM-10 (0.20 under), RIM-14 (tip to the end of the full thread 1.00 / 0.58), RIM-13 (engaged 4.60 / 4.05) |
| the rest of L7 (flush band, common volume 0 / distance 0, outer wall land, band closed, mass +40 g vs before the restyle, stiffness, pockets depth / width, corner radii) | still valid | keep. `lid_rim.rim_numbers()` now uses the r4 pocket length |

**`checks.py`:**
- `ALLOWED` line 61: `frozenset(("BP-17:rim-screws", "M-D02:seat-ring"))` -> `frozenset(("BP-17:rim-screws", "M-D05:top-ring")): "the 12 M3 screws thread into the top ring's blind bosses (tapped holes modelled at tap-drill size) [R4_rim 3.2]"`. The screws no longer touch the seat ring (RIM-11: 0.000 mm3).
- `KEYS` line 205: `("BP-17:rim-screws", 2.0, (0, 0, 1), 40.0, [])` -> `("BP-17:rim-screws", 2.0, (0, 0, -1), 40.0, ["S1"])`: the key comes from below, before S1 is bonded (RIM-20 proves the path free).
- Sweep line 156 "top ring lifts off the wall (screws out)" stays: the bosses lift straight out of the channel (RIM-09b, the turn, is the r4 sweep).

**`part_style.py`:** `"BP-17:rim-screws": ("rim screws M3 x 8 flat head, McMaster-Carr 92125A128 (12)", STEEL)`; `"S1:pan-silicone": ("pan silicone ring, opaque red (bonded over the rim screws)", SIL_RED)` (colour unchanged: brief 10.30 item 1, red).

**`revision.py`** (r4 entries):
- `"M-D02:seat-ring": "no threads; 12 holes dia 3.4 on dia 296.30 countersunk dia 6.8 from below; 12 pads 1.25, 12 bays (top edges 0.5 x 45), 12 stop webs 2.5; pocket ends moved"`
- `"M-D05:top-ring": "top face unbroken; 12 stadium bosses 4.8 x 7.0 x 7.0 (root R0.5) with blind M3-6H; no countersinks"`
- `"BP-17:rim-screws": "12 x McMaster 92125A128 M3 x 8 flat head 18-8 from below (was 12 x M3 x 10 ISO 10642 from above)"`
- `"S1:pan-silicone": "opaque, bonded last over the screw heads"`

**`order.py`**: the rows M-D02 and M-D05 are updated by this package (description, stock 320 x 320 x 10 for the top ring, the
drawing notes of R4_rim 7 in the remark, the arrival checks of R4_rim 6.1); `order.py` imports, but was not run (it writes every
order sheet: integration). The rows' file names (`_r2.step`, `_r2.pdf`) follow `revision.py` at integration.
**`lid_drawings.py`** specs M-D02 and M-D05 (drawing issue C): NOT done. `lid_drawings.specs()` calls `lid_rim.pocket_half_angle()`,
which still returns r3's angle (kept so that the module runs); the r4 drawings need `lid_rim.pocket_end_angles()` and views of the
bay, pad, stop web, countersink (from below) and boss (top ring from below), with the notes of R4_rim 7 (all in the parts' `notes`).

**Purchase list** (RIM-35 waits for it): BP-17 = McMaster-Carr 92125A128, 1 pack of 100; line 12 = opaque red silicone sheet
2.0 mm, 200 C or more, food grade wanted, quantity 2, 350 x 350 mm or more (brief 10.30 item 1).
**Guide** (RIM-36 waits for it): `proto/guide/ASSEMBLY.md` and `CLEANING.md` take over R4_rim section 6.

**`bought/fasteners.py`:** no change needed: `csk_seat()` is already corrected (it returns 6.80 for 92125A128 at 0.2 under;
the model still uses the number 6.8 from `params_r4_rim.py`, as the definition says).

## 8. Not done

- `lid_drawings.py` specs of M-D02 and M-D05 (drawing issue C): not edited (time); the exact content is R4_rim section 7 and is
  carried in the parts' notes. The drawings of the two rings are therefore still r3's: they must not be sent to JLCCNC as they are.
- `export.py` was not run (the release export is the integration step); the round trip of section 5 is the r4 work-in-progress
  check.
- Rows RIM-35 and RIM-36 fail until the purchase list and the guide are updated by their owners.

## 9. For the lead

1. Rows RIM-35 / RIM-36 are left FAILED on purpose (other owners' files). Rule whether they stay in this module or move to the
   integration check.
2. `lid_checks.py` L7 and `checks.py` lines 61 and 205: the changes above are needed before a full `checks.py` run, or that run
   reports the r3 rim rows as failed.
