# Round r4: the lead's notes for the release step (integration, order package, guides, final check)

Collected from the packages' hand-overs, checks and audits while they were being corrected (30 November 2026). The
packages' final hand-over notes win where they say something newer. Rulings are in `proto/PROTO_BRIEF.md` 10.15 to 10.40.

## For the integration engineer (shared files)

1. `fits.py`, `PROCESS`: add the home-printing processes that parts already name: `FDM` (tools M-X01, M-X08, M-X09),
   `FDM_PETG` (light tray M-G06, window segments M-G08) and `FDM_TPU` (button M-G03, USB cover M-G07): wall 0.8 (TPU 0.6),
   slot 0.5, hole 1.0 mm, all (est.) (brief 10.39 item 6, 10.40 item 5).
2. Part numbers: every different bought screw has its own BP number (the head's M2 flat heads and the M3 column and collar
   screws must not share one; audit HG-15). Rename in the modules' titles only if it is a one-line change per part;
   otherwise list it in `INTEGRATION_findings.md`.
3. `part_style.py`: gasket G1 black (10.32); pan silicone S1 opaque red (10.30); every heat-set insert brass; the head
   board M-E01 white with gold pads, the fan board green (10.31); light tray and window segments white; button and USB
   cover black TPU; new parts of the packages: the pilot sleeve M-F02, the plunger plugs M-F04, the screw caps M-F05
   (10.37 item 10), the latch bolt M-G09, the practice block M-X10, the cartridge's tools M-X08 and M-X09. Every new
   name is in the packages' hand-over notes, section "changes needed in shared files".
4. `checks.py`: call `r4_checks_cart`, `r4_checks_rim`, `r4_checks_joint`, `r4_checks_head`, `r4_checks_boards`. Two rim rows
   (RIM-35, RIM-36) fail until the purchase list and the assembly guide are updated: they are the documents step's, and
   must pass in the final run.
5. Quantities that differ from "one per lid": head base M-G01 x 2 (10.35 item 7), latch bolt M-G09 x 2, practice block
   M-X10 x 2, screw caps M-F05 x 8 (four fitted, four spare), plunger plugs with spares as their hand-over says, three
   cartridges' worth of cartridge parts (frame M-C10 and what its hand-over lists).
6. Colours of the cartridge in the STEP (cart check finding 6): frame M-C10 and grid M-C11 natural grey (10.29), the pack white, the lip G11 and the carbon in their true colours.
7. The pictures the founder will look at first: the lower lid alone from above (the three lock blocks must read as part
   of the hub, not as tabs), the fresh-air inlet from glass level, the rim from above and from a low angle (no screw),
   the head from above lit and unlit, the head's left side (the dia 2.0 release pinhole), the open USB port from five
   directions, the whole lid from below through the glass (no bright screw head: 10.37 item 10).

## Late changes of brief 10.41 and 10.42 (1 December; they win over older text)

- The four **column screws are the low-head 92855A309** (2.0 mm key), closed by four black caps **M-F05** (order 8). `checks.py` ALLOWED: `M-F05:screw-caps` with `M-FW01:lower-drum` (crush ribs). The collar screws stay 91292A112.
- The drum top's outside is raised 0.55 mm near the neck (skin 1.8).
- The cartridge's two plenum rows carry the ruled limits; the cap's 0.60 roof is a listed exception with a question to the shop.
- Assembly guide: caps M-F05 go in after the column screws (thumb); a 2.0 mm hex key is needed for the column screws (add it to the tools and to the purchase list if no key set on the list has it).

## For the order-package engineer

1. Pan silicone S1: **two sheets of opaque red food-grade silicone**, not the transparent sheet now on line 12 (10.30);
   the sheet size must give the ring and one spare ring (the bonded ring is destroyed when the rim is opened).
2. A black silicone sheet for the gasket G1 (10.32); white PETG filament for the light tray and segments; black TPU
   filament for the button and the USB cover if the founder prints them (or their JLC3DP process as the head's hand-over
   says); the 1.3 mm hex key (10.35 item 4); the soldering iron and the two insert tips (10.23).
3. The ball plunger 85015A46: its data is UNCONFIRMED; "open the page and read force, travel, body length and which end
   has the slot" is on the check-before-you-pay list (10.33).
