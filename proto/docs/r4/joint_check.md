# Independent check of the r4 joint package (twist-lock, fresh-air inlet, drum columns, collar inserts)

30 November 2026. Checked by an engineer who did not design or model the package. Yardsticks: the founder's notes
(`HANDOFF.md` section 1), brief 10.15 to 10.35, `R4_joint.md` revision B, and `R4_head.md` section 7 (collar inserts).
Evidence: the model's own solids (`proto/cad/p1`, built fresh), the STEP files written and read back, and my own scripts and
pictures in `proto/docs/r4/check/joint/` (scripts `vj_*.py`, results `vj_*.txt`, pictures `png/vj_*.png`). The modeller's
hand-over and check rows were tested, not trusted. Nothing in the model, the parameters or the package's documents was changed.

**Words.** "(est.)" = an estimate. "UNCONFIRMED" = nobody has checked it. Angles: counter-clockwise from +x seen from
above (+y is the back). z = 0 is the glass's outer surface at r 46. "Locked" = the drum turned home.

## 0. In plain words

- The thin tabs are really gone. The hub's three lugs are solid aluminium 3.00 mm thick, the drum's feet are 3.00 mm of
  nylon, every loaded section I cut is inside its stress limit when the lid is lifted or pushed sideways with 50 N.
- **Three things do not work yet and must be fixed before ordering:**
  1. **The two drum halves are not held sideways against each other.** The column screws clamp only metal (on purpose), so
     the drum top can slide 0.15 mm on the lower drum (measured on the solids). That alone is more than the whole
     rigidity allowance of brief 10.33 (0.10 mm at the head's top up to 13 N). Fix: crush ribs in the four sleeve holes.
  2. **The stop blocks touch the lugs over 3.0 to 3.6 mm2, not 10.5 mm2.** A hard twist of 5 N m on one block gives
     about 25 MPa in the nylon (limit 12). Fix: sharper edges on the stop faces.
  3. **The fan wheel's back plate is 0.90 mm from the thicker drum-top skin** (the modeller found it; I confirm it): it
     can rub at the worst tolerances. The lead must rule.
- Smaller faults: the three plunger plugs are not held (they can fall into the fan), and five thin walls break the
  process rules (catches 0.6, sleeve rim 0.4, hub 0.73 over the spring groove at the ramp ends, plus the two the modeller
  listed), and six aluminium slivers 0.1 mm thick sit at the lug flanks.
- The fresh-air path keeps its areas; the STEP files read back clean; the collar and column inserts sit in walls of
  2.2 mm or more and every insert, plunger and screw can be reached by its tool.

## 1. The founder's notes and the rulings: met or not

| Note / ruling | Status | Evidence |
|---|---|---|
| "Tabs from the lower lid are absolutely gonna break; super rigid" (10.17.1: engaged sections 3.0 or more, roots R1.0 or more) | **Met** for the sections and the lift/side loads; **partly** for the stop (finding F3) | Lug 3.000, foot 3.000, post 2.40, thick wall 2.50 at all three blocks (`vj_measure.txt`); stresses section 3 |
| Rigid, no play when locked (10.17.2, 10.28.1, 10.33: 0.10 mm at the head's top up to 13 N, 0.17 at 20 N, 0.20 at 50 N) | **Not met** | Pilot fit 0.050 all round (as designed), but drum top free to slide 0.15 mm on the lower drum and to turn 0.17 deg (`vj_halves.txt`; F1) |
| "Twist fit that is not too hard to twist apart" (10.17.3, 10.28.1: 1.0 N m at 20 C, 1.3 dry at 100 C) | **Partly / UNCONFIRMED** | Geometry that sets the torque checked on the solids (ball pushed in 0.59 on the flank, 0.71 on the track, stop play 0.0875); the torque itself rests on the plunger's UNCONFIRMED data and estimated friction |
| Detent, hard stop, one position only (10.17.3) | **Met** (geometry) | Package rows J7/J8 re-run; drum set down at wrong angles stays high (section 3.6); stop faces meet at locked (least distance 0.000) |
| "Make this gap that lets air in more intentional" (10.17.4) | See pictures, section 3.8 | `png/vj_inlet_*` |
| Fresh-air areas kept (10.15, 10.17.4) | **Met** | Smallest cylinder section between r 42 and 60 on the solids: 17.40 cm2 at r 43 (named 17.15 at r 42); skirt edge z 0.300 all round; sleeve outer r 37.0 (annulus entry 12.41) (`vj_flow.txt`) |
| "Heated inserts instead of trapped nuts at the exhaust lip; the exact one in the BOM" (10.18.3, 10.23.1) | **Met** in the model | 4 + 4 inserts titled McMaster-Carr 94459A130 (BP-70); holes 4.0 x 5.0; nylon round each 2.20 (columns) and 2.25 (collar); 1.20 under the collar holes; no nut, no slot (`vj_measure.txt`) |
| No visible fasteners (10.18.1) | See section 3.8; **not met** for the plugs if they fall out (F4) | `png/vj_seam_*`, `png/vj_*below*`, `png/vj_collar_*` |
| Exact fasteners in the STEP (10.18.4) | **Met**, except the plunger (UNCONFIRMED data, not in `bought/fasteners.py`, as the hand-over says) | Titles and materials of BP-16, BP-70, BP-72 |
| Structurally sound, no wall under the process minimum (10.15) | **Not met** at five places (F5, F6) | Ray-cast wall map (`vj_measure.txt`, section "wall thickness") |
| Height 127.60 nominal, 133.0 at most with the design glass (10.15) | **Met** | `python3 params.py`: nominal 127.60, 132.50 with 3.0-3.2 glass; the joint keeps the r3 chain (seat on the lug undersides, printed drum faces) |
| Drum-top skin 1.8 from r 28 to 36, neck foot R3.5 (10.32.3, 10.28.5) | **Met** in shape; **wheel clearance not met** (F2) | Skin z 25.05-26.85 (1.80) from r 31.5 to 35.9; torus face R3.5 at the neck's foot; wheel 0.904 away |
| STEP round trip (task, HANDOFF 2) | **Met** | 19 parts, 0 FAILED (`roundtrip.log`); M-T01's read-back volume differs by 15.3 mm3, but the boolean difference both ways is 0.000 mm3 and the face count is the same (241): an integration artefact, not a change of shape |

## 2. Findings

(filled in below)

## 3. What I verified as correct

(filled in below)

## 4. Verdict

(filled in below)
