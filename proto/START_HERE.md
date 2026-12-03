# P1: start here (release r4)

**To build one unit, use [BUILD.md](../BUILD.md) at the top of the repository: it is the only file you need.** **To print a test unit first, use [BUILD_PROTO.md](../BUILD_PROTO.md).** This page is older background (1 December, before the small head parts went to a supplier and the neck was made round). Where it differs from BUILD.md, BUILD.md is right.

**What P1 is:** a glass pan lid with a fume extractor on top, 127.6 mm high above the pan rim (133.0 at most) and about
1.4 kg, for 10 to 12.5 in pans. A battery fan pulls cooking fumes through a washable grease mesh, a replaceable filter
cartridge (pleated filter and carbon) and out round the drum, while an air-wash keeps the glass clear. One small button,
a lit white chamfer that shows the speed and the battery, USB-C charging.
**For induction and electric hobs only; never on a gas flame. Food cooked under this prototype is not eaten.**

## What changed since r3: your notes, and what was done (r4)

1. **Exact purchase links, McMaster numbers and quantities:** every line has an exact product page; every screw and
   insert is a McMaster-Carr part number with pack and quantity, except three small sets that McMaster could not be
   confirmed for (the nut's M3 x 6 dog-point set screw and the nine M2 countersunk screws on the motor side: brief 10.23
   item 4; the purchase list names their source). Links were confirmed from search results only (shop pages could not be
   opened from here): "check before you pay" lists them.
2. **The four-pack of motors:** it is very probably a different motor (about 1 mm shorter). The design stays on the
   FlyFishRC Flash 2004; the four-pack is an option if three ruler checks pass (boxed note in the assembly guide).
3. **Button:** a small (dia 12) soft black button, 0.5 mm down in a dish, sealed, no gap round it, cannot fall out; it
   needs a 0.6 s hold to start, so a drawer cannot switch it on; 45-minute auto-off. Whether it tilts under an
   off-centre press is **tested with a home print before the cap is ordered** (VERIFICATION, gate L): nobody has pressed
   one yet.
4. **LEDs like the V2 review:** a lit 45 degree chamfer in three white segments (front, right, left), no slits on top.
   All eighteen LEDs are now white for an even glow, so the states are white patterns (no amber or red). No extra cost.
   How even: about 1.5 to 2.5 to 1 between the brightest and the darkest place on the side segments and about 3 to 1 on
   the front segment (est., from a light model; brief 10.48 item 6). The phone-torch bench test tunes it; its first print
   is the graded front segment.
5. **No visible bolt heads, especially the rim:** the twelve rim screws now come from below and hide under the red pan
   silicone; the head closes with a twist and a hidden latch (no screws); the drum's column screws are capped black.
   The final check traced lines from every fastener in the model: all are hidden except two known limits: (a) the end of
   the clamp nut's small lock screw (M3 set screw) stands about 1 mm out of its lump under the glass and could be seen from
   the cook's left-front at the height of the dome's side; there is no room to lengthen the lump, so at assembly step L12
   you cover its end with a dot of black silicone (until then a bright 1 mm stub shows; brief 10.49 item 2); (b) see
   item 8.
6. **Exact bolts in the STEP:** every screw and insert in the model is the bought part, at the supplier's dimensions,
   named by its McMaster number (or, for the three non-McMaster sets of item 1, by its size and standard).
7. **Trapped nuts at the exhaust lip:** gone. Brass heat-set inserts (McMaster 94459A130 M3, 94459A120 M2), set with a
   soldering iron; the seam shows only smooth black nylon. **PCB colours:** true colours, a 3D body for every placed part;
   the head board is ordered white (it is the light chamber's floor), the fan board green.
8. **Twist-lock tabs that would break:** three solid 3 mm aluminium lugs on the hub and 3 mm claws in the drum, three
   spring plungers for a click and no play, about 30 degrees to lock, fits one way only. **The air gap** is now an even,
   deliberate dark band; from the glass's level and above nothing shows through it. **Known limit:** with your eye a few
   degrees below the gap (for example the lid on a counter, seen from the side), the bright steel ends of the three spring
   plungers (about 4 mm across, 14 mm inside the drum's foot) can be glimpsed in a narrow band of directions. They must
   stand free to click, so they cannot be capped; buy the black-oxide plunger body if the page offers the same size
   (brief 10.48 item 9).
9. **No glass fibre near food; cleanable; replacement cartridges:** glass-free filter (cut from a Filtrete furnace filter
   for the first build), carbon closed in stainless cloth, one cartridge you lift out by hand; you make three at home.
   Every dirty part has a cleaning method.
10. **USB-C plug out shows the PCB:** a closed black shroud round the socket; with the cover out you see only black
   nylon and the socket's mouth (one 10 mm marker strip on the board's underside, by hand).

## Do these in order

1. **Glass dome quote:** paste [order/glass_dome/P1_glass_dome_request.txt](order/glass_dome/P1_glass_dome_request.txt)
   into an email with the drawing PDF and DXF from the same folder; send it to three pan-lid factories
   ([P1_glass_dome_RFQ.md](order/glass_dome/P1_glass_dome_RFQ.md)). Day 1: longest lead. (Unchanged since r3.)
2. **Before paying anything:** [VERIFICATION.md](VERIFICATION.md), "Check before you pay" (McMaster pages, the ball
   plunger 85015A46's data, the head board's white mask and its r4 parts list).
3. **Buy the bought parts:** [order/PURCHASE_LIST.md](order/PURCHASE_LIST.md), motor, battery and cables first. Send the
   two sample requests (product-grade filter media, honeycomb carbon) the same day.
4. **Order the made parts:** [order/ORDER_GUIDE.md](order/ORDER_GUIDE.md) (boards, printed, sheet and machined parts).
   The printed, machined and sheet parts are ordered from **PCBWay** (your instruction of 1 December; brief 10.50): only the
   supplier changed, not the design. For each part the guide names PCBWay's process, material, colour and finish (for
   example MJF, HP-PA-12, black dyed; Aluminum 6061-T6, Anodized Type II, Black; Laser cutting, Stainless steel 304). Those
   words were read in search results: see them on PCBWay's form first ([VERIFICATION.md](VERIFICATION.md), list G). The
   boards: the checked JLCPCB package or the PCBWay option ([pcb/PCBWAY_ORDER.md](pcb/PCBWAY_ORDER.md)); you choose.
