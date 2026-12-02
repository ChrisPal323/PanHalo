# Audit "fit": fits and assembly of the whole printed lid (job A-fit audit, 2 December)

Lens: do the printed parts go together, in order, with fingers and the listed keys, and stay together; do they come apart again.
I designed nothing of this. Every number below is measured by my own scripts on the assembled solids in `proto/cad/p1/fdm/out/brep/`
(BREPs of 08:06 to 20:12) and on the r4 bought parts as solids (`proto/cad/p1/out/step/P1_BP-*.step`, `P1_M-E0*.step`, placed as
in r4), unless the line says "(est.)" or "hand-over". Scripts and raw results in `proto/cad/p1/fdm/out/audit_fit/`:
`a1_pairs.py` -> `a1_pairs.jsonl` (127 pairs: overlap mm3, smallest distance and where), `a2_paths.py` -> `a2_paths.jsonl` (the
paths in steps), `a3_stacks.py` -> `a3_stacks.txt` (probes along screw and insert axes).
Method notes: the hub and nut threads make the distance tool very slow, so the hub is cut to z > 0.6 (above its thread) for the
drum and sleeve, both are cut to r < 41 (inside the thread) for the cap and frame, and the nut to r > 44.8 for the drum and the
nozzle ring; the thread itself (hub x nut) is NOT re-measured here (hubnut's THR rows). "Distance 0, overlap 0" is a seat.

**Verdict:** the printed parts go together in BUILD.md's order with the listed keys and come apart again: every interface of
definition section 3 measures at its class, every path tried is free (0 mm3 except the snaps, the sprung bolt and the stops that must
hold), every key reaches its screw, every screw has its thread and keeps clear of its hole's floor. Findings: 0 BLOCKER, 1 MAJOR
(no crush-rib sample in the fit test), 7 MINOR (stale whole-lid report and its misplaced lock screw, three loose parts, conflicting
texts).

## Findings

| id | severity | part (package) | what | evidence | proposed correction |
|---|---|---|---|---|---|
| A-fit-1 | MAJOR | fit test M-X20a/b/c (tools), every press fit (drum, top, head, cart) | The lid has ten press fits made with 0.15 crush ribs (pilot sleeve, 3 plugs, 4 screw caps, hat, shroud on 11 tenons, keeper, USB plug, 3 window segments, top grid), and the fit test has no crush-rib sample. A printer that prints 0.15 fat doubles every crush (0.15 -> about 0.30 at the rib), and the founder learns that first on the hat (pressed through the motor-side flange) and on the shroud (33 ribs, then staked: it cannot be undone). | Measured rib overlaps in the assembled solids: sleeve 0.673, plugs 0.876, caps 1.537, hat 0.284, shroud 1.517, keeper 0.134, plug 0.132, segments 0.872, grid 0.234 mm3 (a1_pairs.jsonl). The fit test's features (HANDOVER_tools "What it is", rows FIT-01 to FIT-14): thread, pins in 20.4 and 20.6, lug in slot, inserts, self-cut holes; no rib. | Add to M-X20c one boss with a hole and three crush ribs of the definition's form (0.8 wide, 0.15 into a pin, 30 deg lead-in), to take the M-X20a pin; feel line: "pushes on with a thumb, does not fall off when turned over; if it needs a tool: -0.05". |
| A-fit-2 | MINOR | whole-lid report (lead, integrate.py) | `integrate_report.txt` (18:50) is older than six released solids (basket 19:24, grid 19:47, hat 20:10, wheel and shroud 20:11, drum top 20:12) and still declares "M-FW02 x BP-50 3.716 mm3: the cup's six crush ribs", which no longer exist. The released files have no whole-lid run behind them. | File times in `fdm/out/brep/`; report line C. My own run on the current solids: wheel to motor 0.010 (the bell face under the cup floor), no overlap (a1_pairs.jsonl). | Run integrate.py again on the released solids before BUILD_PROTO goes out. |
| A-fit-3 | MINOR | whole-lid report (lead) / lock screw (hubnut) | The whole-lid check places the r4 lock screw at r 42.9, but the printed nut's hole is at r 42.1 (hand-over): the screw it checks sits half in the lump's plastic (11.4 mm3, 32 % of the screw, passed as "fastener in its hole") and does not reach the hub at all (overlap with the hub 0.000 mm3). The lock (dog in the hub's notch) is therefore not checked by the whole-lid run. | a1_pairs.jsonl: lock screw x nut 11.432 mm3, x hub 0.000; r4 screw axis r 42.9 at 240 deg (a3_stacks.txt). On the printed solids the lock itself is right: the nut's lump hole at 240 deg (dia 2.7) has a hub notch over it, 0.000 mm3 of hub in the dog's place (dia 2.0, z -7.1 to -6.0); at the other two lumps (10, 110 deg) 2.19 and 2.07 mm3, as expected (one lump meets a notch) (a3_stacks.txt). | Place the dog-point screw at the printed hole (r 42.1) in integrate.py, so that row C measures the real lock. |
| A-fit-4 | MINOR | hubnut, rim, tools hand-overs (texts) | Three hand-overs give three ways to tighten the nut: hubnut line 4 "hold the hub with the spanner from above (lid on its side, or a second person)"; rim line 11 "tighten the nut by hand only, firm, not with a pull on the key"; tools line 5 (ruling 43) lid upside down on the spanner, key from above in short strokes until the dome no longer turns on the flange. | HANDOVER_hubnut "Assembly" 4; HANDOVER_rim "Assembly" 11; HANDOVER_tools "Assembly" 5; LEAD_NOTES 43. | BUILD_PROTO takes tools line 5 only; hubnut line 4 and rim line 11 are struck. |
| A-fit-5 | MINOR | head (text) | Head assembly line 3 says for the four M3 x 8 into the neck's brass inserts "if one has gone slack, one eighth of a turn"; ruling 31 keeps "one eighth" for self-cut threads only (into an insert: "until the head sits again"). | HANDOVER_head section 3 line 3; LEAD_NOTES 31, and since 21:10 ruling 74 (no extra part-turn on any screw). | Line 3: "...if one has gone slack, turn it until the head sits again, then stop". |
| A-fit-6 | MINOR | filter frame M-C10 with the top grid (cart) | The empty frame lies loose in the basket: it can rise 0.95 to 1.0 before its ring meets the cap's roof (flange 0.05 over the basket ledge as modelled, 0.05 left at +0.9, contact at +1.0, at r 68.1, z -21.0), and 0.50 sideways at the cup. With no filter pack in the test it weighs about 19 g (est.) and sits in the air path: it will knock when the lower lid is shaken and may buzz in the flow. r4 floats 0.40 (cart hand-over). | a2_paths.jsonl path lift_frame (0.5: 0.45; 0.9: 0.05; 1.0: 14.8 mm3); a1: frame to cap 0.500, flange to ledge 0.050. | Accept for a fit test, and say it in BUILD_PROTO ("the empty frame may knock; that is expected"), or give the frame's ring three printed bumps 0.7 high on its top so that it keeps 0.25 to the roof. |
| A-fit-7 | MINOR | nozzle ring M-C02 (cart) | The ring is loose: no snap bead (left out) and no pads; it rides 0.30 sideways on the cap's land and lifts about 0.75 before its ribs meet the dome. BUILD.md step 29's check "it does not rock" cannot hold; it rattles when the lower lid is shaken. | a1: ring to land 0.30 (RNG-02 says the same), to the dome 0.700; a2 lift_ring: 0.6: 0.158, 0.7: 0.068, 0.8: 1.10 mm3 (at r 72.6, z -13.1). | BUILD_PROTO step 29 replaced by cart lines 4 and 5 with one sentence: "the ring is loose on purpose in the printed lid; it rattles a little". |
| A-fit-8 | MINOR | inlet guard M-F01 (drum) | The guard lies 0.03 over the sleeve's step and its pips are 0.20 under the drum's ceiling: it has 0.23 of free lift (0.2 lift: pips touch at z 10.9; 0.3: 4.2 mm3). With the fan pulling air up through it, a 1.2 g disc (drum hand-over) is lifted onto its pips and may buzz; nothing holds it. | a1: guard to sleeve 0.030 (z 9.03 / 9.0), to the drum 0.200 (z 10.7 / 10.9); a2 lift_guard. | Accept (the pips stop it); or pips 0.2 taller so that the guard is held between the sleeve step and the ceiling with 0 gap (the drum's pips stand on the printed guard anyway). |

## Verified and found right

### Interfaces of definition section 3, nominal, on the solids (a1_pairs.jsonl)

| interface | measured | class / expected | verdict |
|---|---|---|---|
| hub flange underside on the dome's land (M-H01 x M-D01) | distance 0.000 at r 53.7, z -0.84; overlap 0.000 mm3 | clamp face, seat | right |
| nut top cone under the dome's land (M-H02 x M-D01) | 0.000 at r 61.9, z -9.22; 0.000 mm3 | clamp face, seat | right |
| hub register dia 72.50 in the pilot sleeve's bore (M-H01 x M-F02) | 0.250 (r 36.25 / 36.50, z 3.3) | free, 0.25 for the register | right |
| hub lug undersides on the drum's feet, locked (M-H01 x M-FW01) | 0.000 at z 5.30; 0.000 mm3 | the twist-lock seat | right |
| nut and dome to the lower drum, locked | 5.50 (nut collar top z -0.6 to boss face z 4.9); 3.15 (dome) | clear | right |
| cap ears on the nut's dip floors (M-C01 x M-H02, nut inside r 41) | 0.000 at z -11.2; 0.000 mm3 | seat | right |
| cap chimney to the hub's well (M-C01 x M-H01, hub inside r 41) | 0.700 (r 34.75 / 35.45, z -6.7) | ruling 49: 0.70 | right |
| cap chimney to the pilot sleeve / to the lower drum | 1.050 (z 5.3) / 2.650 (chimney top z 8.25 to the drum at z 10.9) | pilot bore only widens | right |
| nozzle ring to the dome / on the cap's rests / to the nut | 0.700 (rib top, r 71.2) / 0.000, 0 mm3 (rests) / 10.2 | ruling 50: 0.70 at home | right |
| basket nubs to the cap's V groove / basket to the dome | 0.028 at r 72.5, z -26.0 (nub on the lower flank) / 7.18 | snap seat | right |
| frame to cap / frame flange over the basket ledge / frame to nut | 0.500 (cup to chimney bore, z 3.8) / 0.050 (z -31.55) / 1.70 | locating and over | right (rattle: see findings) |
| top grid in the frame's cup notches / grid to the cap | overlap 0.234 mm3 (the three ribs) / 0.590 | ruling 61 press | right |
| dome foot on the seat ring web / under the top ring | 0.000, 0 mm3 at r 143.7, z -69.8 / 0.200 (z -61.6 to -61.4) | seat / z 0.2 | right |
| top ring on the seat ring's wall tops | 0.000, 0 mm3 at z -61.4 | seat | right |
| drum halves at the joint face z 17.0 (M-FW01 x M-T01) | 0.000, 0 mm3 at z 17.0 | seat | right |
| fan wheel / shroud to the lower drum, to the drum top, to the hat, to the guard | 1.30 / 1.30 / 1.525 / 1.50 / 2.70 | rotating, clear | right |
| hat in the drum top's opening | 0.284 mm3 (three ribs) | press | right |
| shroud on the eleven tenons | 1.517 mm3 (ribs) | press | right |
| sleeve, plugs, caps in the lower drum | 0.673 / 0.876 / 1.537 mm3 | press | right |
| head base on the neck top (M-T01 x M-G01) | 0.000, 0 mm3 at z 37.0 | seat | right |
| head cap's pads to the base's lands | 0.020 at (19.0, 33.0, 41.2) | ruling 26: 0.00 to 0.05 | right |
| latch bolt: to the base (tongue preload) / in the cap's slot / over the neck | 9.03 mm3 (declared) / 0.200 / 1.60 | free 0.2 to the slot top, preload | right |
| head parts: plate on base; tray to cap / base; button seat; keeper ribs; button to keeper; plug ribs; segment ribs; segment to tray; plug to base; cap to neck | 0 seat; 0.30 / 1.03; 0 seat at r 11.9, z 54.0; 0.134 mm3; 0.30; 0.132 mm3; 0.872 mm3; 0.40; 0.40; 3.70 | as hand-over | right |

### Bought parts against the printed parts (r4 positions; a1_pairs.jsonl)

| pair | measured | verdict |
|---|---|---|
| motor on the hat's seat z 28.3 / bell face under the wheel's cup floor / motor to the drum top / leads to the hat's slot | 0.000, 0 mm3 / 0.010 (seat) / 10.9 / 0.20 | right |
| fan board (r4 height 30.6) to the hat posts / pilasters / head base | 0.10 / 0.30 / 0.90: with the printed board 0.1 lower (top hand-over) 0.00 seat / 0.20 / 1.00 | right |
| motor screws: head to the hat's countersink / thread in the motor base | 0.007 / 25.8 mm3 in the motor (its thread) | right |
| drum column screws: head on the drum's seat z 13.3 / to the drum top's insert hole / to the cap M-F05 | 0.000, 0 mm3 / 0.55 / 0.20 | right |
| head screws M3 x 8 with washer: washer to the base's boss top z 40.8 / to the drum top's insert hole / to the plate | 0.03 / 0.55 / 5.76 | right |
| head board on the four posts z 50.9 / to the cap / tray / button nub / keeper / bolt / plug | 0.000 seat / 0.447 / 0.03 / 0.20 / 0.35 / 1.00 / 0.65 | right |
| pack on the plate / to the base / to the board | 0.06 / 0.26 (corner, below the pack's underside) / 0.49 | fits its pocket (loose by ruling 72) |
| tray screws: head on the tray's seat / to the base / to the cap | 0.000 / 0.65 / 0.45 | right |
| ball plungers: in the drum's bosses / ball on the hub's track, locked / to the plug | 55.9 mm3 (self-cut, 17 % of the plunger) / 0.000, 0 mm3 / 0.31 | right |
| rim screws: head to the seat ring's countersink / in the top ring's bosses / to the dome | 0.014 / 55.0 mm3 (self-cut) / 1.6 | right |
| cables and plugs through the base and neck: head cable, supply wires, fan board plugs, pack wires, J3 link | base 0.80 / 0.31 / 0.45 / 0.00 (touch, no overlap) / 2.30; neck 0.90 / 2.19 / 1.79 / - / 11.3 | pass their slots |

### Paths across packages, in steps (a2_paths.jsonl; the logs a2_part1.log, a2_part2.log, a2.log)

| path | steps | worst overlap | smallest distance while moving, and where |
|---|---|---|---|
| upper lid (lower drum, pilot sleeve, guard, plugs, caps, wheel, shroud) lowered at the entry angle 30 deg from dz +10 to -0.4, then turned 30 -> 0 deg clockwise at dz -0.2 (mid float), and at dz 0 and -0.4; against the hub (above its thread) and the nut (outside r 44.8) | 9 lowering + 10 + 4 + 4 turning | 0.000 mm3 at every step | lowering: 0.25 (sleeve bore on the register) from dz +1.0 down; turning at dz -0.2: 0.20 (foot under the lug, z 5.1) from 18 to 3 deg, 0.25 (register) before; at dz 0 the feet slide on the lug undersides (0.000, a seat, no overlap); at 0 deg the drum touches the hub at z 5.6 at dz -0.2 and -0.4 without overlap (it must rise to the seat there: the ramps and plungers) |

| cartridge cap (lid upside down) pushed up the nut's legs at -20 deg (dz -4 to +0.4), turned to 0 riding 0.4 high on the upper floors, dropped into the dips; against the nut and hub inside r 41 | 4 + 5 + 2 | 0.000 mm3; control: 2 deg past the lock, 3.37 mm3 (the dip's end holds) | chimney in the ring bore 0.192 all along (locating 0.20); ears ride on the floors (0.000, a seat); 0.052 at -2 deg (ear edge over the ramp's top). The turn into the lock is anticlockwise seen from above, as hubnut line 7 and BUILD.md 31 (clockwise seen from below) say |
| basket pushed straight up onto the cap from 4 mm below | 5 | 2.31 mm3 at dz -1.0, 2.25 at -0.5, 1.06 at -0.25, all at the nubs (r 72.8, z -26.4): the snap; nothing else touches | 0.30 at dz -2 (nubs to the skirt) |
| head cap (with button, keeper, plug, segments) lowered at 12 deg clockwise of home from dz +6, turned home anticlockwise; against base, bolt, neck, pack | 4 + 4 | 0.000 mm3 for every part but the latch bolt (25 to 55 mm3: the bolt stands out as at rest; the cap pushes it in and it springs into the slot at home: a1 bolt to slot 0.20) | 0.279 lowering, 0.20 to 0.28 turning, 0.16 at -3 deg, 0.02 at -1 deg (the centring lands, ruling 26) |
| top ring over the dome onto the seat ring: 3 / 1 / 0.5 mm of arc (r 148) either side of the stop, and lowered from dz +8 and +2 at 3 mm | 10 | entry side (+): 0.000 mm3 at every step; the other side 154 to 1083 mm3 (the stop webs: it turns one way only, clockwise to the stop) | 0.40 at dz +2 (boss in its bay), seat 0.000 on the wall tops |
| loose parts lifted (frame with grid; nozzle ring; guard) | 4 + 4 + 3 | see A-fit-6 to A-fit-8 | frame 0.95, ring about 0.75, guard 0.20 of free lift |

### Which fit goes first when one side prints 0.15 fat (definition 2.5's +-0.15; read off the measured gaps above, not modelled as grown solids)

| fit | nominal gap | one side +0.15 | both +0.15 | in the fit test |
|---|---|---|---|---|
| head cap pads on the base's lands | 0.020 (a1; 0.02 at -1 deg on the path) | -0.13: binds | -0.28 | no (ruling 26: the founder files the lands; already ruled, not reported again) |
| basket nubs in the cap's V groove | 0.028 (a snap, it closes by design) | more snap force | more | no (snap force is the cart's row) |
| guard on the sleeve step / frame on the basket ledge | 0.03 / 0.05 in z (they rest) | sits higher | - | not a fit |
| upper lid on the hub: foot under the lug at mid float | 0.20 (a2) | 0.05 | -0.10 | lug 0.30 in slot (feel line 4); the drum's own proof with growth and sag: D-TL12 |
| cap chimney in the nut's ring bore | 0.192 (a2) | 0.04 | -0.11 | yes: the pin in the 20.4 hole (0.20) |
| pilot sleeve bore on the hub's register | 0.250 (a1, a2) | 0.10 | -0.05 | between the 20.4 and 20.6 holes |
| latch bolt in the cap's slot | 0.20 to the slot top, 0.30 a side | 0.05 / 0.15 | - | lug in slot (0.30) |
| nozzle ring on the cap's land; tray to cap; button in its hole | 0.30 | 0.15 | 0.00 | pin in 20.6 (0.30) |
| bayonet ears to the slot ends / bottom | 0.40 (hubnut BAY-02, not re-measured) | 0.25 | 0.10 | - |
So on the twist-lock path the first fit to bind is the drum's foot under the hub's lug at mid float (0.20), then the pilot bore on the register (0.25); on the cartridge path the chimney in the ring bore (0.192). Both are bracketed by the fit test's 20.4 and 20.6 holes: if the plate goes onto the pin in the 20.4 hole by hand, they go too.

### Walk through BUILD.md section 3 with the hand-overs' changes (a3_stacks.txt, a1, a2)

| BUILD step (as changed) | parts and bought parts there | key path / stack / hole | verdict |
|---|---|---|---|
| 4-9 inserts | drum top 8 x M3 (4 columns, 4 neck), base 4 x M2 | column holes dia 4.1 measured 4.0 to 4.1, to z 23.5 (the insert 4.3 ends at 21.3: 2.2 below); neck holes dia 4.1 to the floor z 31.2 (insert 37.0 to 32.7: 1.5 under it); M2 post holes dia 3.3 to the floor z 46.2 (insert 50.9 to 46.9: 0.7 under it) | right |
| 10-20 rim (no dry run, ruling 22) | seat ring, dome, top ring, 12 x 5a | 2.0 key from below through the seat ring: 0.000 mm3 in its way, 4 of 12 probed; pass dia 3.5; boss hole dia 2.8 to the floor z -61.8; the screw tip z -62.82: 1.02 short of the floor; head 0.014 from its countersink; holes coaxial at the stop (a2: the stop is at 0) | right |
| 24-26 hub, nut (lid upside down on the spanner) | hub, dome, nut | clamp faces seat 0.000 both sides | right (the thread itself: hubnut THR rows) |
| 27 lock (hubnut 5, 6) | 6a, 1.5 key | key path from below 0.000 at all three lumps; hole dia 2.7; at the assembled angle the 240 deg lump has a notch over it (0.000 mm3 hub in the dog's place) | right |
| 29-31 nozzle ring, cap (cart 4, 5) | ring, cap | path free (above); ring loose: A-fit-7 | right, with A-fit-7 |
| 48 basket with the frame | basket, frame, grid | snap at the nubs only; frame loose: A-fit-6 | right, with A-fit-6 |
| top 1-7 fan, hat, motor, wheel | wheel, shroud, hat, motor, 4 x 6b, 2 x 6c | hat ribs 0.284 mm3; motor on its seat 0.000; 1.3 key to the motor screws from above through the drum top 0.000 (4 of 4); pass dia 2.5; wheel cup floor on the bell 0.010 | right (wheel screw stack: ruling 71) |
| top 8, BUILD 54-56 fan board | fan board, 3 x 5d + 5e | 2.0 key from above 0.000 (3 of 3); post holes dia 2.7 through (no floor); board 0.1 lower than r4 puts each tip 0.1 deeper: thread about 3.4 in the post | right |
| 57-63 guard, sleeve, plungers, plugs | guard, sleeve, 3 x 5i, 3 plugs | plunger holes dia 3.5 to 3.6, screwdriver path from the deck side 0.000; ball on the hub's track locked 0.000; plug pin 0.31 over the plunger | right (guard: A-fit-8) |
| 64-65 close the drum | 4 x 5b, 4 caps | 2.0 key from below inside the skirt 0.000 (4 of 4); pocket dia 7.0 (head 5.5); pass dia 3.5; head seat z 13.3; joint face 0.000 at z 17.0; the screw ends at z 21.3 in the insert, 2.2 above the hole's end; cap 0.20 over the head | right |
| 66-69 head base on the neck | base, bolt, 4 x 5c + 5e | 2.5 key from above 0.000 (4 of 4); boss pass dia 3.5, top z 40.8; washer 0.03 over it as r4's stack; tip z 33.3: 3.7 of thread in the insert, 2.1 over the hole floor; bolt 1.60 over the neck | right |
| 70-74 board, pack, tray | head board, pack, tray, 4 x 5f | board on the four post tops 0.000; pack in its pocket 0.06 on the plate, 0.26 / 0.49 to base / board (ruling 72: paper towel); tray screw tip z 47.15: 3.75 in the insert, 0.95 over the hole floor | right |
| 75-77 cap with button, keeper, plug, segments | cap parts | path free except the bolt (pushed in by the cap, springs into its slot) | right |
| 78-80 upper lid onto the lower lid | whole upper lid | path free (above); plungers' ball on the track | right |

### Taking it apart, and what stays together

- Everything comes apart with the listed tools (hand-overs' removal lines and the key paths above), except what is meant to stay: the
  brass inserts (melted in) and the shroud staked onto the wheel (one unit, comes off the motor with its two screws).
- Press fits that come out: sleeve (pushed out by its flange through the inlet), plugs (pick), caps (knife tip), hat (pushed down out of
  the drum top from above once the fan board and the motor screws are out), keeper and segments (knife from inside the cap), USB plug (tab),
  grid (knife tip). None is trapped behind another part that is fixed for good.
- Self-cut threads come apart too, but each is formed for one use (rulings 7 and 22; drum hand-over line 4 for the plungers): a second
  assembly of the rim screws, plungers or fan board screws is on worn PLA threads (est.).
- Held against lifting and rattling: top grid (ribs), plugs, caps, window segments, USB plug, keeper (ribs); button rattles by design;
  pack loose by ruling 72. Loose and not held: the frame (A-fit-6), the nozzle ring (A-fit-7), the guard (A-fit-8).

### Fasteners: what the printed lid uses against BUILD.md lines 5a to 6c

From the hand-overs, checked against the solids where a solid exists (r4 bought solids in the printed holes, a1 and a3).

| BUY line | fastener | where (part, hole) | lid | fit test M-X20 | practice block M-X10 | total | BUILD.md buys | verdict |
|---|---|---|---|---|---|---|---|---|
| 5a | M3 x 8 flat head 92125A128 | rim: seat ring countersink, self-cut dia 2.8 in the top ring's bosses | 12 | - | 2 (rim boss copies) | 14 | pack of 100 | right |
| 5b | M3 x 8 low head 92855A309 | lower drum columns into the drum top's column inserts | 4 | - | - | 4 | pack of 50 | right |
| 5c | M3 x 8 socket head 91292A112 | head base bosses into the neck inserts (with 5e) | 4 | 1 (dia 2.7 self-cut) | 1 (dia 2.7) | 6 | pack of 100 | right |
| 5d | M3 x 5 button 92095A177 | fan board into the hat posts, self-cut dia 2.7 (with 5e) | 3 | 1 (into the M3 insert) | - | 4 | pack of 100 | right |
| 5e | washer M3 93475A210 | under 5c and 5d | 7 | - | - | 7 | pack of 100 | right |
| 5f | M2 x 6 flat head 92125A052 | light tray and head board into the post inserts | 4 | 2 (M2 insert, dia 1.75 self-cut) | 1 (dia 1.75) | 7 | pack of 100 | right |
| 5g | M3 insert 94459A130 | drum top: 4 column ends, 4 neck top | 8 | 1 | 2 | 11 | pack of 50 | right |
| 5h | M2 insert 94459A120 | head base: 4 posts | 4 | 1 | 2 | 7 | pack of 50 | right |
| 5i | ball plunger M4 85015A46 | lower drum bosses, self-cut dia 3.6 | 3 | - | the first of the three, out again | 3 | 3 | right (no spare: one stripped boss thread means a reprint of the drum or a fourth plunger) |
| 6a | M3 x 6 dog point | nut lump, self-cut dia 2.7, dog in a hub notch | 1 | - | - | 1 | 10 | right |
| 6b | M2 x 4 countersunk | motor base through the hat | 4 | - | - | 4 | 20 | surplus 3 a lid (the clamp-ring screws are gone: HANDOVER_top) |
| 6c | M2 x 3 countersunk | wheel into the bell | 2 | - | - | 2 | 10 | right (stack: ruling 71, not reported again) |

No fastener of the printed lid is missing from BUILD.md and none is of a size nobody buys. Not used by the printed lid at all:
the r4 clamp-ring screws (3 of 6b). The jig M-X06a / M-X06b and the soft parts need no fastener.

Also checked: the three files of several pieces (15 plugs x3, 16 caps x4, 29 segments x3) each hold one piece (printcheck: 1 body,
5.2 x 5.2 x 2.2 / 6.95 x 6.72 x 1.4 / 8.63 x 45.43 x 1.57): printing the quantity of the table gives the right count.

## Not checked

- The hub / nut thread (the nut turned along the helix): not re-measured; the thread lofts make the distance tool too slow here. It is
  hubnut's THR-01 to THR-04. For the same reason the hub was cut to z > 0.6 against the upper lid (the drum's skirt and the sleeve stay
  above z 0.3 and 1.9 in the path) and the dome and cap chimney were left out of the twist-lock path (3.15 and 2.65 apart when locked).
- The dome against the cap on the bayonet path (4.77 apart seated; the path rises 0.4 at most, so 4.37 by subtraction, not measured).
- The head board, the light tray and the tray screws on the head cap's path (too slow here; the head's HD-M01 / HD-M02 rows: board 0.40,
  tray 0.30); the cam by which the cap pushes the latch bolt in on its way down (only the overlap with the bolt was seen).
- Growth of 0.15 was not modelled as grown solids; the table above reads it off the measured gaps. Sag of supported faces: not modelled
  (the drum's D-TL12 does it for the twist-lock).
- Bought parts are placed as in r4 (out/step); where the printed design moved one, the shift is applied by hand in the text (fan board
  0.1 lower, lock screw at r 42.1). The wheel's two M2 x 3 screws (ruling 71) were not looked at.
- Press-in and pull-out forces of the ribs, the snap force of the basket, the friction of the twist-lock: not computed (the PLA audit's lens).
- Wires and cables are the r4 solids (fixed shapes); that they can be routed by hand through the slots was not tried.
- The posture "lower lid upside down on the spanner" was not checked for steadiness (tools' open point 5).
- The STL files against the BREPs (beyond the three counted above) and the G-code: not compared.
