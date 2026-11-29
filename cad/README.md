# PanHalo - parametric CAD, exports and studio renders

Fume-capturing pan lid: clear glass dome, a central battery fan module ("power puck" + grip head) above the glass, and a
filter cartridge in a stainless basket under the glass. Everything is generated from one parametric CadQuery model.
This README is a cold-start guide. Read "Status" first.

## V4 (current: lead decisions section 10 + rulings rounds; basket step = CFD winner step50w, assumed)

V3 below is kept unchanged as the record (`panhalo_v3.py`, `out_v3/`, `renders/v3_*.png`, PARAMS.md).
V4 = `panhalo_v4.py` -> `out_v4/` (STEP `panhalo_v4_assembly.step`), `make_renders_v4.py` -> `renders/v4_*.png`,
`PARAMS_v4.md` (with **Open items** and **Supplier notes: stainless basket** at the end), viewer test copy `viewer_test_v4/`.
Status: all checks pass (exit 0, interference 0); one tracked OPEN item (cone open area 12.67 vs 13.0 cm2).
Finals: `renders/v4_{hero,hero_siliconerim,side,top,low,section,exploded,groups,vs_v1,clearance,pan_sizes}.png`,
`renders/v4_viewer_check.png`; `renders/v4_draft_*.png` are drafts. Hero camera: `out_v4/scenes/v4_main.json`.
If the CFD names `step50` instead: `python3 panhalo_v4.py --set step_variant=step50` (or change the PARAMS default), then
re-render section, exploded, low, groups, clearance (and the exterior views, where the basket shows through the glass).

```bash
python3 panhalo_v4.py                          # ~6 min: build, checks (interference, removal sweeps), exports -> out_v4/
python3 panhalo_v4.py --set step_variant=step50 --set nozzle_gap=2.5      # knobs, see PARAMS_v4.md
python3 panhalo_v4.py --params-md               # PARAMS table (PARAMS_v4.md adds a header and the open items / supplier notes)
python3 plot_section.py out_v4/section_profiles.json out_v4/section_check.png [--zoom]
nice python3 make_renders_v4.py --draft --shots side,section   # 2 threads, low samples
nice python3 make_renders_v4.py                # finals (3 threads, heroes 128 spp, others 64), one scene at a time
```

**What changed against V3**
- One seat plane: all four pans at z -73; height above every pan rim 133.0 mm; head top 60 mm above the glass.
- Basket (0.35 mm 304/316, one part): solid drum dia 148 to z -36; flange r 50-74 falling 1.0 mm outward (underside -36 at
  r 50, -37 at r 74, drains to the drum corner, no lip); perforated cone r 50 -> 41, z -36 -> -43 (38 deg), R1.5 T2.0 holes
  (5 rows, 717 holes, web 0.5, lowest edge 1.0 mm above the dish floor, highest 0.9 mm below the bend); 2 x 40-mesh sleeve
  inside the cone; flat solid drip dish dia 82 (underside -43); welded ledge ring at -31.05 for the frame seal.
  `step_variant` (base / step50 / step50w) switches the step in one setting.
- Cartridge: frame dia 146, pleat field dia 138 (0.108 m2), pack -21/-31; cap cone to (r 74, -17.9), nozzle lip r 76 with a
  2.0 mm gap set by 12 ribs; flared chimney mouth. Carbon plug 66 x 22 raised 1.75 mm; guard to plug 1.25 mm (open item).
- Puck: one drum dia 123, z +0.3 to +27. Inlet = the shadow gap at its bottom edge. Outlet = one seam: face z 18.45-23.0
  (4.55 mm), passage 30 deg above horizontal, 6.5 mm long, 3.72 mm normal width; sharp lower lip (1.5 mm wall, no round
  below); R4 cap band above; 4 recessed matte-black struts 1.2 mm. Deck underside +10.2 outboard of r 38.5, hub flange r 54,
  hub step and the turn into the annulus R3.
- Steel trim 5 mm (r 157.4-162.4), frit band to r 66, opal halo.
- Renders: transparent-edged softboxes (`transparent_softboxes`), `steel_basket` (brushed, lathe-turned dish) and, where the basket is seen through the glass,
  `steel_basket_glass` (darker, soft horizontal bands from a height ramp, `zbands` in render_scene.py); low view has an
  extra strip light under the lid for the dish highlight; sheet
  parts with a >= 1 mm blue-grey stroke in `plot_section.py` and the section/clearance overlays, no baked titles, plain
  labels. Viewer: default/exploded/cut-away views auto-fit to about 80 % and are centred (interface unchanged).

