# P1 CAD skeleton - status
- 2026-11-28 start: reading brief and design definitions. Nothing written yet.
- read brief s10 and architecture r2 sections 1-3, 5.2-5.5, 7.4-8.2, 10. Next: lid group doc.
- read lid group rev 3 (s2, 3, 4, 6-10), numbers json, R1 s6, R6 s3-7, R7 s3-5, R8 parts, V4 drum params, p1_r1 scaffolding.
  Plan: params.py (lid from lid s4 + json P, puck from arch s3 + P1_r2_checks.P, boards from arch s5; asserts against both sources),
  fits.py (M2+M3, threads in Al), bought/ (motor, packs, connectors, hardware, soft), boards.py (envelopes),
  real parts: lid_glass (M-D01), lid_hub_nut (M-H01), lid_basket (M-K01 r3), puck_fan (M-T02 hat, 5 seat files);
  assembly/checks/export/sketches; INTERFACES.md; DESIGN_NOTES.md (height + mass budget first).
  Conflicts noted so far: nozzle ring material (brief 10.9 acetal JLCCNC vs lid PEEK outside shop); BP-50/51/52 numbers clash;
  arch 8.2 seam 3.715 vs 3.2 3.92; column sleeve "0.1 proud" vs script flush.
- params.py written: 203 values asserted against lid numbers json + arch check script, all agree. Height nominal 127.60,
  worst 132.976; mass 1448 g (3.0 glass). fits.py (M3, M2, threads in Al), lib.py, bought/ (motor, battery, connectors,
  hardware, soft) written and tested (all solids valid). Next: real parts lid_glass, lid_hub_nut, lid_basket, puck_fan; boards.py.
- real parts built and valid: M-D01 glass 528.0 g, M-H01 hub 36.7 g, M-K01 basket 66.5 g (+mesh), M-T02 hat 10.2 g (+4 seat files);
  bought placed: motor, leads, M2 screws, thermostat; boards.py envelopes E01-E04 + fan-board plug zones. assembly.py runs (15 parts, 1447 g).
  Found: fan-board underside sockets cannot mate "along the rim" (side-entry header mates square to its row) -> blocker B-0 for INTERFACES top.
  Corrected: hat motor-screw countersink 3.6 -> 4.2 (M2 head 3.8-4.0). Next: checks.py, export.py, sketches.py, INTERFACES.md, DESIGN_NOTES.md.
- checks.py written and run: 102 checks, 83 ok, 0 failed, 2 open (B-0 fan-board sockets; plug reach 6.8 vs 6.0 est.), 17 pending.
  Fixed on the way: csk screw model (90 deg cone + band); hat M2 countersink now 4.4 (C-5). Next: export.py, sketches.py, docs.
- export.py (19 STEP incl. 5 hat files, assembly 10 MB, masses, parts, bought report, unconfirmed, PARAMS_P1.md) and sketches.py run.
  Next: INTERFACES.md, DESIGN_NOTES.md (budgets), README, folder READMEs, final checks run.
- DONE (skeleton): INTERFACES.md (B-0 blocker at top, conflicts C-1..C-9, readings R-1..R-6, joint table A, boards B1-B6,
  ownership C), DESIGN_NOTES.md (height + mass budgets from params, counts, open items), README, folder READMEs.
  Final run: checks 103 (83 ok, 0 failed, 2 open, 18 pending); export 19 STEP + assembly; sketches 3 SVG.
  For the two engineers: add modules lid_rim, lid_cartridge, lid_tools, puck_drum, puck_top, puck_head, harness (INTERFACES C).

- 15:15 LOWER-LID JOB started: reading brief s10, lid definition, R9, R1 s6, skeleton. Will write lid_rim.py, lid_cartridge.py, lid_tools.py, extend lid_hub_nut.py, PARTS_LID.md.
- 15:45 lid job: read everything. Findings so far (to INTERFACES "Conflicts found"): L-1 nut spokes not joined to the nut
  (top z -8.0 under a z -7.0 underside); L-2 lock dog (r 41.9-43.9) rises into the nut's own thread (crest r 42.99);
  L-3 MAJOR: the nut's clamped angle is random, so 3 magnets at fixed cap angles miss the Hall element -> full ring of
  36 pockets at 5+10k deg; L-4 brief 10.10 makes the acetal ring (bore 137.68) the first-build ring.
  Plan: params lid keys -> lid_rim -> nut etc. in lid_hub_nut -> lid_cartridge -> lid_tools -> lid_checks (+ hooks in
  checks.py) -> drawings, order sheets, renders -> PARTS_LID.md.
