# P1 printed test version ("proto print"): definition

2 December 2026, lead engineer. Binding for every engineer of this round. Numbers in section 2 are also in
`proto/cad/p1/fdm/tools.py` (`RULES`); if the two differ, this file wins and the lead corrects the code.

## 1. What the founder asked, and what was answered

The founder (2 December): before buying the machined and sintered parts he prints **every custom part on his own FDM printer** to
test fit and function with fake smoke. The parts must be adjusted for FDM (threads drawn in the model, tolerances), any support a
part needs must be **designed into the model**, and it must work first try: easy to assemble, strong, functional. He buys the
off-the-shelf parts and the two circuit boards. One file `BUILD_PROTO.md` (what to buy for the test first), one folder with ALL the
STL files.

His answers to the lead's three questions:
- **Printer bed 350 mm class or larger**: the two rim rings (329 and 304 mm) and the dome (281 mm) are printed whole, no joints.
- **PLA only.** No PETG, no TPU: no soft printed part, no part that relies on a tough or springy plastic.
- **The glass dome is a solid printed dome** (3 mm, one piece).

## 2. Rules

**2.1 Printer and slicer that every file is drawn for.** PLA, nozzle 0.4, line width 0.45, layer 0.20 (every layer), three walls,
five top and five bottom layers, infill 25 %, wall generator "Arachne" (the default of today's slicers), **the slicer's supports OFF**,
no raft, no brim unless the part's row says so. Usable bed 350 x 350: no part larger than 335 x 335 in plan.

**2.2 One STL per part, in its print position.** Lowest point on z 0, centred on x = y = 0, designed supports included as separate
bodies in the same file. Identical pieces: one file, the quantity is in the table.

**2.3 What may be printed without support (measured by `fdm/printcheck.py` on the STL, layer by layer):**
- faces up to 45 degrees from the vertical (the checker allows one layer height + 0.05 of overhang a layer, about 51 degrees);
- a single unsupported step (ledge) of 0.6 mm or less in one layer;
- bridges of 10 mm free span or less, flat, held at both ends, **never a functional face** (a bridge's underside sags up to 0.3).
  **No ring-shaped bridge:** a slicer lays all bridge lines of one region in one direction, so a ceiling between two round walls is
  bridged ALONG the ring in places. A bridged region is bounded so that its short span is the only way across (sectors of 20 degrees
  or less between radial walls), or it is carried on fins. `fdm/slicecheck.py` measures the bridge lines the slicer really draws:
  no line may have more than 15 mm of air under it;
- holes with a horizontal axis up to dia 6 round; larger ones get a 45 degree roof (teardrop);
- no wall under 0.9 (two lines) in the part; no pin under dia 3; no gap under 0.3 in plan between faces that must stay apart;
- a 0.4 x 45 degree chamfer on the bed-face edge of every fit, bore and thread start (the first layer squashes outward);
- R0.5 or more in every loaded inside corner (PLA is notch-sensitive);
- heights of functional steps are multiples of 0.2 from the bed where the design allows it.

**2.4 Designed supports.** First choice: reshape (a 45 degree roof or chamfer, a different print position, a part absorbed into its
neighbour). Where a face still hangs: a designed support, a separate body in the STL, that
- stands on the bed wherever possible (never fused to the part);
- ends **0.2 below** the face it carries (one empty layer, on the layer grid) and keeps **0.3 or more** in plan from every wall it
  passes;
- carries the face on fins 0.5 thick (one line) at 2.5 pitch or closer, with **toothed tops** (teeth 1.0 long, 1.5 apart: 40 % of the
  fin's length touches) so that it lets go;
- comes off **in pieces a hand can pull**: each piece has its own tab and no more than about 1,000 mm2 of face over it (a large web is
  cut into sectors); by hand or with flat pliers, without touching a functional face. Where it cannot stand on the bed it stands on a
  hidden, non-functional face of the part with the same 0.2 gap under its foot strip (ruling 14);
- is drawn orange in the part's picture and has one plain sentence in `remove` ("pull the web out of the dome by its tab").
Functional faces (seats, sliding faces, ball tracks, sealing lands, faces a fit is measured from) are top faces, upright walls or the
bed face. If one must lie on a support, the support's fins are 1.5 pitch or closer there and the hand-over says so.

**2.5 Fits (per side, between nominal surfaces of the printed parts).**
| Class | Gap | Where |
|---|---|---|
| free | 0.30 | parts that slide or turn in use: twist-lock lug and claw, bayonet ears in slots, bolt in its guide, button in its hole, pilot bore on the hub's register (0.25) |
| locating | 0.20 | put together by hand once, must not be tight |
| to a bought part | 0.30 | board outlines, pack, motor body; screw passes: M3 dia 3.5, M2 dia 2.5 |
| press | crush ribs only | three or more ribs 0.8 wide, 0.15 into the mating face, 30 degree lead-in; never a plain interference |
| in z | 0.2 steps | a z gap that matters is 0.2 or more and a multiple of 0.2 |
Both parts of a printed pair vary by about +-0.15; the gaps above are what makes them go together first try. A fit that is tighter in
r4 (a machined part) is opened to its class here; a fit that is already wider in r4 is left alone.

**2.6 Threads.**
- **The hub / nut thread is printed** (hub outside, nut inside), thread axis upright in both prints: major dia 87.6 as r4, **pitch 3.0,
  depth 1.0, flanks 45 degrees, crest and root flats 0.5**, the nut's thread = the hub's thread moved 0.50 outward in radius (flank gap
  0.35; ruling 36: 0.35 / 0.25 closed when both parts print 0.15 fat). 45 degree lead-in on both, 2 full turns or more engaged at every dome stack. Proof: the nut model turned along the helix in
  12 steps of one turn overlaps the hub by 0 and never comes nearer than 0.3; with both parts' flanks grown 0.15 it still turns.
- **Small threads are not printed.** Where the boss allows (wall 1.6 or more round the hole): a brass heat-set insert from the buy
  list (M3 McMaster 94459A130: hole dia 4.1 x 5.8; M2 94459A120: hole dia 3.3 x 4.0; 0.5 x 45 lead-in). Else the screw cuts its own
  thread in a plain hole: M3 dia 2.7, M2 dia 1.75, M4 (ball plunger) dia 3.6, depth 6 / 5 / 6 or more where the stack allows, hole axis
  upright as printed, three walls round it.
- **Only fasteners that BUILD.md already buys** (same McMaster numbers; quantities may change). A new fastener needs the lead's yes.

**2.7 PLA.** E 3300 MPa. Design stress 20 MPa in the plane of the layers, 8 MPa across them. Strain in a part that is bent once at
assembly 1.8 % at most, bent in use 1.0 %, held bent for good 0.3 % (PLA creeps and is brittle). A spring arm lies in the bed plane
so that it bends within the layers. PLA softens at 55 C: the test is cold; the part round the motor gets the note "ten minutes at the
highest speed at most".

**2.8 No soft part.** No silicone, sponge, tube, cord, tape, grease-as-seal or sealant is needed to assemble the printed version: it
goes together dry and comes apart again. Each r4 soft part is absorbed as a rigid land on a printed neighbour or left out (section 4).

**2.9 Stay true to the real unit.** The test is worth making only if it tells the founder about the real thing: same part numbers,
same outside shape where hand and eye meet it, same assembly order, same bought parts in the same places. A part is changed only
where FDM or PLA cannot do what the real part does, and each change is one line in the part's `differs` ("what differs from the real
part and why"). Absorbing a part into its neighbour is allowed where the real part exists only for a reason that PLA does not have
(steel sleeves against creep, a heat spreader) or where it makes both print flat.

## 3. Packages, owners, files

All new code lives in `proto/cad/p1/fdm/`. **Nobody edits the r4 model** (`proto/cad/p1/*.py`, `params*.py`): it is the released
design. A package builds its printed parts by calling the r4 builders (in its own process it may override r4 parameters before
building) and by cutting, adding and replacing geometry on the results.

| Package | Module (owner edits only this, its hand-over and its files under `fdm/out/`) | Parts |
|---|---|---|
| hubnut | `fdm/pkg_hubnut.py` | M-H01 hub, M-H02 clamp nut |
| drum | `fdm/pkg_drum.py` | M-FW01 lower drum, M-F02 pilot sleeve, M-S01 column sleeves, M-F04 plunger plugs, M-F05 screw caps, M-F01 inlet guard |
| top | `fdm/pkg_top.py` | M-T01 drum top, M-T02 motor hat, M-FW02 fan wheel, M-FW03 hub cup, M-FW05 clamp ring |
| head | `fdm/pkg_head.py` | M-G01 base, M-G02 cap, M-G03 button, M-G05 spreader plate, M-G06 light tray, M-G07 USB cover, M-G08 window segments, M-G09 latch bolt, M-S02 floor spacers |
| rim | `fdm/pkg_rim.py` | M-D01 dome (printed), M-D02 seat ring, M-D05 top ring |
| cart | `fdm/pkg_cart.py` | M-C01 cartridge cap, M-C02 nozzle ring, M-K01 basket, M-C10 filter frame, M-C11 top grid |
| tools | `fdm/pkg_tools.py` | M-X06a hub spanner, M-X06b nut key, M-X10 practice block, M-X20 fit test (new) |

Lead's files (nobody else edits): `fdm/tools.py`, `fdm/printcheck.py`, `fdm/slicecheck.py`, this definition, later `fdm/integrate.py`
and `fdm/release.py`. Not printed in this round: the cartridge-making jigs and the gasket templates (no filter, no gasket in the test).

**Interfaces between packages: one side is the master and keeps the r4 faces; the other side adapts to the r4 numbers.** So nobody
waits for a neighbour's new shape. A master may change its side only to make it printable, only in the direction that widens the gap,
and writes the change into its hand-over ("Interfaces I changed").

| Interface | Master (keeps r4) | Adapts |
|---|---|---|
| Dome hole, clamp faces: hub flange underside, nut top cone and collar, hub sleeve | hubnut | rim (the dome carries every land that replaces G1, G2, G6, S7) |
| Twist-lock: lugs, tongues, ball track, ramps, detent flanks, posts, stop flanks, register dia 72.50 | hubnut | drum (claws, feet, bosses, bore) |
| Nut's bayonet slots for the cartridge cap's ears | hubnut (it sizes slots AND ears for PLA and writes both down) | cart, after hubnut is finished |
| Nut's key posts, hub's spanner seats | hubnut | tools, after hubnut |
| Hub bore, nut, glass against cap, cartridge, basket | hubnut, rim (r4 faces) | cart |
| Drum halves: joint face z 17.0, four columns at r 51.2, screws from below, seam | drum (it decides sleeves and pockets and writes them down) | top, after drum |
| Pilot bore over the cap's chimney | cart keeps the chimney r4 | drum only widens |
| Drum top's neck top z 37.0, four insert holes at (+-16.0, +-26.5), neck r 35.2 | top | head |
| Boards, motor, pack, cable, screws, inserts, plungers | the bought part (r4 models in `bought/`, `boards.py`) | every package |

## 4. Soft parts and other things of r4 that the printed version leaves out

| r4 item | In the printed version | Owner |
|---|---|---|
| S1 pan seal 2.0 under the seat ring | the seat ring's underside is flat down to the seat plane z -73.0 (the recess is filled); screw heads sunk in counterbores | rim |
| S2 seat gasket, S3 edge tube | the dome has a flat foot that sits on the seat ring and is centred in the gland wall with the locating gap; 0.2 under the top ring | rim |
| G1 hub gasket, S7 spring tube, G2 nut gasket, G6 collar band | lands on the dome round its hole: the hub's flange and the nut clamp PLA on PLA; the hole centres the sleeve with the locating gap | rim |
| S4 six pads under the nozzle ring | rigid rests; the ring keeps 0.3 to the dome | cart |
| S5 basket cord, G11 cartridge lip, pleat pack, carbon, mesh | left out (no filter in the test); the basket still snaps on, the frame still drops in | cart |
| Four sponge pads under the hat, thermal pad and paste | left out; hard stops where the pads were, so that heights stay | top |
| Guard's silicone ring | left out; the guard seats on the recess | drum |
| Sponge disc, silicone ring, 8 silicone discs, foil tape in the head | left out; lands so that heights stay | head |
| Sealants, thread glue, paint | none | all |

## 5. Baseline for each package (the engineer may improve on it and says why)

**hubnut.** Hub: sleeve down, top up, so that the ball track, ramps, detent flanks, tongue tops and lug tops are top faces; designed
support rings under the flange and a fine support under each lug (its underside is the twist-lock's seat). Register, lugs, tongues as
r4. The printed thread of 2.6. Lock: the M3 dog-point set screw cuts its thread in a dia 2.7 hole in one lump. Nut: thread axis
upright; the L-slots' roofs as 45 degree roofs where they would hang; **the bayonet for the cap is sized for PLA: ears much wider than
r4's 2.0 mm (aim 6 to 8 mm), entry legs to match, seat faces and angles as r4**; key posts stout enough for PLA (dia 5 or lugs).
**drum.** Lower drum right way up (skirt edge on the bed, foot tops are top faces, the lug channels' roofs at 45 degrees, a low
support under each foot, a designed support under the deck), or upside down if that is cleaner: the engineer compares and decides.
Pilot bore dia 73.0 on the register. Column sleeves and their crush ribs: absorbed as solid PLA columns with dia 3.5 screw passes
unless the engineer keeps them for a reason. Plungers cut their thread in dia 3.6 holes; bosses three walls thick.
**top.** Drum top right way up on its column ends with a designed support web under the skin (the outside is the seen face: top
layers); M3 inserts in the columns and the neck top as r4. Hat: screw passes for the motor, the fan board's M3 screws cut their
thread. Wheel, hub cup and clamp ring: one printed wheel if the three-piece build cannot be made sound in PLA; shroud kept, its
free spans closed to 10 mm or less.
**head.** Cap printed top face down (the seen face on the bed). Button: a rigid floating button held under the plate (no membrane),
0.3 in its hole, resting just over the switch. USB cover: a rigid push-in plug. Latch: the spring tongue redrawn to the PLA strain
limits or a separate PLA spring. Floor spacers absorbed. Tray and segments as r4 with walls of 0.9.
**rim.** Rings printed whole: seat ring underside down, top ring seen face down with its bosses up; the 12 rim screws cut their thread
in dia 2.7 holes in the bosses. Dome: one piece, outside as the glass (sphere R 172), convex up on its flat foot, a designed support
web inside wherever its underside is flatter than 45 degrees, that pulls out in one piece. The seat ring also as a second file trimmed
to dia 318 for printers with a 320 mm deep bed.
**cart.** Cap, nozzle ring, basket, frame and grid as r4 with FDM fits; the cap's ears as the nut's hand-over sizes them; slot tops in
the basket as 45 degree roofs; snaps within the PLA strain limits (or a twist/friction hold).
**tools.** Spanner and key in PLA, thick (5 to 6 mm), shaped to the printed hub and nut. Practice block for the inserts. **M-X20 fit
test, printed first:** one small pair that carries a short piece of the hub/nut thread at a small diameter, a dia 20 pin in a dia 20.4
hole and in a dia 20.6 hole, an M3 and an M2 insert hole, an M3 and an M2 self-cut hole, and a twist-lock style lug-in-slot; with one
sentence each on how it must feel.

## 6. What a package delivers

1. `fdm/pkg_<name>.py` that builds its `FdmPart`s (see `fdm/tools.py`) and runs
   `bash -c "ulimit -v 4500000; timeout 1500 python3 fdm/pkg_<name>.py"` to the end with **0 FAILED**: every STL passes
   `printcheck` (no island, ledge, slope or bridge over the limits) and slices in PrusaSlicer; a part without designed supports also
   passes the slicer's own support test.
2. Its own check rows in the same run (appended to `fdm/out/<name>_report.txt`): every fit of its parts with each other, with the
   r4 master faces and with the bought parts, measured on the solids (gap against the class of 2.5; overlap 0 except declared crush
   ribs); the motion checks that apply (thread turned, bayonet path, twist-lock path, snap travel) in steps, 0 overlap; PLA stress or
   strain of every arm, lug, ear, snap and thread against 2.7.
3. A picture of every part in print position (written by `run_package`), looked at; extra pictures of supports from below where
   they hide.
4. `proto/docs/proto_print/HANDOVER_<name>.md`, short: per part a table (what differs from r4 and why; print position; designed
   supports and how they come off; fits with numbers), "Interfaces I changed", "Assembly: what the founder does differently from
   BUILD.md" (numbered lines the lead can paste), "Not checked / open for the lead".
5. Commits after every finished part (only its own files), a line in `proto/docs/proto_print/LOG.md` at start, at each commit and at
   the end.

## 7. Integration and release (lead)

`fdm/integrate.py`: all printed parts from `fdm/out/brep/` with the bought parts and boards of r4 in one assembly: overlap of every
pair, the gap of every interface of section 3, the motion paths across packages. Then an independent audit with three lenses
(printability and supports; fits and assembly order; PLA strength), corrections, and `fdm/release.py`: numbered STL files in
`build_proto/stl/`, the zip, the print table, `BUILD_PROTO.md`.