**Key V4 numbers (out_v4/checks.txt)**
- Heights: +60 above the glass, -43 dish underside; 133.0 above every pan rim. Food room: 30.0 under the dish, 37.0 under
  the flange at r 50 (36.0 at its drained outer edge). Glass 43.5 above the seat plane at r 100.
- Fresh-air path (cm2): inlet shadow gap 18.9; under the skirt 17.9; under-deck 17.15; hub annulus 13.2; posts 22.0;
  upstream of the lip 19.1; **nozzle 9.25 (narrowest, 2.00 mm, 4.3 m/s at 4 L/s)**.
- Fume path (cm2): **perforated cone 12.67 open (narrowest, 3.2 m/s)**; mesh face 28.7; plenum over the dish 30.0; plenum
  over the flange at r 50 14.6 (4.65 mm); media 0.108 m2; clean plenum entry 15.0; honeycomb 34.2; impeller eye 13.2; seam
  entry 13.04 / net of struts 13.48 / exit 14.36.
- Removal: cartridge + basket 20 deg turn and 60 mm drop, puck 30 deg turn and 30 mm lift, zero contact; bayonets hold
  without the turn. Finger clearance 10.1; cell to PCB 1.15.
- Mass **1,094.7 g** (target 1,100, limit 1,120); all-silicone rim variant 1,084.8 g. Basket + sleeve + band 75.9 g (see the mass correction below).

**V4 conflicts / open points**
1. Cone open area 12.67 cm2 vs the 13.0 cm2 the interior CFD modelled (tracked; limited by the band between the margins).
2. Guard-to-plug gap 1.25 mm vs D1 3 mm (tracked; document pass).
3. Seam net area varies along the inclined passage (13.04 entry, 13.48 at the struts, 14.36 exit); the 13.0-14.0 band is
   met at the strut row. The exterior CFD file shows 19-23 / 3.46 mm; 4.55 mm face was needed for 13.0-14.0 net.
4. The impeller eye (13.2) is close to the narrowest fume section (V3 fan, unchanged).

**Touch-up (lead 12.3 items 10 and 16; no dimension, area or mass total changed)**
- Labels in `mass_table.json`, `parts.json`, `render_parts.json` and `section_profiles.json` checked against the geometry:
  honeycomb 66 x 22; 4 struts; G1-G5 LSR; 20 mm frit band at the hole; no icons on the top cap; trim 0.3 x 5; basket label
  from the step parameters; gaskets "1.2 mm modelled, 1.5-2 tracked"; nut locking tab, exhaust NTC bead and magnet flagged
  as not drawn; head board, sleeve and hook labels tidied.
- Struts straight in the mould pull (`strut_lean_deg` 0, was 30): no lifters; blade 1.2 mm, recess 2 mm, seam net 13.48 cm2
  unchanged. Strut mass 0.07 -> 0.06 g; every group mass and the 1,079.3 g total unchanged.
- (Superseded) The outer-deck board of this touch-up is withdrawn; see the next block.

**Fan electronics at the neck foot (lead 12.6, variant C2; brief docs/_d4_pending/fan_board_for_cad.md)**
- What was added:
  - Aluminium plate dia 40 x 1.5, flush as the skin centre (z 25.5-27.0). The PBT boss ring is moulded on its underside, and it has a dia 2.6 lead hole.
  - Fan board dia 33 with a 4.0-wide tongue to r 22 at 289 deg, z 27.20-28.00 on a 0.2 gap pad. Parts to z 31.00.
  - Motor-lead bundle up the stator stem.
  - Main flex at y -15.5, 12 wide, with one S-fold (29.9 long).
  - Neck heat shield: PPS ring at z 35.05-36.05 in a 0.3 groove, plus a film dia 46 with the flex slot and USB-C notch. Ring OD 47.5, not the brief's 46.5, which would not reach the groove.
  - Low-emissivity film under the head.
- Hall switch, tail and bead:
  - Hall in the deck flange pocket at 289 deg, 3.53 above one of three magnets (2 x 1 x 2) in the chimney rim.
  - 5-trace tail (1.8 wide) through the hollow service strut at 289 deg (2.5 thick, slot 2.0 x 0.4) and a 2.0 x 0.5 groove in the skin underside (1.0 of skin left).
  - Exhaust NTC bead in the seam roof at 295 deg.
