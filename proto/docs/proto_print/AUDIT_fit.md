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

## Findings

| id | severity | part (package) | what | evidence | proposed correction |
|---|---|---|---|---|---|
| A-fit-1 | MAJOR | fit test M-X20a/b/c (tools), every press fit (drum, top, head, cart) | The lid has ten press fits made with 0.15 crush ribs (pilot sleeve, 3 plugs, 4 screw caps, hat, shroud on 11 tenons, keeper, USB plug, 3 window segments, top grid), and the fit test has no crush-rib sample. A printer that prints 0.15 fat doubles every crush (0.15 -> about 0.30 at the rib), and the founder learns that first on the hat (pressed through the motor-side flange) and on the shroud (33 ribs, then staked: it cannot be undone). | Measured rib overlaps in the assembled solids: sleeve 0.673, plugs 0.876, caps 1.537, hat 0.284, shroud 1.517, keeper 0.134, plug 0.132, segments 0.872, grid 0.234 mm3 (a1_pairs.jsonl). The fit test's features (HANDOVER_tools "What it is", rows FIT-01 to FIT-14): thread, pins in 20.4 and 20.6, lug in slot, inserts, self-cut holes; no rib. | Add to M-X20c one boss with a hole and three crush ribs of the definition's form (0.8 wide, 0.15 into a pin, 30 deg lead-in), to take the M-X20a pin; feel line: "pushes on with a thumb, does not fall off when turned over; if it needs a tool: -0.05". |
| A-fit-2 | MINOR | whole-lid report (lead, integrate.py) | `integrate_report.txt` (18:50) is older than six released solids (basket 19:24, grid 19:47, hat 20:10, wheel and shroud 20:11, drum top 20:12) and still declares "M-FW02 x BP-50 3.716 mm3: the cup's six crush ribs", which no longer exist. The released files have no whole-lid run behind them. | File times in `fdm/out/brep/`; report line C. My own run on the current solids: wheel to motor 0.010 (the bell face under the cup floor), no overlap (a1_pairs.jsonl). | Run integrate.py again on the released solids before BUILD_PROTO goes out. |
| A-fit-3 | MINOR | whole-lid report (lead) / lock screw (hubnut) | The whole-lid check places the r4 lock screw at r 42.9, but the printed nut's hole is at r 42.1 (hand-over): the screw it checks sits half in the lump's plastic (11.4 mm3, 32 % of the screw, passed as "fastener in its hole") and does not reach the hub at all (overlap with the hub 0.000 mm3). The lock (dog in the hub's notch) is therefore not checked by the whole-lid run. | a1_pairs.jsonl: lock screw x nut 11.432 mm3, x hub 0.000; r4 screw axis r 42.9 at 240 deg (a3_stacks.txt). The printed hole and the notch over it: see a3_stacks.txt and A-fit-n below. | Place the dog-point screw at the printed hole (r 42.1) in integrate.py, so that row C measures the real lock. |
| A-fit-4 | MINOR | hubnut, rim, tools hand-overs (texts) | Three hand-overs give three ways to tighten the nut: hubnut line 4 "hold the hub with the spanner from above (lid on its side, or a second person)"; rim line 11 "tighten the nut by hand only, firm, not with a pull on the key"; tools line 5 (ruling 43) lid upside down on the spanner, key from above in short strokes until the dome no longer turns on the flange. | HANDOVER_hubnut "Assembly" 4; HANDOVER_rim "Assembly" 11; HANDOVER_tools "Assembly" 5; LEAD_NOTES 43. | BUILD_PROTO takes tools line 5 only; hubnut line 4 and rim line 11 are struck. |
| A-fit-5 | MINOR | head (text) | Head assembly line 3 says for the four M3 x 8 into the neck's brass inserts "if one has gone slack, one eighth of a turn"; ruling 31 keeps "one eighth" for self-cut threads only (into an insert: "until the head sits again"). | HANDOVER_head section 3 line 3; LEAD_NOTES 31. | Line 3: "...if one has gone slack, turn it until the head sits again, then stop". |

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

## Not checked
