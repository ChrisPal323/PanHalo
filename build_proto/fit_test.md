**Print files 00a, 00b and 00c first (about one hour).**

Files 00a, 00b and 00c are three small test pieces, printed together on one plate (71 minutes for the three in PrusaSlicer, est.). They tell you whether your printer makes holes and threads the size the lid needs. Try each fit below. If one is wrong, change one setting in the slicer (PrusaSlicer: Print Settings > Advanced > "XY Size Compensation", 0 at the start), in steps of 0.05, and print the three again.

Bambu Studio and OrcaSlicer: two boxes, "X-Y contour compensation" = the same value and "X-Y hole compensation" = the same value with the sign turned round; Cura: "Horizontal expansion" = the same value.

Write the value that works on the printer and use it for every other file.

- **Ring (00b) on the bolt (00a):** starts by hand and turns down to the flange (the flat collar) with two fingers; it rocks a little on the thread and stops rocking on the flange. Binds or will not start: -0.05. So loose that it starts crooked: +0.05. The hub and the clamp nut have the same thread.
- **Bolt's pin in the plate's 20.4 hole (00c):** the plate goes on by hand without pushing and rocks a little. Must be pushed or twisted on: -0.05.
- **Pin in the 20.6 hole:** goes on and off loosely, turns without force, rocks clearly more than in the 20.4 hole. No easier than the 20.4 hole: -0.05.
- **Pin in the ribbed hole (the thick boss at the plate's right end, three small ribs inside):** the bolt's pin pushes into it with a thumb and does not fall out when the plate is turned over. If it needs a tool: -0.05. Nine kinds of fit in the lid are made with ribs like these (pilot sleeve, plugs, screw caps, hat, shroud, button keeper, USB plug, window segments, top grid).
- **Ring's lug in the plate's slot, edge-on:** slides in and out with no force and rattles. Must be pushed: first raise "Elephant foot compensation" by 0.1, then -0.05. Play clearly over 1 mm: +0.05.
- **Inserts:** set an M3 insert (#5g) and an M2 insert (#5h) as steps 24 and 25 say (iron at about 200 C, est.), light pressure, flush. Then an M3 x 5 (#5d) into the M3 insert and an M2 x 6 (#5f) into the M2 insert, by hand, until the head sits and the screw stops turning easily, then stop. Plastic bulges round an insert: -0.05. An insert turns with the screw or pulls out by hand: +0.05.
- **Self-cut holes:** an M3 x 8 socket head (#5c, 2.5 mm key) into the small M3 hole and an M2 x 6 (#5f) into the small M2 hole cut their thread at a firm, steady turn; each until the head sits and the screw stops turning easily, then stop. They do not pull out by hand. The M3 needs a hard push to start: -0.05. A screw turns with almost no resistance or does not hold: +0.05.

**Then the dome's test slice (file 01, about 3 hours):** print it before the dome (file 04, about 32 hours) and take its web (the support drawn into the file, orange in the pictures) out as step 6 says.