- Seam net area 13.48 -> 13.43 cm2 (13.20 at the bead section). The narrowest sections are unchanged.
- Fire thermostat: first not drawn (no fit on the inlet guard or the seam roof); now on the fan board, see below.
- Basket and cartridge details:
  - G10 ledge land widened to 2.0 (ledge r 71.0); nut posts 0.4 clear of the cap.
  - Mesh sleeve: open mesh from 1.0 above the dish floor, with a solid band below (mesh face 25.98 cm2).
  - Basket and cartridge hold as drawn, and what is still missing: PARAMS_v4.md, open item 10.
- **Thermostat and basket hold (lead 12.6 items 8 revised and 13):**
  - **Thermostat:** strip-type bimetal thermostat 20 x 7.3 x 3.8, 1.0 g, on the plate in a fan-board cut-out (x -10 to 10, y 4.5 to 11.8, z 27.10-30.90), 5.2 or more from the shield, film, flex, neck and USB-C.
  - **Basket rim:** curled inward as a hem (r 73.30-74.0, top -19.4 unchanged), snapping over the G5 bead (0.32 interference). Three notches take three cap-skirt ribs at 30/150/270 deg.
  - **Snap checks:** pulled up, the cartridge is stopped (49.3 mm3) and is free after a lift of 1.35.
  - **Open items:** the ramp, detent and 1.5 mm spring travel stay open (PARAMS_v4.md item 10).
- **Mass correction found while drawing the hem.** The old outward rolled rim's profile crossed itself, so the solid subtracted about 0.66 cm3 instead of adding the roll. Every earlier V4 basket mass was about 7 to 8 g low (57.8 / 61.1 / 63.4 g quoted). With the hem the basket is 71.1 g, which checks against the sheet area x 0.35 (about 9.2 cm3 less the holes).
  - The hub profile also has a tiny crossing in the thread at r 44.1-44.75, z -5.65 to -5.35 (about 0.05 mm2, under 0.05 g). Left as is.
- **Mass now 1,094.7 g** (all-silicone rim 1,084.8 g; was 1,087.3 / 1,077.4).

  | Group | Before (g) | After (g) |
  |---|---|---|
  | glass | 542.4 | 542.4 |
  | rim | 119.2 | 119.2 |
  | hub | 63.2 | 63.2 |
  | basket | 68.2 | 75.9 |
  | cartridge | 84.4 | 84.4 |
  | puck | 125.3 | 125.0 |
  | head | 84.6 | 84.6 |

  - The thermostat's 1.0 g comes out of `misc_not_modelled` (7.55 -> 6.55). The board cut-out takes 0.30 g off the board and pad.
  - Every drawn body is in the total; there is no `extras_not_in_total` block.

  | Group | Before (g) | After (g) |
  |---|---|---|
  | glass | 542.4 | 542.4 |
  | rim | 119.2 | 119.2 |
  | hub | 63.2 | 63.2 |
  | basket | 65.7 | 68.2 |
  | cartridge | 84.3 | 84.4 |
  | puck | 120.7 | 125.3 |
  | head | 83.8 | 84.6 |

## Status (read first) - V3 = final V2 architecture

| item | state |
|---|---|
| `panhalo_v3.py` | **current model.** Built to the V2 spec draft D1 as amended by `docs/V2_lead_decisions.md` (sections 3, 4, 8 and 9, incl. the 9.2 flat cartridge) and the lead's render review. Runs clean end to end: build, all checks (interference 0 pairs, removal sweeps, flow areas, headroom, mass), STL, half-section STL, STEP, viewer pack, section JSON. Exits 1 if any check fails |
| `out_v3/` | consistent with the current code (see "Outputs") |
| renders | finals `renders/v3_*.png` (Cycles CPU, OIDN-denoised; heroes 128 spp, the rest 64 spp); drafts `renders/v3_draft_*.png` |
| web viewer | `out_v3/viewer/model.bin` (2.9 MB) + `model.json`, checked in headless Chromium: hero, explode and section work -> `renders/v3_viewer_check.png` |
| `panhalo_v2.py`, `out_v2*/`, `v2*` / `v2b*` renders | V2b (superseded), kept for comparison; `make_renders.py` still renders them |