- 15:48 lid: lid_rim.py, lid_hub_nut.py (nut, G1, S7, G2, G6, lock screw), lid_cartridge.py written and valid; basket turned with the nut (nut_rot 5). Lid-only interference: only the two thread engagements. Next: lid_tools.py, lid_checks.py.
- 16:03 lid: lid_tools.py, lid_checks.py (running), lid_drawings.py (tested on 2 parts), order sheets (order/*lower_lid*.md, outside_shop_PEEK_ring.md) written; checks.py has lid rows + module hook.
- 16:09 lid: all drawings (10 machined PDF, 10 sheet PDF+DXF) in drawings/; own-frame STEP for turned parts (part_frame); INTERFACES L-1..L-5, RL-1..RL-6 written; lid_checks and lid_renders running.
- 16:23 lid: PARTS_LID.md written; full checks.py running (bg); renders 4 of 7 done. Next: export.py, numbers into PARTS_LID, STATUS, report.
- 16:45 lid: export.py run (60 STEP incl. lid variants and tools, own frames verified); renders 7 done; INTERFACES rev 2.1 row. Waiting for the full checks.py run.
- 17:40 lid: full checks.py run 1: lower lid clean except (fixed since) basket sweep counting the designed cord detent, M-D05 rule
  mis-declared, S2-room row mis-defined, ring lip root 1.13 (now OPEN for the lead). 12 interference FAILs are boards.py placing the
  released M-E01 / M-E03 STEP files without their outline-note transforms (puck / board job; reported, not edited).

- 18:00 PUCK JOB started (visor skipped by instruction). Read brief 10.8/10.10, arch 2.3, 3.2-3.6, params, boards, checks.
  B-0 resolved is in pcb/board_interfaces.md (sockets J4-J6 on the fan board's TOP face, J7 deleted). Fan-board STEP not yet in for_cad.
  Plan: boards.py transforms -> puck_drum.py -> puck_top.py -> puck_fan.py (cup, clamp ring, wheels) -> puck_head.py -> puck_checks.py
  -> drawings (puck_drawings.py) -> PARTS_PUCK.md. Do not edit lid_*.py.
- 16:55 lid finish job: lip root 1.13 KEPT (1.5 needs the undercut under the nose filled = changes the nozzle exit edge); row closed, remark P + drawing note to add. Added lid rows for brief 10.10 item 10 (chimney to guard z 9.5 >= 0.55). 10.10 items 2, 3 already applied (order sheets, glass RFQ). Running lid_checks.py.
- 16:56 lid finish: lip remark on 3 ring drawings (regenerating), remark P + question 8 in JLCCNC machining sheet, PEEK sheet; PARTS_LID updated (lip closed, 10.10 items 2/3/10, drawings coverage). Waiting for lid_checks run.
- 18:20 boards.py: all four released STEP files placed with their outline-note transforms (E01 translate; E02 translate (-25,-25,30.6);
  E03 rot -90 + translate; E04 exhaust rot 180 about x, intake translate, both turned to their rim angle). Fan-board envelope and
  BP-54:fan-board-plugs follow "B-0 resolved" (J4-J6 on the top face, J7 deleted). KO-E02 removed. Next: puck_drum.py.
- 17:05 LOWER LID FINISHED: lid_checks.py 159 checks, 159 ok, 0 FAILED, 0 open (out/checks_lid.txt). Ring drawings regenerated with the thin-lip note. Not mine and still open: boards.py places M-E01/M-E03 STEP without outline-note transforms (12 interference FAILs in the full checks.py run); B-0 fan-board sockets (board job, brief 10.10 item 1). Full checks.py not re-run (CPU/budget); next full run should show 0 lower-lid rows open.
- 18:45 puck_drum.py (M-FW01 26.5 g, M-F01 guard 7.6 g all holes 2.4/2.9 = P-6, M-F02, seal ring, guard ring, sleeves, screws) and
  puck_top.py (M-T01 27.9 g, column + collar nuts, pilaster pads) written and valid. Readings P-2..P-6 in module docstrings.
  Next: puck_fan.py (cup, clamp ring, wheels, fan-board screws, pad), puck_head.py.
- 19:05 puck_fan.py extended (M-FW03 cup 5.8 g, M-FW05 clamp ring P-7, M-FW02 wheel A 9.5 g with lip trim P-8, wheel B in derived,
  fan-board screws, thermal pad); puck_head.py (M-G01 13.7, M-G02 5.8, M-G03 1.8, M-G05 4.7, aerogel, silicone ring, pack, spacers,
  washers, screws, nuts). Next: quick interference run on puck parts, ALLOWED entries, puck_checks.py.
- 19:40 puck_checks.py written (P1-P4 rows); first run: 42 ok, 4 fails fixed since (blade edge 1.10 over the bellmouth tip -> blades raised
  to z 17.3 (P-8); plug-top row measured the J4 wires; wheel-off sweep now moves wheel+cup off the bell). ALLOWED pairs added in checks.py
  (puck block). puck_drawings.py written. Next: run drawings, full checks.py (bg), export.py, PARTS_PUCK.md, INTERFACES rows.
- 19:55 drawings done (5 hat files, cup, clamp ring, top ring PDFs; guard and plate PDF+DXF). PARTS_PUCK.md written.
  INTERFACES: B-0 and B-1 closed, P-1..P-10 rows added. Full checks.py + export.py running in background (logs in scratchpad).
- 20:20 puck_checks rerun after fixes: 46 checks, 46 ok. Puck/board interference (scratchpad qint) clean except designed overlaps (ALLOWED).
  checks.py B-0 and plug-reach rows closed (resolved / info). Waiting for the full checks.py + export.py background run.

- 21:00 SIMPLIFICATION JOB (brief 10.12) started. Plan: 1 remove (lid_cartridge magnets/pockets, C02b, C02p; lid_rim S1x; lid_tools X07a/b;
  puck_drum svc/E03 pocket/intake rails/plug hole; puck_top svc/skin hole/groove/neck hole/exhaust rails; puck_fan tstat seat+BP-12, hat
  variants, wheel B; boards E03/E04, J5/J6 plugs; pack -> Jauch BP-52, pocket resized) 2 add M-S01 column sleeves, M-S02 floor spacers
  3 checks 4 export, drawings, order/ per part 5 renders (matplotlib, no ray tracing) 6 PART_LIST.md.
- 22:10 removals done in all modules (lid_cartridge: 3 plain plug stops = the definition's plug seat, no pockets; puck_drum/top/fan/head, boards,
  bought, params SUPERSEDED for pocket and pack gate); harness.py added (6-wire cable, 2 supply wires, pack wires); M-S01/M-S02 made parts;
  Jauch pack in a 55 x 35.5 pocket centred x +6.5 (wires reach E1-J2); order.py writes 36 per-part sheets; renders_simple.py written.
  Quick checks: 168 rows, 3 mass rows fixed since (grouped/explained). Full checks.py running (scratchpad full.log). Next: drawings, export, renders, PART_LIST.
- 22:40 drawings regenerated (lid 8 PDF + 8 sheet PDF/DXF; puck hat, cup, clamp, ring, M-S01, M-S02 PDF, guard and plate PDF/DXF); export done
  (79 STEP + assembly 77 MB, mass 1412 g); M-S01/M-S02 STEP rewritten single-piece; order/ 36 sheets + README; PART_LIST.md; PARTS_LID.md edited.
  Running: full checks.py (full.log), renders_simple.py (render.log). Next: PARTS_PUCK.md rewrite, README/DESIGN_NOTES/INTERFACES rows, report.
- 23:10 PARTS_PUCK.md rewritten (rev 3), PARTS_LID.md, README, INTERFACES (rev 3 section on top), DESIGN_NOTES (rev 3 section),
  renders/README updated; old ray-traced renders deleted (showed removed parts); renders_simple.py now a numpy z-buffer (no GL here).
  Waiting: full checks.py (full.log) and renders (render.log). Then: sketches.py, re-run order.py/part_list.py if needed, report.
- 23:50 full checks run 1: 402 rows, 389 ok, 13 FAIL: head-shell ribs/stop floating over the recess + aerogel overlap (fixed: ribs
  from the recess floor, disc cut round the stop), head cable modelled too fat and doubled with the plug tail (fixed: bundle 2.4,
  J5 plug drawn, ALLOWED for mated ends), cables made their own group (sweeps A2/C1), key paths (thermal pad fitted later; column
  screws at D5 off the lid), M-G05 mass explained. Run 2 started (full2.log). Renders done (4 PNG). Sketches regenerated.
- 00:40 run 2: 397 rows, 2 FAIL fixed since: A2 sweep (fan group now hat+motor+wheel before the fan board, on the drum top alone,
  steps from 2.0 past the crush-rib press fit: clean), head-cable spare 19 vs 20 (explained). Run 3 (full3.log) + export, order,
  part list, re-render section/upper (export2.log, ends ALLDONE) running. Then final report.
- 01:20 RELEASED: full checks.py run 3: 397 rows, 397 ok, 0 FAILED, 0 open (out/checks_p1.txt). Export, order/, PART_LIST, renders current.

- REVIEW JOB started (independent check before order). Output cad/p1/review/REVIEW.md. Plan: bought parts vs R6-R9, JLC rules, fits, height, assembly.
- review 1: found R-1 (10.13 link plug J5 + J3 wire link not modelled), R-2 (pack wire - short with folded strip), R-3 (wheel back plate to skin 0.06 at worst). Edited puck_top (skin relief), boards (J5 link plug), harness (J3 link, - route), checks, puck_checks.
- review: full checks.py run R1 started (scratchpad rv/full.log). Next: export, order.py, part_list.py, REVIEW.md.
- review: REVIEW.md draft written (sections 1-2); waiting for full checks run; then export, order.py, part_list.py, drawings (hat, cup).
- review: REVIEW.md sections 3-7 written; waiting on checks run (then fill R-3 proof, run summary, export).
- review: order.py re-run (34 sheets, M-X04 gone). Waiting: checks (full.log), export (export.log). Then part_list.py, stepmeasure.py, fill REVIEW.
- review: export done (80 STEP + assembly, 1411.9 g), part_list regenerated, STEP measured (height 127.6, wheel-drum top 1.40). README note added. Waiting for checks run.
- review: checks run R1 402/402 ok; REVIEW.md filled. Remaining: final read-through, INTERFACES pointer, return.
- REVIEW DONE: review/REVIEW.md (R-1..R-8 corrected, O-1..O-6 open). checks.py 402/402 ok (20:48); export 80 STEP + assembly; order 34 sheets; PART_LIST, drawings (puck) regenerated; height 127.60 / 132.976; mass 1411.9 g (3.0 glass), 1582.9 g (4.0).
- 20:50 ORDER/GUIDE JOB started: copy order tree, ORDER_GUIDE, ASSEMBLY, VERIFICATION, START_HERE.
- 20:52 order tree copied (36 parts, none missing); ORDER_GUIDE.md written.
- 20:54 guide/ASSEMBLY.md written (36 steps + Using it). Next VERIFICATION.md, START_HERE.md.
- 20:54 VERIFICATION.md, START_HERE.md written. JOB DONE (order tree, ORDER_GUIDE, ASSEMBLY, VERIFICATION, START_HERE).
- 00:24 GEOMETRY AUDIT JOB started (no model file changed). Output review/AUDIT_geometry.md + review/audit_geometry.py. Reading brief 10.12-10.14.

- 00:23 LOOKS AUDIT JOB started (brief 10.14; no model file changed). Output review/AUDIT_looks.md, pictures review/audit_png/. Plan: cache assembly shapes (scratchpad), render overview + close-ups, view, list faults.
- 00:28 audit: assembly STEP read (names/colours listed); head shell M-G01 found as 3 bodies (2 loose ribs). Writing review/audit_geometry.py (cache of part BREPs in scratchpad ga/brep).
- 00:41 looks audit: 40 of ~45 pictures made and viewed (review/audit_png); confirmed the 4 named faults + LOCK upside down, STEP colours; lower-lid K views rendering; next AUDIT_looks.md.
- 00:41 audit: outside run done (audit_out/outside.json); close-ups in review/audit_geometry_png/. Confirmed: T01 LOCK upside down from cook side, open hex pockets, boss slit; G01 floating ribs; FW03 0.01 tube; hub rib crevice. Next: wheel, nut, cap engraving, comb, plate; then report.
- 00:48 looks audit: all 53 pictures made and viewed; writing review/AUDIT_looks.md (findings L-1..L-14).
- 00:47 audit: text check (both LOCK texts turned 180 deg), asm STEP read (names with index, colours by half, PC ring alpha 0.8, pleat pack alpha 0.35). Adding pictures section to the script, then writing AUDIT_geometry.md.
- 00:53 looks audit: review/AUDIT_looks.md written (L-1..L-14); review/audit_looks_views.py re-makes the pictures; re-rendering the below views with below lighting.
- 00:51 audit: all measurements in (audit_out/*.json, audit_geometry_png/). Writing review/AUDIT_geometry.md now.
- 00:57 audit: AUDIT_geometry.md written (26 findings G-1..G-26: 1 blocker, 13 major, 12 minor). Final read-through next.
- 00:58 GEOMETRY AUDIT DONE: review/AUDIT_geometry.md (G-1..G-26), review/audit_geometry.py + geom_tools.py, review/audit_out/*.json, review/audit_geometry_png/ (17 pictures). No model file changed.
- 00:58 LOOKS AUDIT DONE: review/AUDIT_looks.md (L-1..L-14: 4 blockers = the founder's four, LOCK text upside down x2, STEP colours/names, red silicone through glass, edges, seam see-through, button gap, render colours, under-glass clutter), 53 pictures in review/audit_png/ (all viewed), review/audit_looks_views.py re-makes them. No model file changed.

- 00:59 LOWER-LID RESTYLE JOB started (brief 10.14 item 4 rim band + lower-lid audit findings L-4, L-6, L-9, L-14, G-14..G-21, G-25). Owns lid_*.py + lid rows of params.py; puck_*.py not touched. Reading brief 10.12-10.14, audits, lid_rim.py.

- 01:00 UPPER-LID APPEARANCE JOB (brief 10.14) started: head cap with slits + diffuser, USB stadium + cover, collar bosses/nuts, LOCK text, audit findings G-1..G-13, G-24, G-26, L-1..L-3, L-5, L-10..L-12. Owner of puck_*.py, harness.py, upper rows of params.py. Reading inputs; nothing changed yet.
- 01:22 lid job: read brief 10.9/10.12-10.14, audits, lid modules, R9/R1 rules. PLAN: (1) before pictures + BREP of today's rim into review/after_png/; (2) rim: outer wall r 150.8-152 on M-D02 with 12 lightening pockets (round ends, no cusps), root fillet, rounded brim edge, V-joint to M-D05; (3) hub ribs, nut slots (true cutter radii), cap text, ring crest, frame comb, tools; (4) lower-lid colours; (5) checks, STEP, drawings, order sheets, PARTS_LID. ALSO TAKING the assembly findings L-7, L-8, L-13, G-22, G-23 (nobody else lists them): a shared table part_style.py (true colour + plain unique name per part number, fallback by material; only M-D01 see-through) used by export.py and renders_simple.py. Upper-lid job: your new parts get their colour from the material fallback (black PA12 etc.); add a row to part_style.STYLE if you want another colour or name. I do not edit puck_*.py, harness.py, boards.py.
- 01:32 lid job: RIM REBUILT in lid_rim.py (params rim_*): M-D02 valid, 1 body, 189.2 g (+30.0 g; limit +40), M-D05 62.3 g; outer wall r 150.8-152, 12 pockets R2.65 ends, root R2, V-joint 0.3x45, brim edge R1.0/R0.7, 12 breather slots 3 x 0.3. Before pictures + BREP in review/after_png/ (review/rim_views.py before|after). Self-check script review/lid_selfcheck.py (audit's tools): M-D02 wall 1.12 min, 0 knife, 0 slivers, 0 sharp vertical corners. Next: view pictures, then hub/nut/cap/ring/frame/tools findings.
- 01:42 lid job: hub M-H01 done in lid_hub_nut.py (ribs run into the R3 mouth, window corners R1.5 modelled, rib underside z -5.8; valid, 1 body, 36.98 g); nut M-H02 L-slots rebuilt as the dia 6 x 1.6 keyseat cutter and the entry end mill leave them (params keyseat; lid_lib.arc_slot); quick bayonet test: path clear, 3 controls collide, free turn in the detent +-0.65 deg. Silicone colours from the listings (web search 29 Nov): 1.6 sheet semi-clear, 0.8 sheet (McMaster 86465K21) translucent, 4 x 6 tube clear; S1 and S5 red. Next: cap text/relief/keys, ring crest, frame comb, tools, then part_style.py + export.
- 01:53 lid job: cap M-C01 (relief turned in the profile, key underside = groove top, ear/key/stop corner radii by lid_lib.tab_solid, LOCK + arrow as 0.5 cutter strokes at r 63.4-66.9 reading with the arrow), ring rib ends on the crest radius, frame comb rebuilt (bars under the wall, slots 1.0, last tooth 0.8), template C without pin holes, holding comb joined; all valid single bodies. part_style.py written (true colours, plain names, groups; only M-D01 see-through). Running review/lid_selfcheck.py (audit tools) on all lid parts. Next: lid_checks.py, export.py + renders_simple.py hooks, drawings, order sheets, PARTS_LID.
- 01:57 upper-lid job: inputs read (brief 10.12-10.14, audits, board dump: LED D14 is at 249 deg not 252; top parts <= z 53.09). Design decided: head = base M-G01 (floor, posts, low lip) + full-height cap M-G02 (cup with skirt to z 39.5, 18 slits, R2 top edge; seam 0.5 at the bottom round) + 3 light arcs M-G06 + TPU USB cover M-G07 (stadium 13.4 x 7.5 wholly in the cap wall); collar: thin ring + two smooth lobes, nuts slide in from the neck bore along y. HEIGHT NOTE: a printed cap is +0.30 by the rule where the machined ring was +0.05 (worst case +0.25): to report. Next: params keys, puck_head.py.
- 02:13 lid job: nut L-slots now verified cut (OCC had skipped one silently: cut_lslot proves each), detent ramp built as a sheared prism (cutter-true, no slivers: nut 0 small edges / 0 sliver faces), spokes end on the ring's flat top (no V at the chamfer), sight notches round-ended; cap strokes by 2D offset (0 slivers), frame/ring clean. Self-check (audit tools) per part in review/after_out/lid_selfcheck.json. lid_checks.py: new rows L7 (rim: unchanged-vs-before solids, flush, closed, screws, mass, stiffness); running it now (log out/checks_lid.txt when done).
- 02:18 lid job: export.py reworked (colours and names from part_style.py, groups 'Lower lid'/'Upper lid'/'Boards and wiring' with named instances, read-back check, file P1_assembly_r3.step; 'python3 export.py --only lid|puck' exports one half without building the other); renders_simple.colour uses part_style; checks.py: M-D02 mass explanation + hub annulus formula with the window corner radius; order.py rows of M-D02, M-D05, M-H01, M-H02, M-C01, M-C04, M-X03C updated (drawing issue B); lid_drawings.py specs rewritten (cut views, per-view balloons). Not yet run: export, drawings, order.py. lid_checks.py run in progress.
- 02:24 lid job: lid_checks.py run 1: 170 rows, 166 ok, 4 FAIL = four faulty probes of my new rim rows (fixed; the 19 rim rows now all ok; the 151 older rows all ok: hub annulus 12.89 cm2, nozzle 9.22 with ribs, bayonet path clear). INTERFACES.md 'Revision 4, lower lid' written; guide/ASSEMBLY.md 4 sentences updated (rim band, fingernail check, paint-fill of the cap marks, rim drying). part_style: translucent silicone on black parts drawn dark. Running: review/lid_rows_of_checks.py (checks.py rows on the lower lid alone) -> out/checks_lower_lid_rows.txt; then drawings, export --only lid, final lid_checks, renders.
- 02:26 upper-lid job: params P["up14"] added (203 source values still agree); 'before' solids saved (review/after_png/before_brep_puck, before_src_puck); review/puck_views.py (before|after pictures) and review/puck_selfcheck.py (audit tools) written. REBUILT and valid: puck_head.py (M-G01 head base 1 body 9.8 g, M-G02 head cap = cup with 18 slits + stadium port 9.3 g, M-G06 3 light arcs, M-G07 TPU cover closed/open/print, M-G03, M-G05 strip plate, cap screws black), puck_top.py (collar ring 1.2 + two lobes, nut slots from the neck bore along y with snap bumps, LOCK engraved 0.4 at 270 deg letters 4.0 tall, 27.5 g), puck_drum.py (snap hooks G-6), puck_fan.py (cup recess G-4, hat holes 4.2 flat-bottomed G-7, clamp bore 28.4 G-8, blades in two pieces G-9, cup and clamp ring black anodised L-11), puck_lib.py (helpers). NEXT: checks.py upper rows (names head-cap, cap-screws; ALLOWED; heights), puck_checks.py new rows, harness check, drawings, order sheets, PARTS_PUCK, INTERFACES, pictures.

- 02:37 LOWER-LID RESTYLE JOB resumed by a new engineer (previous one stopped after 02:24). Plan: verify the rebuilt parts, run lid_checks.py + lid rows of checks.py, export --only lid, drawings, order.py, renders/pictures, PARTS_LID.md, then report.
- 02:37 upper-lid job CONTINUED by a second engineer (the first was stopped after 02:26). Reading the modules as they stand; keeping what is done.
- 02:50 order.py M-D02 remark: breather slots named as intended. Purchase list lines 10, 15: translucent silicone asked (L-9).
- 02:57 lid_checks.py run 2: 170 checks, 170 ok, 0 FAILED (out/checks_lid.txt): L1-L6 as before, L7 rim 19 rows ok (unchanged solids 0 mm3, flush 0.000, closed, screws 0.11 proud / tip 0.89 worst over S1, +30.0 g).
- 02:59 review/lid_rows_of_checks.py: 118 rows, 95 ok, 0 FAILED, 23 pending (need the upper lid) -> out/checks_lower_lid_rows.txt. Lower lid 1,218.1 g (3.0 glass). Next: export --only lid (running), selfcheck (running).
- 03:01 export.py --only lid: 39 part STEP files + out/P1_lower_lid_r3.step (16.9 MB; read back: unique names, named instances, only the glass see-through). review/lid_selfcheck.py: all lid parts valid single bodies; findings in PARTS_LID.
- 03:03 PARTS_LID.md rewritten for the revision (new section: what changed, masses, stiffness, machining, water, audit table). Next: INTERFACES result line, final pictures check, report.
- 03:06 drawings M-D05, M-C02, M-C04 re-made (all lower-lid drawings now from the final model); renders/P1_lower_exploded.png re-made (lower lid alone, true colours; viewed). INTERFACES rev 4 proof line added. Remaining: report.
- 03:08 PART_LIST.md: lower-lid masses of M-D02 (189.2), M-D05 (62.3), M-H01 (37.0) updated by hand (the whole list is regenerated with part_list.py after the integration export). LOWER-LID RESTYLE JOB DONE (see PARTS_LID.md 'Revision of 29 November').
- 03:05 upper-lid (2nd engineer): head fixes (cap rib 1.0, pockets r 34-38 under 1.0 nylon, keys, crush ribs, lip 1.1, cheeks, button legs r<=23.6, arc feet, plate notches; puck_lib.fuse_seq because lib.fuse_all's one-shot fuse lost the cap body); drum top: collar = one solid (ring + 2 lobes, R0.5 and R1.0 in one chain each, no slivers), foot R2 (finger room), LOCK as 0.8 single-line strokes 0.45 deep (K one '<'), column stubs embedded 0.3, column nut slot wall 1.03. Self-check: head parts and M-T01 clean but for pre-existing items. NEXT: seam lips R0.3, fan parts, height row, checks.
- 03:15 upper-lid: seam lips R0.3 (both), blade nose clear of the lip (wheel 0 slivers), cover strap 0.45 / bar 1.2 (plug of 12.35 x 6.5 goes in with the cover open: 0 overlap), open cover hangs outside (one solid, exported as a variant), order.py upper rows rewritten (+ M-G06, M-G07 with home-print sections), checks.py heights row OPEN (printed cap +0.25 on the worst stack), puck_checks P5/P6 rows, review/upper_rows_of_checks.py. NEXT: run checks, drawings, export, pictures, docs.
- 03:25 upper-lid: P5/P6 rows all ok (18 LEDs under slits, shadow lines 0.50/0.50, USB 13.40 x 7.50 centred, plug goes in with the cover open, cover flush, finger room 11.5 of 12, nut walls 1.20, LOCK reads); INTERFACES 'Revision 4, upper lid' and PARTS_PUCK rev 4 written; 'before' pictures done; full upper-lid checks running (scratchpad up/upper_full.log). NEXT: interference result, export --only puck, drawings, order.py, after pictures.
- 03:31 upper-lid: found and fixed: the +x pack ribs (lengthened into the lip) stood outside r 38.2 into the cap's skirt: now clipped at r 38.2. Quick interference of every changed upper part: only ALLOWED overlaps. Running: full upper checks, export --only puck, after pictures (logs in scratchpad up/).
- 03:34 upper-lid: export --only puck done (44 files + out/P1_upper_lid_r3.step, read-back OK: names, 18 colours, 0 see-through); stale rows/files of head-shell, top-ring, top-ring-screws removed; M-G06 STEP in its print frame; order.py, part_list.py run; order tree synced (review/sync_order_tree_upper.py); purchase line 7b (black M2 x 8); guide/ASSEMBLY.md steps 20, 29, 30, 34, 36 updated. Running: full upper checks, after pictures, renders_simple upper.
- 03:34 waiting on: full upper checks (slow interference), after pictures (P03..P18), renders_simple upper. Remaining after that: view pictures, whole-lid P1_assembly_r3.step (review/write_assembly_only.py), final STATUS, return.
- 03:49 upper-lid: full upper checks run 1: 185 rows, 0 interference pairs, 3 FAIL fixed since (pack 0.06 over the base's lip -> lip top z 39.2, 0.36; drum-top profile proxy now the real grip-side section; D6 control needs the lower lid -> pending in the upper-only runner), 2 OPEN (worst height). Face plate round the USB socket added to M-G01 (only black shows in the open port). Running: full upper checks run 2, export --only puck again.
- 04:01 upper-lid: full upper checks run 2: 184 rows, 165 ok, 0 FAILED, 2 OPEN (worst height, P-14), 17 pending (lower-lid parts). Then the USB surround was finished (flat face plate y 36.55-37.55, back wall y 29.0-30.0 behind J4's pins, cheeks): M-G01 self-check clean, no overlap with board, harness, cap, cover (closed/open) or plug. Running: run 3 (final geometry) + export --only puck.
- 04:08 upper-lid: out/P1_assembly_r3.step written (whole lid, 68 parts, 79.8 MB, read-back OK: plain names, 22 colours, only the glass see-through; review/write_assembly_only.py); export --only puck re-run on the final geometry; order tree re-synced; USB pictures re-rendered (P15: only black round the socket). Running: checks run 3, renders_simple upper.
- 04:13 UPPER-LID APPEARANCE JOB DONE. Final upper checks run 3 (review/upper_rows_of_checks.py -> out/checks_upper_lid_rows.txt): 184 rows, 165 ok, 0 FAILED, 2 OPEN (worst-case height 133.226 = +0.25 for the printed cap, INTERFACES P-14, for the lead), 17 pending (need the lower lid: run python3 checks.py). 0 interference pairs; P5/P6 rows all ok. Exports: out/step (44 upper files), out/P1_upper_lid_r3.step, out/P1_assembly_r3.step (whole lid). Pictures: review/after_png/puck_before_* and puck_after_* (P01-P18, viewed), renders/P1_upper_exploded.png. Docs: PARTS_PUCK rev 4, INTERFACES 'Revision 4, upper lid' + P-14, DESIGN_NOTES, README, drawings (issue B), order sheets (+M-G06, M-G07), PART_LIST, proto/order tree + ORDER_GUIDE rows, purchase line 7b, guide/ASSEMBLY.md steps 20/29/30/34/36.

- 04:15 INTEGRATION JOB (release r3) started: assembly.py with all new parts, full checks.py, export.py (names/colours, read-back), STEP per part, drawings, order sheets, PART_LIST, masses, order tree, ORDER_GUIDE, ASSEMBLY.md, PURCHASE_LIST, renders + close-ups. Reading inputs.
- 04:25 integ: quick checks 173 rows, 171 ok, 0 FAILED, 2 OPEN (worst height 133.226, P-14). Change list vs r2 assembly (review/integ_r3/find_changes.py -> changes.json): 17 changed, 5 new, 3 replaced, 46 unchanged. Full checks.py running (review/integ_r3/full.log).
- 04:29 integ: revision.py written (r3 = 17 changed + 2 aids + 6 new; r2 = unchanged); export.py (r3 names, XCAF read-back via step_readback.py, zip, both halves), lid_drawings/puck_drawings (r3 names, only-list), order.py (Rev row) patched; renders_simple.py close-ups added (rendering). Full checks running.
- 04:31 integ: purchase lines 28-30 added (paint pen; optional TPU and PETG filament).
- 04:35 integ: export.py full run OK (83 part STEP: 25 _r3; P1_assembly_r3.step 79.8 MB + zip 13.6 MB + halves; XCAF read-back 68/68 parts ok, only the glass see-through). Close-up views fixed (late-bound limits), re-rendering; drawings of changed parts running.
- 04:39 integ: drawings of the 12 changed drawn parts re-made as _r3 (title block 'release r3 (part changed), drawing issue B'; stale _r2 PDF/DXF removed); order.py (Rev row), part_list.py (Rev column) run; ASSEMBLY.md (header, home-print note, template C, paint pen line 28, two close-up pictures), renders/README, drawings/README written. close_1 viewed OK. Running: full checks, close-ups 2-5, four overall renders.

### r4 boards package (30 Nov 2026, M-boards model)
- M-E01 / M-E02 are now drawn part by part in true colours (board_models.py; 121 + 59 placed parts, unplaced parts not shown); each board is a named sub-assembly in the STEP (Part.subs, export.part_node).
- Checks: python3 r4_checks_boards.py 204 rows 0 FAILED; round trip boards 0 FAILED; export.py --only puck runs (read-back OK).
- New board files: proto/pcb/for_cad/P1_M-E01_head-board_r4.step, P1_M-E02_fan-board_r4.step; table docs/r4/R4_board_models.md; hand-over docs/r4/HANDOVER_boards.md.
### r4 boards package, corrections after the independent check (30 Nov 2026, F-boards)
- Gold mask openings from the released gerbers inlaid (board_artwork.py, for_cad/*_r4_artwork.json); parts turned by the KiCad pads (11 transistors, fan U3 fixed); USB stakes inside the shell; J5 plug cavity; export.py writes the board part STEPs in colour.
- r4_checks_boards.py: 246 rows, 25 FAILED = interface rows against the r3 head (L1 touches the cap; LEDs, Q1, Q8, Q10, Q13 under 0.2) and the r3 harness (J5 plug off centre, J3 wire ends); --quick 209 rows 0 FAILED. Round trip boards 0 FAILED; r4 board STEPs 13.2 / 9.5 MB, all solids valid.
- White print not drawn (145 MB measured): lead to rule on brief 10.20 item 1. Details: proto/docs/r4/HANDOVER_boards.md.
### r4 rim package (30 Nov 2026, M-rim model)
- lid_rim.py builds the rim of R4_rim.md rev B: 12 x McMaster 92125A128 (M3 x 8 flat head) from below, heads 0.20 under the seat ring's underside under S1; top ring with an unbroken top face and 12 stadium bosses 4.8 x 7.0 x 7.0 (root R0.5, blind M3-6H); seat ring with pads, bays, stop webs, countersinks dia 6.8; masses 185.2 / 68.7 / 6.7 g (+1.3 g); r3 rim kept as build_r3_reference() for comparisons.
- r4_checks_rim.py: 59 rows, 2 FAILED = RIM-35 / RIM-36 (purchase list and guide, other owners); every solid row passes (r3 regions unchanged: boolean differences 0). Round trip lid_rim lid_glass: 7 parts, 0 FAILED. Pictures review/r4_png/rim_*.png.
- order.py rows M-D02 / M-D05 updated; lid_drawings specs NOT updated (drawings still r3). Shared-file changes (lid_checks L7, checks.py ALLOWED and KEYS, part_style, revision): proto/docs/r4/HANDOVER_rim.md section 7.

### 30 Nov 2026, round r4, rim corrections (F-rim)
- rim_check F1/F4/F5/F7 and audit GR-1/2/3 corrected: stop web's bay face 0.7 x 45 (root R0.6 clears it by 0.078 at the stop); drawings M-D02/M-D05 at issue C (lid_drawings.py, PDFs regenerated); order rows updated.
- r4_checks_rim.py 63 rows, 2 FAILED (RIM-35/36: purchase list and guide, other owners); roundtrip lid_rim lid_glass 7 parts 0 FAILED; height nominal 127.60 unchanged.
- Open: purchase line 12 opaque x2 and BP-17 = 92125A128 (F2), guide (F3), revision.py r4 entries (drawing title block/file names), lead: F8 csk 6.8/6.9, worst-case root touch 0.001.
### r4 joint package (30 Nov 2026, M-joint model)
- lid_hub_nut.py: hub M-H01 r4 (3 blocks, lugs 3.0, ramps, detent flanks, relieved top, register dia 72.50, R1.0/R1.5/R3.0 rounds; 36.5 g), G1 black to r 53.7. puck_drum.py: lower drum claws, plunger bosses, catches, stubs with pockets (31.9 g); pilot sleeve M-F02 turned aluminium; BP-72, M-F04, flanged M-S01, BP-16 = 91292A112. puck_top.py: columns dia 8.4 with BP-70 inserts, skin 1.8 r 28-36, foot R3.5, index mark, collar BP-70 inserts (lobes z 30.8). lid_tools.spanner: stepped notches.
- r4_checks_joint.py: 87 rows, 1 FAILED (J25a: drum top 0.90 from the wheel's back plate, -0.20 at the worst stack: lead to rule). Sweep 74 positions in 1 deg steps 0.000 mm3; keying 28-32 only. Round trip 19 parts 0 FAILED (+ M-F04 re-made: ok).
- Pictures review/r4_png/joint_before_* (8), joint_after_* (13), viewed. Hand-over and shared-file changes: proto/docs/r4/HANDOVER_joint.md. Not done: order.py rows, drawing specs, M-X08 test block, J16.
### r4 cartridge package (30 Nov 2026, M-cart model)
- lid_cartridge.py: r4 cartridge of R4_cartridge.md rev B: frame M-C10 (15.2 g), top grid M-C11, lip G11 (drawn folded), potted pack BP-05 dia 134 x 45 pleats, honeycomb BP-06 64 x 15.5 + 2 cloth discs; M-C04, G7, G8, carbon plug deleted; cap M-C01: chimney lead-in 1.0 x 30 (brief 10.32 item 7), nothing else.
- lid_basket.py: hook band r 74.65-75.30, z -27.2..-25.2 (brief 10.34 item 3), +1.7 g; lid_tools.py: M-X01 home print dia 134, M-X02c for M-C10, new M-X08 lip template, M-X09 potting stand, M-X04 deleted (spanner untouched).
- r4_checks_cart.py: 61 rows 0 FAILED (out/r4_checks_cart.txt); STEP round trip 16 parts 0 FAILED; pictures review/r4_png/cart_*.png.
- Shared-file changes (part_style, revision, checks L12/L14/L16 and carbon face, lid_checks flow rows, order, drawings) and two points for the lead: proto/docs/r4/HANDOVER_cart.md.

### 2026-11-30 r4 head model (M-head): puck_head.py at R4_head / R4_head_light_port rev B with brief 10.35 (unfinished)
- New: M-G09 bolt, M-G08 window segments, BP-71 M2 inserts, BP-59 tray screws 92125A052; M-G01 foot/keys/guide/shroud (order 2), M-G02 coned helical pockets, slots, grip grooves; M-G03 TPU; M-G06 tray (18 baffles); M-G07 tongue cover. 16 parts valid, STEP round trip 0 FAILED.
- Light (10.35): all 18 white, baffles 5.0 long, even window: about 1.9 to 1 right/left, 2.9 to 1 front (D14 at 249 deg) (est., docs/r4/head/light_mc_six_white.py).
- Open: bolt release as defined does not push the bolt (HEAD-M12c), tray plate pads not drawn, radii, LP-16 ray test; shared-file changes in docs/r4/HANDOVER_head.md section 5.
### 1 Dec 2026, round r4, twist-lock corrections (F-joint)
- joint_check F1-F11 and audit JP-1..JP-11 corrected per brief 10.36/10.37: crush ribs on the column barrels (no play), stop faces 9.4 mm2, plugs grip, walls 0.8/1.0, hub without flakes/slits/sharp upright corners, R1.0 stop-block corners, M-X10 practice block, spanner on the flange.
- r4_checks_joint.py full run 2: 101 rows 0 FAILED (run 1 had 2, fixed: HANDOVER_joint 9.6); STEP round trip 19 + 2 parts 0 FAILED; pictures review/r4_png/joint_fix_*.
- Docs: PARTS_LID/PARTS_PUCK sections, INTERFACES 'Round r4: twist-lock...', order rows (M-F02 now turned Al, M-F04, M-X10 new), drawings M-H01, M-F02, M-S01, M-X06a.
- For the lead: F2 skin stress 8.9-16.4 MPa est. (limit 12) with 10.36's +0.3; F12 column screw seen from below not changed (options in HANDOVER_joint 9.4).

### 1 Dec 2026, r4 cartridge corrections (F-cart; cart_check.md and cart_geometry_audit.md; brief 10.39)
- Tabs 2.4 x 20 arcs with R0.5 root and R0.3 edges (9.5 MPa x3, was 12.7); cap neck 0.56 -> 0.82 on the outside (pads S4 to r 73.6), roof 0.60 kept "confirm"; web faces arcs (no slivers); web notches potted (sector pads), notch bottoms arcs; comb notches only across whole bars.
- r4_checks_cart.py 79 rows, 2 FAILED (K12b -4.4 %, K12c -2.3 % with the clean pitch beads: lead to rule, check F4); round trip lid_cartridge 10 + lid_basket 2 + 4 tools 0 FAILED; pictures review/r4_png/cart_fix_*.png and cart_after_* re-made.
- Order rows (M-C10, M-C11 natural grey x4, home-print M-X01/08/09; M-C04, M-X04 deleted) and drawings M-C01 / M-K01 issue C re-made; order.py not run (after revision.py). Details: proto/docs/r4/HANDOVER_cart.md, last sections.

### 2026-12-01 00:49 UTC - r4 head corrections (F-head; brief 10.38, 10.40; head_check F1-F15, head_geometry_audit HG-1..HG-15)
- Model: cap released through a dia 2.0 pinhole (plain bolt, stop lug on a 3.4 wall, free 20 mm tongue with 0.4 preload); USB window follows the shell, block solid, no fin, fins to z 50.85 (0 lines to U1 or any part); tray floor sheet with 112 pads 0.2 under the plate; TPU button with ring 0.45 and a retaining bead; foot lip 1.0; cover strap/flange arcs, open cover one body; R0.5 key roots and guide pocket; segment crush ribs; skirt at 0 deg. Values: params_r4_head.py R4['fix'].
- r4_checks_head.py: a row per finding; quick run 84 rows 0 FAILED; STEP round trip puck_head 16 parts 0 FAILED; pictures review/r4_png/head_fix_*.png.
- Docs: PARTS_PUCK head section, INTERFACES 'Round r4: head', order rows M-G01/G09/G02/G03/G06/G08/G07/G05 + home-print notes, M-G05 drawing issue C; hand-over HANDOVER_head.md section 9.
- For the lead: F9 cap play 0.30 (not changed), port hairline lines to the bare board (0.03 %, inside the marker strip), pocket corner R0.2 not R0.5, button bead 0.3 over Q4/Q5/Q7, F12 grip patches (HANDOVER_head 9.2).
### 1 Dec 2026, release r4 (I-model integration)
- Shared files for r4: `fits.PROCESS` FDM / FDM_PETG / FDM_TPU; `part_style.py` r4 names and true colours (G1 black, S1 red, inserts brass, tray and segments white PETG, head board white, cartridge frame grey; screws and inserts coloured by their material in `bought/fasteners.py`; every fastener set named with its McMaster number); `revision.py` R4_CHANGED / R4_NEW / R4_DELETED (r3->r4 check: `review/integ_r4/find_changes.py`); `export.py` r4 names, deleted parts' files removed, every part STEP read back; `checks.py` wired to the five packages' `r4_checks_*.run()` (section 11), r4 ALLOWED, rows changed on purpose with their rulings, r4 height stack, fastener rows (section 10); `lid_checks.py`, `puck_checks.py` r3 rows replaced; `part_list.py` -> `PART_LIST.md` and `out/fasteners_r4.csv`; `renders_simple.py` r4 close-ups.
- Export (00:44-00:48, head as at 00:44, F-head not finished): 89 part STEPs read back 89 ok; `out/P1_assembly_r4.step` 69.3 MB read back (XCAF 253 parts ok, only the glass see-through); zip 12.4 MB tested. Height 127.60 / 132.80 (design glass) / 133.53; mass 1,455 g (3.0 glass), 1,626 g (4.0).
- Checks: quick 185 rows, findings left FAILED (I-1, I-2, I-6); full run started 00:39 (`out/checks_p1.txt`). Record: `proto/docs/r4/RELEASE_r4.md`; findings: `proto/docs/r4/INTEGRATION_findings.md`.
### 1 Dec 2026, head follow-up (F-head-2 follow-up, brief 10.44)
- Base M-G01: four crush lands (1.0 x 0.40, 30 deg lead-in, 0.10 into the pads' faces) centre the locked cap: side play 0.00, contact only in the last 1.95 deg (HEAD-F9a-d).
- Cap M-G02: grooves in patches replaced by one even ring of 113 raised ribs 0.25 x 0.7 every 3 deg, z 40-51, open at the port, plain disc dia 4 at the pinhole (HEAD-F12a-c); 9.32 g, dia 80.5 over the ribs.
- HEAD-M14: sag 0.27 < clearance 0.40 (margin 0.03 after the 0.1); strip y 24-30 margin 0.17: nothing changed. r4_checks_head --follow-up 86 rows 0 FAILED; round trip 16 parts 0 FAILED; sweep and ray test not re-run.
- For the lead: lands at the worst MJF sizes -0.05 to +0.25 per side (keep 0.10 or 0.15?). Integration: ALLOWED pair M-G01/M-G02 2.167 mm3; re-export the head. HANDOVER_head.md section 10.