5. **Print at home:** light tray and window segments (white PETG), button and USB cover (black TPU, or ordered), the
   cartridge's tools.
6. **Make three filter cartridges:** [guide/FILTER_CARTRIDGE.md](guide/FILTER_CARTRIDGE.md) (about 4 days, mostly
   curing: start early).
7. **Build it:** [guide/ASSEMBLY.md](guide/ASSEMBLY.md) (inserts first; the rim is closed upside down), then "Using it".
8. **Keep it clean:** [guide/CLEANING.md](guide/CLEANING.md).
9. **Firmware** (to be written): [firmware/REQUIREMENTS_r4.md](firmware/REQUIREMENTS_r4.md).

## Status (1 December 2026, release r4; last export 07:34 UTC)

**Finished, in the 3D model and on paper:**
- Every part of your notes is designed, modelled, checked by an engineer who did not design it, and corrected: the rim,
  the twist-lock and air gap, the filter cartridge, the head (button, lit chamfer, USB port, closure), the circuit-board
  models. The lead's rulings are `PROTO_BRIEF.md` sections 10.15 to 10.49.
- The whole-lid assembly: `cad/p1/out/P1_assembly_r4_step.zip` (unzips to one STEP file of 70 MB). It was read back after
  export: 253 named parts, every solid valid, true colours, only the glass see-through; 127.60 mm high (132.80 mm at
  the worst with the design glass; limit 133.0); 1,456 g.
- The order package (`order/`), the purchase list (49 lines, about USD 850 est. without the options), the assembly guide,
  the cartridge guide, the cleaning guide, the rules for the firmware.
- A final independent check of the release as you receive it (`docs/r4/FINAL_CHECK.md`) and its corrections
  (`docs/r4/FINAL_CORRECTIONS.md`). The release note is `docs/r4/RELEASE_r4.md`.

**The model's own checks:** the first complete run of every check on the finished model (1,044 rows, 110 minutes, 1 December) passed 1,033 rows: no two parts overlap anywhere, the twist-lock and the cartridge go on and come off on their paths, the air sections, the height and the wall rules hold. The 11 rows that failed were each looked into (`docs/r4/FULL_CHECKS_r4.md`): nine were check rows that did not yet know the new parts or measured the wrong place, one is the rim's designed figure, and one was real but only in the drawn wiring (two wire ends and a plug a few tenths of a millimetre out of place: corrected). Those rows were run again and pass (69 rows from a fresh build, none failing, and again no overlap between any pair of parts). The whole 110-minute run was not repeated after these corrections.

**Not done:**
- **Nothing of r4 has been built.** Every check is a check on the 3D model or a calculation.
- **The firmware is not written**; its rules are collected in `firmware/REQUIREMENTS_r4.md`.
- **No shop page was opened** from the design machine (its network does not allow it): every link and McMaster number
  was read in search results. Open each page once before you pay; `VERIFICATION.md` has the list.

**Known limits of this release (so that you see them before you find them):**
- The three spring plungers can be glimpsed from a few degrees below the air gap (item 8 above).
- The nut's lock screw shows as a bright 1 mm stub until you put the black silicone dot on it (item 5 above).
- Four thin places are accepted with a question to the supplier: the cartridge cap's 0.60 mm ledge, the head cap's
  0.8 mm pocket skins and 0.55 mm lines beside the lit band, and one 0.95 mm place on the fan's inlet (`ORDER_GUIDE.md`).
- The thicker foot edge of the drum (1.0 mm, it was 0.36 mm) takes 4.3 % of one fresh-air section; it is not the
  smallest section of that path (brief 10.49).
- The pan silicone on the list is a red high-temperature sheet without a food statement; a food-grade red sheet is
  listed beside it if you prefer it (brief 10.30, 10.47).

**UNCONFIRMED (check or test before relying on it):**
- Every shop link and McMaster number (above).
- PCBWay's order-form words for the made parts, and **whether PCBWay dyes MJF nylon black** (its page shows black only as
  spray paint; the order guide, section 2, says what to do). Research: `research/R14_pcbway.md`.
- The Amazon motor four-pack: very probably a different motor from the one the design uses. If you still have the link
  you saw, compare it with the purchase list's line 1b before buying; the three ruler checks are in the assembly guide.
- The ball plunger 85015A46's force, travel, length and which end has its slot; hence the twist torque (est. 1.0 N m or
  less) and the "no play" setting. Read its page first.
- How even the lit chamfer is (item 4 above): tuned with ten-minute home prints and the phone-torch bench test, before
  the head cap is ordered.
- The button's feel and tilt (item 3 above): tested with a home print before the cap is ordered.
- The filter's life (20 h of fan running, est.), the Filtrete media's heat check, the honeycomb carbon sample.
- The stiffness of the upper lid on the lower lid (0.20 mm or less at the head's top under a 50 N side push, est.): the
  first-fit checks of the assembly guide prove it on the real parts.
- The model's remaining open points are in the packages' hand-over notes (`docs/r4/HANDOVER_*.md`).