## Rebuild and re-render

```bash
cd /home/user/panhalo/cad
python3 panhalo_v3.py                       # ~4 min: build, checks, STL, STEP, viewer pack, section JSON -> out_v3/
python3 panhalo_v3.py --no-step --no-interference --no-sweep   # quick (~1 min)
python3 panhalo_v3.py --set glass_R=180 --out out_test         # any PARAMS key; see PARAMS.md
python3 panhalo_v3.py --params-md           # PARAMS reference (PARAMS.md = short header + this output)
python3 plot_section.py out_v3/section_profiles.json out_v3/section_check.png [--zoom]   # 2-D plot of the section JSON

# renders (Blender bpy, Cycles CPU, 3 threads, one scene at a time); about 25 min for the full set
python3 make_renders_v3.py                  # all finals -> renders/v3_*.png
python3 make_renders_v3.py --draft          # half size, 24 spp -> renders/v3_draft_*.png (about 2 min)
python3 make_renders_v3.py --shots hero,side --spp 64 --spp-hero 128

# viewer check: copy the pack next to the test page, serve it, screenshot with Playwright (software GL)
cp viewer.js out_v3/viewer/model.bin out_v3/viewer/model.json viewer_test/
cd viewer_test && python3 -m http.server 8765 &
node shot_viewer.js   # Playwright script (software GL flags); http://localhost:8765/index.html /tmp/vshot   # writes _a/_b/_c.png
```