4. Questions to the machining shop that a ruling asks for (10.37 item 5c, 10.39 item 1) go into the order guide only if the
   corrected model still has those walls under 0.8 mm: read the packages' final hand-over notes.
5. The head board is ordered with **white solder mask and black print** and with the r4 parts list
   `proto/pcb/head_board/fab/P1_M-E01_head-board_bom_jlc_r4.csv` (all eighteen LEDs white, 10.35 item 2); the released
   list (amber and red LEDs) stays in the folder as the stated alternative.
6. The motor: brief 10.25 (the design stays on the two-piece listing; the four-pack is a stated option with its three
   ruler checks).

## For the guides

1. The head's cap is opened by pushing the 1.3 mm hex key (or an opened paper clip) straight into the pinhole on the
   head's left side and turning the cap clockwise (10.38). It is opened only to change the battery pack.
2. Light: white patterns only (10.35 item 2). Button: hold 0.6 s to start; 45-minute auto-off (10.31).
3. Induction and electric hobs only with these cartridges (10.34 item 1); food cooked under this prototype is not eaten.
4. Heat-set inserts: practise on the block M-X10 first. The plungers are set once: turned in until the drum cannot be
   rocked, then backed off an eighth of a turn; then the plug with a touch of RTV108 (10.37 item 4).
5. First-fit checks from the twist-lock's definition: the sleeve cannot be moved by hand after the cure (10.37 item 6);
   "set the upper lid down level, then turn".

## Open items the founder must be told (for START_HERE and the final summary)

- Shop pages could not be opened from the design machine: every link and McMaster number was confirmed from search
  results only. "Check before you pay" lists them.
- The Amazon four-pack of motors is very probably a different motor from the one the design uses (10.25).
- The lit chamfer's evenness is an estimate (about 1.9 to 1 on the sides, 2.9 to 1 at the front); the bench test with
  home prints tunes it (10.35 item 3, 10.38 item 3).
- The plunger's force and the twist torque are estimates until the plunger's page is read.
- The firmware is not written; `proto/firmware/REQUIREMENTS_r4.md` collects its rules.
- Nothing of r4 has been built: every check is a model check.

## For the final check and the final corrections (added 01:35 UTC, 1 December)

State: the integration engineer's first export was at 00:44. After it the model changed three times: the fan-board screws
(brief 10.45 item 2), the head's follow-up (10.44: crush lands, grip ribs) and the lands' height (10.46). The lead re-ran
`python3 export.py` at 01:35 (log line in `AGENT_LOG.md` when it finished); `RELEASE_r4.md`'s numbers are those of the first
export until the corrections engineer updates them.

Known items to correct (the lead's rulings are in brief 10.41 to 10.47):
1. `checks.py` ALLOWED: the pair `M-G01:head-base` / `M-G02:head-cap` (the four crush lands, about 3 mm3: brief 10.44 item 2,
   10.46). Then the full `python3 checks.py` on the final model; its result goes into `RELEASE_r4.md`.
2. After the last export: `python3 part_list.py` (PART_LIST.md, out/fasteners_r4.csv) and
   `python3 review/sync_order_tree.py` (the order tree's copies: none missing, none stale).
3. `proto/guide/ASSEMBLY.md` against the purchase list and `out/fasteners_r4.csv` (found by the order-package engineer):
   the practice row says "2 + 2 + 1" but two practice blocks M-X10 are ordered (4 + 4 inserts, 2 plunger holes); the fan-board
   screws' row still says "UNCONFIRMED: r3 part" (they are McMaster 92095A177 with washers 93475A210); the tools list says the
   founder has the hex keys, but the purchase list buys a set (keep the set; the guide says which sizes are used: 1.3, 1.5,
   2.0, 2.5 mm); the gasket G1's sheet hardness must be the same in the guide and the purchase list.
4. The head's cap: the guide's step for the first fitting gets the line of brief 10.46 item 1 (if the cap is stiff in its
   last 2 degrees, a few strokes of a fine file off each of the four lands on the base).
5. The pictures of the head (renders and guide) were made before the follow-up: remake the ones that show the cap's side.