Shots: `hero` and `hero_siliconerim` (1600x1200, 12 in cast-iron pan, a 78 mm roast standing above the rim), `side` (7 deg),
`top` (straight down), `low` (from 13 deg below, lid floating: basket and slot exit through the glass), `section` (orthographic
half section, parts coloured by air path, with arrows and a legend), `exploded` (1400x1750), `groups` (puck, cartridge,
lid + basket), `vs_v1` (same scale as the founder's V1 module), `clearance` (10 in seat, 76 mm roast, dimension lines),
`pan_sizes` (10 / 11 / 12 / 12.5 in). Text, arrows and dimensions are drawn with PIL from the known camera.

## The design in one paragraph

Glass 280 x 3.0 mm, spherical R 172 (edge at z -65.8), one 92 mm hole, graphite frit bands (12 mm at the hole, 8 mm at the
edge). A black PPS hub passes the hole from above. Its flange carries the puck bayonet lugs, its sleeve the nut thread, and
its well the cartridge L-slots, with 6 ribs across the 13.2 cm2 make-up annulus. A threaded PPS nut clamps the glass from
below between two silicone gaskets; its 6 posts land on the cartridge cap at r 58. The air-wash slot runs from 6.5 mm at
r 42 to a 3.7 mm exit under the glass at r 74; there is no check-skirt (9.2). The cartridge (9.2: flat mini-pleat disc,
up-flow) loads from below:
- an ember-orange cap whose cone (r 42-74, z -13.5 to -17.5) is the slot floor, with a skirt to z -21;
- a flat pack of straight parallel pleats (real zig-zag; pitch 2.5, depth 10, field 132 mm) in a 140 mm frame with two
  comb ribs, potted to the cap skirt;
- a wedge-shaped clean plenum under the cap;
- a chimney with the 66 x 22 carbon honeycomb (cell pattern modelled), bayonet ears and lip seal.
It hangs in a 148 mm bead-blasted basket: rolled rim, plain 3 mm band, 40 % hex-perforated band (z -22.5 to -34) with the
mesh sleeve, 2 mm raised lip, flat tray (underside -36). The fume path runs: band, down the 3.6 mm annular gap, inward
under the pack, up through the media, chimney.

The 123 mm puck (top +27) has a near-vertical side, a 5 x 2.5 soft top edge, a 1 mm crown and one 4 mm reveal at
z 15-19, aimed 15 deg up. The 8 mm cap above the reveal is the dominant disc; matte-black liners and 8 recessed leaning
struts sit inside the reveal; the black PPS bayonet hooks are hidden in the foot shadow. Inside: an 80 mm 11-blade
backward-curved wheel (at least 1 mm off the bellmouth), an outer-rotor motor, a felt-lined collector with a dog-leg drop
lip, and a perforated guard. A 50 mm neck (10 mm tall) carries a 74 x 23 grip head: the 18650 pack lies across, a split
round PCB sits beside it (1.15 mm gap), USB-C at the back of the neck, a 44 mm floating-cap button, and a 45 deg opal halo
in 3 segments with black dividers (2 lit = Medium). Rim: stepped silicone (r 124.3-166) with a 20 mm, 0.3 mm
brushed-steel trim band; the silicone rolls down in a bullnose below the band. A 10 in seal fin sits under the glass; the
11 / 12 / 12.5 in land is below the glass edge.

## Key results (`out_v3/checks.txt`)

* **Heights:** +60.0 above the glass at the hole (puck top +27, neck 10, head 23), tray underside -36. Lid 332 mm diameter,
  138.6 mm tall overall. Above the pan-rim plane: 126.0 mm on the 10 in seat (0.380 of the diameter, rule <= 0.38);
  133.0 to 133.9 mm on the 11 to 12.5 in seats.
* **Headroom (8.1):** tray underside 30.0 / 37.0 / 37.4 / 37.9 mm above the 10 / 11 / 12 / 12.5 in seat planes
  (z -66.0 / -73.0 / -73.4 / -73.9). Glass at r 100 above the 10 in plane: 36.5 mm (underside), 40.2 mm (top surface).
* **Mass (g):** glass + frit 541.4, rim 139.2 (silicone + 0.3 mm steel trim), hub / nut / gaskets 67.5, basket + sleeve 64.0,
  cartridge 83.2, puck 118.5 (incl. 8 g not modelled), head 83.8. **Complete lid 1,097.6** (limit 1,100; lead estimate
  1,050-1,090). Dome assembly 748.1, dishwasher load 812.1, twist-off power puck 202.3.
* **Flow areas** (cm2, CAD / spec 3.3; m/s at Medium 4 L/s): inlet gap 37.6 / 25.1; under-deck 15.3 / 15.3; annulus 13.2 / 13.2;
  slot inlet 17.2 / 17.2; slot at posts 21.3 / 19.1; slot exit 17.2 / 18.7 (2.3 m/s); basket band 21.4 / 40.2;
  annular gap 16.3 (12.8 net of mesh, 3.1 m/s); dirty plenum entry 20.5; clean plenum at chimney 11.4 (3.5 m/s);
  media 0.099 m2 (9.2 target 0.10); honeycomb 34.2 / 34.2; eye 21.2 / 21.2 (13.2 net of hub); reveal net of struts
  13.1 / 17.2 (3.05 m/s; 4 mm reveal by lead review).
* **Head:** pack (19.3 x 67) min wall 1.76 mm, bare 18650 2.15 mm; pack to PCB 1.15 mm; undercut 12.0; finger clearance 10.2 mm.
* **Assembly sweeps:** cartridge + basket turn 20 deg and drop 60 mm with zero contact (and the ears catch without the
  turn). The puck turns 30 deg and lifts 30 mm with zero contact (and the hooks catch without the turn). The hub passes
  the hole (max r 44.75 vs 46). The nut threads on from below. The wheel runs at least 1.09 mm from the bellmouth.

## Deviations from the spec (smallest change that works; all parametric)

1. **Cartridge (9.2)** is modelled as ruled: cone cap, flat straight-pleat pack, wedge clean plenum, 148 mm basket.
   The R 172 glass gives a 3.7 mm exit gap at r 74 ("about 4"). The basket band is 21.4 cm2 open (40 % of an 11.5 mm band,
   -47 % against the D1 table). The narrowest fume sections are the annular gap net of the mesh (12.8 cm2) and the clean
   plenum entry at the honeycomb (11.4 cm2, 3.5 m/s): flag both for the CFD / filter rig.
2. **Rim:** the 10 in seat (r 128) lies under the glass (underside -55.4), so an L-shaped silicone seal fin hangs to the
   z -66 seat plane. The 11-12.5 in seats lie outside r 136, where the glass edge reaches -71.1, so they sit on a land at
   -73.0 to -73.9. Larger pans therefore stand about 7 mm lower and their height above the rim is 133-134 mm (0.40). The 0.38
   rule holds on the binding 10 in case; diameter 332 (8.4: about 330) keeps 126.0 / 332 <= 0.38.
3. **Battery access:** a side drawer (spec 7.6) cannot pass the pack. In a 23 mm head the 19.3 mm pack reaches z 58.1,
   above the side wall (17.4 mm of opening under the halo). The **service top cap** (button + top land + halo, one screw
   under the button) comes off and the pack lifts straight up (pack corner r 34.9 < opening r 35.7).
4. **Puck (8.5 + lead review):** 4 mm reveal at z 15-19 (D1: 5 mm at 19-24) leaves an 8 mm cap above it; net reveal area is
   13.1 cm2. To keep the dog-leg under the 2 mm drop lip open (15.4 cm2), the lower felt ends at r 50.5. Top edge 5 x 2.5
   (R6 asked: an R6 would leave no vertical side). Finger clearance 10.2 mm (brief 12; neck fixed at 10 by 8.5).
5. **Mass** 1,097.6 g is inside the 1,100 g limit but above the 1,050-1,090 estimate. The rim (with its steel trim) and the
   R 172 glass are 62 % of the lid. Gaskets stay 1.2 mm: 9.8's 1.5-2 mm would add about 2-5 g and is a tracked open item.
6. Thread modelled as annular ridges (real part: 4-start). Sleeve inner round R 2.4 (R 4 asked; the wall is 2.75).
   Basket hook detail, the chimney magnet and icons (deleted by 9.6) are not modelled.

## Known issues / open points

* **Reveal line of sight:** the drop lip blocks the view to the wheel only from more than about 15 deg above horizontal.
  Below that, a straight chord passes through the collector, so the side and low renders are shot at +7 / -13 deg.
* 8.1 asks the glass to be 38 mm above the 10 in plane out to r 100: the top surface is (40.2), the underside is 36.5.
* The inlet gap reads 14 mm tall at the puck edge (the R 172 glass falls away fast). Its effective area is 37.6 cm2.
* STEP is 58 MB (pleats, 960 honeycomb cells, 564 basket holes are real geometry). Interference and sweeps use solid
  envelopes for the honeycomb, basket and guard (conservative).
* The mass margin is 2.4 g: the 3.2 mm glass or thicker gaskets would exceed 1,100 g; an all-silicone rim saves about 35 g.

## Outputs (`out_v3/`)

| file | content |
|---|---|
| `stl/` | per-part fine STLs (plus `pan_10in`, `pan_11in`, `pan_12in`, `pan_12_5in`, handles, `food_clearance`) |
| `stl_section/` | half-section STLs (y >= 0) |
| `stl_viewer/`, `viewer/model.bin`, `viewer/model.json` | web viewer pack (z = 0 at the pan floor; `translate` recorded), groups context / dome / cartridge / basket / puck / head, explode vectors (puck and head up, cartridge and basket down, nut down, rim outward via `explode_radial`) |
| `panhalo_v3_assembly.step` | STEP assembly (58 MB), one sub-assembly per group, coloured |
| `parts.json`, `render_parts.json` | part manifests (material, group, role, explode, STL paths) |
| `section_profiles.json` | closed r-z half-section outlines per part (CAD frame) with name, materials, group, mass group, role; `features_rz` for features off the section plane (posts, hooks, lugs, struts, ears; pack envelope); `levels`, `flow_paths` (arrow polylines), pan seats |
| `checks.txt`, `checks.json` | all checks, the flow-area table and the mass table |
| `mass_table.json`, `params_used.json` | mass by part and group; parameters used |

## Files

| file | purpose |
|---|---|
| `panhalo_v3.py` | the model: `PARAMS`, `Profile` (lines / arcs / splines / fillets), `GlassGeom`, `derive()` (slot roof / floor, rim outline, crown), one `build_*` per part, `registry()`, checks, mass, exports, CLI |
| `PARAMS.md` | generated parameter reference |
| `make_renders_v3.py` | V3 shot list, scene JSON, PIL overlays |
| `render_scene.py` | Blender studio renderer (materials incl. V3 set, softbox rig, per-part `scale_xy`) |
| `export_viewer_meshes.py`, `viewer.js`, `viewer_test/` | viewer pack, viewer (V3 materials, radial explode), test page |
| `plot_section.py` | 2-D plot of `section_profiles.json` (V2 and V3 formats) |
| `v1_stl/` | the founder's V1 module meshes (used by the `vs_v1` shot) |
| `panhalo_v2.py`, `make_renders.py`, `out_v2*/` | V2b, superseded |

Coordinates: z up, axis = z, **z = 0 at the glass top surface at the hole edge (r 46)**, mm. Section plane y = 0.
