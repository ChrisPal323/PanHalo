# PanHalo V4 - PARAMS reference

Generated with `python3 panhalo_v4.py --params-md` (mm, degrees, g/cm3). `[CFD knob]` marks values the CFD fix study may still move (lead decisions 10.4);
`[DEVIATION]` / `[V4]` mark changes against the section 10 numbers or against V3 (README, V4 section). V3 is documented in PARAMS.md. The basket step is switched with one key, `step_variant` (base / step50 / step50w, see `STEP_VARIANTS` in panhalo_v4.py; step50w is the default); `custom` uses the values listed. Open items and supplier notes are at the end.

**dome: glass + frit**

| key | value | meaning |
|---|---|---|
| `glass_R` | 172.0 | outer sphere radius (lead decision 8.2: R 172, edge at z -66) |
| `glass_t` | 3.0 | glass thickness (tempered soda-lime) |
| `glass_hole_r` | 46.0 | centre hole radius (dia 92) |
| `glass_edge_r` | 140.0 | glass edge radius (dia 280) |
| `contact_gap` | 0.03 | modelling clearance between touching parts (no coincident faces) |
| `frit_t` | 0.10 | graphite ceramic frit thickness (modelled as a thin separate ring on the outer surface) |
| `frit_hole_w` | 20.0 | frit band round the hole (r 46-66): hides hub, gaskets and the clamp-nut lip beyond the drum (10.3) |
| `frit_edge_w` | 8.0 | frit band width at the glass edge (r 132-140) |

**dome: stepped silicone rim + steel trim**

| key | value | meaning |
|---|---|---|
| `rim_r_out` | 166.0 | rim outer radius |
| `seat_r` | (128.0, 139.0, 149.0, 158.0) | pan-rim seat radii: 10 / 11 / 12 / 12.5 in pans (lead decision 8.4) |
| `seat1_z` | -73.0 | ONE seat plane for all four pans (10.2 item 1): the 10 in fin grows about 7 mm |
| `rim_land_z` | -73.0 | outer seat land (11 / 12 / 12.5 in) at r <= rim_land_r0; must clear the glass edge (-71.1) |
| `rim_land_r0` | 141.5 | land is flat inward of this radius, then slopes down outward |
| `rim_land_slope_deg` | 0.0 | flat land: 11 / 12 / 12.5 in seats on the same plane as the 10 in fin |
| `rim_lip_nose_r` | 137.0 | top lip starts here on the glass (over the edge frit) |
| `rim_lip_t` | 1.2 | top lip thickness at the glass edge |
| `rim_lip_nose_t` | 0.3 | feathered nose thickness |
| `rim_wrap_t` | 1.2 | silicone around the ground glass edge |
| `rim_grip_t` | 0.8 | silicone layer under the glass (r 124 .. 140) |
| `rim_flange_t` | 1.1 | outer flange (brim) thickness (the steel trim on top carries the stiffness) |
| `rim_bullnose_R` | 2.0 | outer edge bullnose (smaller: less silicone below the steel band, 10.6) |
| `rim_bullnose_deg` | 45 | bullnose sweep below horizontal |
| `rim_land_plate_t` | 1.2 | land plate under the glass edge (corner block cored from the inside) |
| `rim_fin_t` | 1.2 | 10 in seal fin wall thickness at the foot |
| `rim_fin_t_root` | 2.4 | fin wall thickness at the root under the glass (tapered: the 13 mm fin is not floppy) |
| `rim_fin_r_out` | 131.0 | 10 in seal fin outer face |
| `rim_foot_h` | 1.4 | 10 in seal foot height |
| `rim_rib_h` | 2.0 | locating rib height (11 / 12 / 12.5 in) |
| `rim_rib1_h` | 1.5 | locating rib height (10 in) |
| `rim_rib_w` | 1.0 | rib tip width |
| `rim_rib_lead_deg` | 30.0 | lead-in of the rib's outer face (from vertical) |
| `pan_wall_seat` | 3.0 | pan rim wall thickness assumed when placing the locating ribs |
| `trim_r0` | 157.4 | [V4 C1] brushed-steel trim: a slim bright line at the outer edge (5 mm wide) |
| `trim_r1` | 162.4 | trim outer radius (ends at the bullnose) |
| `trim_t` | 0.3 | trim band thickness |

**dome: PPS hub (inserted from above)**

| key | value | meaning |
|---|---|---|
| `hub_flange_r` | 54.0 | hub flange outer radius ([V4] 56 -> 54: opens the inlet path under the drum skirt) |
| `hub_top_z` | 3.7 | flange top / well rim (make-up channel floor) |
| `hub_step_r` | 50.0 | flange steps down to a thin clamping skirt outside this radius (V4: a ramp r 47 -> 51) |
| `step_round` | 3.0 | [V4 B] R3 on the hub step (make-up path) |
| `annulus_round` | 3.0 | [V4 B] R3 on the turn into the hub annulus (sleeve top inner edge) |
| `hub_skirt_t` | 1.6 | thin outer flange thickness above the gasket |
| `gasket_t` | 1.2 | G1 / G2 thickness (platinum silicone 50A) |
| `gasket_lip_h` | 1.3 | gasket inner lips reaching into the hole (centre the glass) |
| `sleeve_r_in` | 42.0 | sleeve inner radius (outer wall of the make-up annulus) |
| `sleeve_r_out` | 44.75 | sleeve outer radius (1.25 mm radial clearance to the hole) |
| `sleeve_z_bot` | -7.0 | sleeve end (slot inlet roof) |
| `sleeve_round` | 2.4 | inner bottom round of the sleeve ([DEVIATION] R4 asked; wall is only 2.75) |
| `well_r_in` | 35.2 | well bore radius (dia 70.4) |
| `well_r_out` | 36.5 | well outer radius (inner wall of the annulus) |
| `well_r_out_low` | 37.0 | thickened bottom of the well (carries the L-slots) |
| `well_z_low` | -6.0 | start of the thickened bottom |
| `well_z_bot` | -12.0 | well bottom |
| `hub_rib_n` | 6 | radial ribs bridging the annulus |
| `hub_rib_t` | 1.2 | rib thickness |
| `hub_rib_z_top` | 3.2 | rib top (just below the channel floor, rounded) |
| `lug_angles` | (90.0, 205.0, 330.0) | bayonet lugs (115 / 120 / 125 deg spacing, one orientation) |
| `lug_w_deg` | 20.0 | lug angular width |
| `lug_r` | (47.5, 55.5) | lug radial extent (outward tabs; inner end on the rounded flange step) |
| `lug_z` | (3.0, 4.2) | lug z extent |
| `lslot_angles` | (45.0, 165.0, 285.0) | cartridge ear angles in the locked position |
| `lslot_turn_deg` | 20.0 | bayonet turn of the cartridge |
| `lslot_w_deg` | 10.0 | L-slot leg width |
| `lslot_depth` | 1.0 | L-slot depth into the well wall (r 35.2 -> 36.2) |
| `lslot_z` | (-9.6, -8.0) | horizontal leg of the L-slot (vertical leg from the well bottom) |
| `thread_pitch` | 1.0 | sleeve / nut thread (modelled as annular ridges, real part 4-start) |
| `thread_depth` | 0.65 | thread groove depth in the sleeve |
| `thread_z` | (-5.0, -6.0) | thread ridge centres |

**dome: clamp nut, posts, check-skirt, air-wash slot**

| key | value | meaning |
|---|---|---|
| `nut_r_in` | 44.80 | nut bore (runs on the sleeve thread) |
| `nut_z_at_56` | -9.0 | nut underside at r 56 (slot roof line from the sleeve end at -7.0) |
| `nut_glass_gap` | 0.3 | nut lip stays this far below the glass outside the gasket |
| `nut_lip_min_t` | 0.4 | nut lip ends where it gets this thin (meets the glass) |
| `post_n` | 6 | posts setting the slot height |
| `post_d` | 3.0 | post diameter |
| `post_r` | 58.0 | post pitch radius (posts land on the cartridge cap at r 58) |
| `post_angle0` | 30.0 | angle of the first post |
| `slot_r_in` | 42.0 | slot inlet radius (cap cone starts here) |
| `slot_h_in` | 6.5 | slot height at the inlet (sleeve end -7.0 to the cap at -13.5) |
| `cap_cone` | ((42.0, -13.5), (74.0, -17.9)) | cap top = slot floor: straight cone ([V4] ends at -17.9 so the slot is >= 4 mm upstream of the lip) |
| `cap_inner_top` | -12.7 | cap top inside r 40 (raised round the chimney: room for the flared mouth underneath) |
| `nozzle_r` | 76.0 | [CFD knob 76-84] air-wash nozzle lip radius (10.2 item 4) |
| `nozzle_gap` | 2.0 | [CFD knob 1.5-3] exit gap lip crest to glass, set by the ribs |
| `nozzle_rib_n` | 12 | spacer ribs on the cap that touch the glass |
| `nozzle_rib_w` | 1.0 | rib width |
| `nozzle_rib_r0` | 72.5 | rib inner end |
| `slot_r_exit` | 76.0 | slot exit = nozzle lip |

**cartridge (consumable, loaded from below): flat mini-pleat disc, up-flow (lead 9.2)**

| key | value | meaning |
|---|---|---|
| `cap_r_in` | 35.03 | top cap inner radius (meets the chimney) |
| `cap_t` | 1.2 | top cap wall |
| `cap_skirt_r` | (72.0, 73.2) | cap outer skirt (sits on the frame wall; the basket hooks onto it, G5 bead outside) |
| `cap_skirt_z_bot` | -21.0 | cap skirt bottom |
| `pack_r` | 69.0 | pleat field radius (dia 138, 10.2 item 3) |
| `pack_z` | (-31.0, -21.0) | pleat pack bottom / top (10 mm pleat depth) |
| `pleat_pitch` | 2.5 | straight parallel pleats, pitch |
| `pleat_t` | 0.40 | mini-pleat media thickness |
| `frame_r` | (72.0, 73.0) | frame wall (dia 146); its lower outer edge seals on the basket ledge |
| `pot_w` | 0.9 | pleat-edge potting ring width (PU / silicone, 140 C) |
| `frame_flange_t` | 1.0 | frame bottom flange (r 66 .. frame) carrying the pleat ends |
| `comb_y` | (-30.0, 30.0) | two moulded comb ribs across the pleats (hold the pitch), under the pack |
| `comb_w` | 1.4 | comb rib width |
| `comb_h` | 1.0 | comb rib depth below the pack |
| `chimney_r` | (33.5, 35.0) | chimney wall |
| `chimney_z` | (-13.75, 8.25) | chimney bottom / top ([V4 A2] raised 1.75 with the 22 mm plug) |
| `honey_r` | 33.0 | carbon honeycomb radius (dia 66) |
| `honey_z` | (-13.75, 8.25) | [V4 A2] carbon honeycomb 66 x 22 kept, raised 1.75 mm (guard gap 3.0 -> 1.25 mm; bellmouth R5 unchanged) |
| `honey_cell` | 1.8 | 200 cpsi cell pitch |
| `honey_wall` | 0.30 | modelled cell wall |
| `honey_pocket` | 1.0 | depth of the modelled cell pattern at both faces |
| `ear_w_deg` | 8.0 | bayonet ear angular width |
| `ear_r_out` | 36.0 | ear outer radius (into the L-slot) |
| `g4_z` | (1.0, 2.0) | chimney lip seal G4 |

**basket (washable, stainless; stepped, lead 10.2 item 2)**

| key | value | meaning |
|---|---|---|
| `basket_r` | 74.0 | upper drum outer radius (dia 148), SOLID wall |
| `basket_wall` | 0.35 | sheet gauge, 304/316 ([V4 ruling] back to the spec 0.35; 0.30 was a mass saving) |
| `basket_curl_r` | 0.7 | (V4 before 12.6 item 13: outward rolled rim tube radius; no longer used) |
| `basket_top_z` | -19.4 | top of the basket rim (under the cap lip) |
| `basket_hem` | (73.30, 0.35) | [lead 12.6 item 13] rim curled inward: hem inner radius, height; it snaps over the G5 bead (0.32 radial interference) |
| `basket_keys` | (30.0, 150.0, 270.0) | three notches in the hem / three ribs on the cap skirt: turning the basket turns the cartridge |
| `cap_key` | (1.0, 73.55, -19.80) | skirt rib: tangential width, outer radius, bottom z (above the G5 bead) |
| `key_clear` | 0.15 | notch clearance round each rib (tangential) |
| `basket_corner_r` | 1.0 | drum / flange corner radius |
| `step_variant` | "step50w" | [CFD winner knob, lead: step50w assumed] one switch: base / step50 (cone r 50->46) / step50w (r 50->41) set step_r, step_rows, flange_slope (STEP_VARIANTS); custom = use the values below |
| `flange_z_bot` | -36.0 | solid flange (outer tray) underside at its inner edge (top of the step cone) |
| `flange_slope` | 0.0 | [V4 drain] flange drops this much from the step top to the drum wall (top and underside parallel, drains outward) |
| `step_r` | (64.0, 60.0) | [CFD knob 64/60 -> 50/40 + wider flange] perforated step cone: top / bottom radius |
| `dish_z_bot` | -43.0 | solid drip dish underside (r < 60) |
| `ledge_z` | -31.05 | ledge (welded ring) the frame's lower outer edge seals on |
| `ledge_r_in` | 71.0 | ledge inner radius ([lead 12.4 item 11] G10 joint: land 2.0 under the frame, was 72.6 = 0.4 land) |
| `ledge_t` | 0.4 | ledge ring thickness |
| `step_hole_d` | 1.5 | [V4 ruling] step perforation diameter (R1.5 T2.0 perforated sheet) |
| `step_pitch` | 2.0 | [V4 ruling] 60 deg staggered pitch (about 51 percent open, web 0.5) |
| `step_rows` | 0 | rows along the cone; 0 = as many as fit the band (lead: the 4-row number is withdrawn) |
| `step_row_clear` | 1.0 | [V4 drain, ruling] lowest hole edge at least this far above the dish floor (holds about 5 cm3 of grease) |
| `step_top_margin` | 0.9 | highest hole edge at least this far (along the cone) below the flange bend line |
| `step_fit` | False | if the rows do not fit the band, shrink pitch and hole together (off: the R1.5 T2.0 pattern is fixed) |
| `mesh_t` | 0.6 | two-layer 40-mesh sleeve on the inside of the step cone |

**puck (twist-off)**

| key | value | meaning |
|---|---|---|
| `puck_r` | 61.5 | puck radius (dia 123) |
| `puck_top_z` | 27.0 | crown top (lead decision 8.5) |
| `crown` | 0.5 | crown rise (0.5: keeps the side of the cap band vertical at the seam top) |
| `edge_R` | 4.0 | cap band top edge radius (10.3: R4) |
| `edge_note` | 0 | (V3 used a 5 x 2.5 spline edge) |
| `shell_t` | 1.5 | upper shell skin |
| `drum_z0` | 0.3 | drum bottom edge ([V4] +0.3: about 5 mm / 19 cm2 shadow gap over the frit band, 10.3) |
| `skirt_r_in` | 60.0 | drum skirt inner face below the deck (1.5 mm wall) |
| `skirt_chamfer` | (61.0, 2.3) | inner chamfer of the bottom edge: from (r, z0) up to (skirt_r_in, z) - opens the inlet path |
| `deck_z0` | 9.5 | deck underside inboard of deck_step_r (G3 seat, guard plenum) |
| `deck_z0_outer` | 10.2 | [V4] deck underside outboard: 6.5 mm channel at r 42 = 17.2 cm2 (10.3: >= 17) |
| `deck_step_r` | 38.5 | radius of that step |
| `deck_top` | 11.5 | deck top (1.3 mm plate) |
| `deck_skirt_r_in` | 60.0 | inner face of the drum wall above the deck (1.5 mm wall) |
| `reveal_z` | (18.45, 23.0) | clean-air seam opening on the drum face ([V4 B] 4.55 mm: 13.5 cm2 net normal to the flow after struts and liners) |
| `reveal_deg` | 30.0 | [V4 B, CFD] passage inclined 30 deg above horizontal (-3 / +3) |
| `reveal_len` | 6.5 | [V4 B] passage length along the flow (>= 6 mm), constant width |
| `reveal_lip_t` | 1.5 | sharp lower lip: 1.5 mm shelf, no round at its edge |
| `reveal_liner_t` | 0.1 | matte-black in-mould finish (modelled 0.1 mm) on both passage walls; counted in the net area |
| `reveal_floor_r` | 55.87 | inner end of the seam passage = puck_r - reveal_len * cos(reveal_deg) |
| `strut_angles` | (23.0, 107.0, 197.0, 289.0) | [V4 B] 4 thin struts, unevenly spaced (tonal noise) |
| `strut_r` | (57.5, 59.5) | strut radial extent (recessed 2 mm from the face, inside the passage) |
| `strut_w` | 1.2 | strut tangential width (as thin as the moulding allows) |
| `strut_lean_deg` | 0.0 | [V4 touch-up, lead 12.3 item 10] struts stand in the mould-pull direction (V4 earlier: 30 deg along the swirl, needed lifters) |
| `strut_note` | 0 | (V3 used strut_n / strut_angle0) |
| `drop_lip_r` | (54.5, 55.5) | (V3 dog-leg drop lip; removed in V4 - the 30 deg passage is the outlet) |
| `drop_lip_h` | 0.0 | [V4] no drop lip |
| `bm_throat_r` | 26.0 | bellmouth throat radius (eye dia 52) |
| `bm_top` | 16.0 | bellmouth tip ([DEVIATION] 15.5; R5 lip ends tangent on the 11.0 deck plane) |
| `bm_lip_R` | 5.0 | bellmouth lip radius |
| `bm_wall` | 1.0 | bellmouth wall |
| `guard_r` | 36.95 | perforated 304 inlet guard |
| `guard_z` | (9.5, 10.0) | guard z |
| `guard_hole_d` | 4.0 | guard holes |
| `guard_pitch` | 4.8 | hex pitch (63 percent open) |
| `g3_r` | (36.0, 37.4) | deck seal lip G3 (sits on the well rim) |
| `felt_t` | 2.5 | PET felt liner thickness ([DEVIATION] 3; puck trimmed 1.5 mm) |
| `felt_lo_r` | (44.0, 50.5) | lower felt on the deck |
| `felt_up_r` | (44.0, 54.5) | upper felt under the skin |

**[V4 C2, lead 12.6] fan board at the neck foot (docs/_d4_pending/fan_board_for_cad.md), Hall switch, seam-roof sensors**

| key | value | meaning |
|---|---|---|
| `plate_r` | 20.0 | aluminium plate dia 40 x 1.5, insert-moulded flush as the skin centre (anodised); the PBT boss ring is moulded onto its underside |
| `plate_z` | (25.5, 27.0) | plate underside / top (flat; it forms the skin underside over the wheel inside r 20) |
| `plate_hole_d` | 2.6 | motor-lead hole in the plate centre (potted) |
| `fanboard_r` | (1.5, 16.5) | fan board disc (dia 33, centre hole dia 3.0) |
| `fanboard_t` | 0.8 | fan board FR-4 thickness (2 layers) |
| `gap_pad_t` | 0.2 | insulating gap pad between plate and board |
| `fanboard_tongue` | (22.0, 4.0) | tongue for the Hall-tail pads at service_strut_deg: outer radius, tangential width |
| `fanboard_parts_r` | (2.5, 16.0) | parts zone (no parts under the tongue beyond r 16.5) |
| `fanboard_parts_h` | 3.0 | tallest part (inductor) above the board: parts top z 31.0 |
| `flex_y` | -15.5 | main flex plane (opposite the USB-C), 12 wide, 0.2 thick, one S-fold (length about 30) |
| `flex_w` | 12.0 | main flex width |
| `flex_t` | 0.2 | main flex thickness |
| `flex_fold` | (-21.5, 39.0, 39.3, 1.5) | S-fold: first leg y, lower and upper turn z, bend radius |
| `shield_ring_r` | (21.5, 23.75) | neck heat-shield ring (PPS-GF30), snaps into the neck-bore groove ([brief] OD 46.5 would not reach the groove: OD 47.5 drawn) |
| `shield_z` | (35.05, 36.05) | shield ring z |
| `shield_groove` | (23.8, 35.0, 36.1) | neck-bore groove: outer radius, z range (0.3 deep, 1.1 wide) |
| `shield_film_r` | 23.0 | aluminised polyimide film dia 46 on the ring (0.05 drawn) |
| `shield_usb_notch` | (5.0, 17.0) | notch at +y for the USB-C tail: half width, from radius |
| `lowe_film_r` | (25.05, 35.0) | low-emissivity film under the head shell floor (styling accepted, lead 12.6 item 3) |
| `service_strut_deg` | 289.0 | the hollow service strut (30 deg or more from every bayonet hook) |
| `service_strut_w` | 2.5 | its tangential thickness (others strut_w) |
| `service_slot` | (2.0, 0.4) | vertical slot in it: tangential x radial |
| `tail_w` | (1.8, 1.8) | Hall tail, 5 traces (Hall 3 + NTC 2): below / above the cap-band cavity (the thermostat loop is not drawn: open item, lead 12.6 item 8 revised) |
| `tail_t` | 0.1 | tail thickness |
| `deck_groove` | (2.0, 0.3) | groove in the deck top for the tail: width, depth (potted flush) |
| `skin_groove` | (2.0, 0.5) | groove in the cap-band skin underside: width, depth (potted flush) |
| `skin_slot_r` | 21.5 | where the tail rises through the skin to the board tongue |
| `magnet_size` | (1.0, 2.0, 2.0) | N42SH block in the chimney rim: radial x tangential x height (brief: 2.0 tall for field margin) |
| `hall_size` | (1.4, 1.1, 0.4) | Hall switch, X2SON class: radial x tangential x height |
| `hall_pocket_depth` | 0.55 | pocket in the deck's inner flange top (flange z 11.0-12.0) |
| `ntc_pos` | (6.0, 56.6, 1.2) | exhaust NTC bead: angle from the service strut, radius, diameter (hangs from the seam roof) |
| `post_clear` | 0.4 | [lead 12.4 item 10] clearance between the nut posts and the cap (the 12 nozzle ribs are the only hard stop) |
| `mesh_open_above_dish` | 1.0 | [lead 12.4 item 7] open mesh starts this far above the dish floor; solid welded band below |
| `m_fanboard_parts` | 1.1 | fan board components (boost, inductor, driver, shunt, amplifier, passives), estimate |
| `m_main_flex` | 0.3 | main flex, estimate (brief) |
| `tstat_size` | (20.0, 7.3, 3.8) | [lead 12.6 item 8, revised] strip-type bimetal fire thermostat on the fan board: length (x) x width (y) x height |
| `tstat_y0` | 4.5 | its near edge at y = +4.5 (+y half, away from the flex pad strip and the tongue); lies in a board cut-out |
| `tstat_tim` | 0.1 | insulating thermal interface between the thermostat and the plate |
| `tstat_cut` | 0.3 | cut-out clearance in the board, pad and parts zone round the thermostat |
| `m_tstat` | 1.0 | thermostat, estimate |
| `rho_gap_pad` | 2.5 | gap pad density, estimate |
| `rho_fr4` | 1.85, rho_al=2.70, rho_magnet=7.5 | FR-4 laminate density |
| `imp_r` | 40.0 | wheel tip radius (D2 80) |
| `imp_le_r` | 27.0 | blade leading edge radius (D1 54) |
| `imp_blades` | 11 | blades |
| `imp_blade_t` | 1.0 | blade thickness |
| `imp_beta1` | 25.0 | blade inlet angle from tangent |
| `imp_beta2` | 40.0 | blade exit angle from tangent |
| `imp_back_z` | (23.5, 24.3) | back plate 0.8 (b2 = 23.5 - 15.0 = 8.5) |
| `imp_shroud_top_tip` | 15.0 | shroud top at the tip |
| `imp_shroud_lip_r` | 29.1 | shroud inlet lip inner radius (>= 1 mm off the bellmouth, lead 9.8) |
| `imp_shroud_lip_z` | 13.8 | shroud inlet lip bottom |
| `imp_hub_r` | 16.0 | hub cup radius (outer-rotor motor inside) |
| `imp_hub_z0` | 14.5 | hub nose |
| `motor_r` | 14.0 | outer-rotor motor radius |

**neck + grip head**

| key | value | meaning |
|---|---|---|
| `neck_r` | 25.0 | neck radius (dia 50) |
| `neck_wall` | 1.5 | neck wall |
| `head_z0` | 37.0 | head underside (neck 10 mm above the puck top, lead decision 8.5) |
| `head_h` | 23.0 | head height (18650 pack + 1.5 walls + button travel) |
| `head_r` | 37.0 | head radius (dia 74) |
| `head_wall` | 1.5 | head walls |
| `head_bot_round` | 2.0 | bottom edge round |
| `halo_w` | 3.5 | 45 deg chamfer ring (r 33.5 - 37 on the top edge) |
| `halo_gap` | 0.6 | black shadow gaps around the halo |
| `halo_seg_gap_deg` | 4.0 | gaps between the three halo segments |
| `halo_on` | 2 | lit segments in the renders (2 of 3 = Medium) |
| `button_r` | 22.0 | floating cap button (dia 44) |
| `button_t` | 1.5 | button thickness |
| `button_gap` | 0.3 | gap around the button |
| `cell_d` | 18.6 | bare 18650 |
| `cell_len` | 65.3 | bare 18650 length |
| `pack_d` | 19.3 | cell pack (wrap + PCM) |
| `pack_len` | 67.0 | cell pack length (along x, across the head) |
| `pack_pad` | 0.3 | insulating pad under the pack |
| `pcb_r` | 33.0 | round PCB, split beside the cell (rigid-flex) |
| `pcb_t` | 1.0 | PCB thickness |
| `pcb_slot_w` | 21.6 | slot for the cell pack (>= 1 mm insulation gap each side) |
| `door_half_deg` | 17.3 | (unused) side drawer door half angle - see the battery-access deviation in README |
| `door_z` | (39.5, 55.0) | (unused) side drawer door z extent |
| `usb_w` | 9.0 | USB-C receptacle width |
| `usb_h` | 3.3 | USB-C receptacle height |
| `usb_d` | 7.5 | USB-C receptacle depth |
| `usb_deg` | 90.0 | USB-C at the back of the neck (+y) |

**context: pans + food (not part of the product)**

| key | value | meaning |
|---|---|---|
| `pan_seat` | 2 | hero pan: index into seat_r (2 = 12 in cast iron) |
| `pan_depth` | 50.0 | inside depth |
| `pan_wall_t` | 4.0 | wall / floor thickness |
| `pan_floor_fillet` | 14.0 | inside floor-to-wall fillet |
| `pan_flare` | 10.0 | wall flare angle from vertical |
| `pan_handle_len` | 190.0 | handle length |
| `food_h` | 78.0 | hero food height (stands about 28 mm above a 50 mm pan rim) |
| `food_size` | (150.0, 110.0) | hero food footprint |
| `food_xy` | (-22.0, -30.0) | hero food centre |
| `clear_food_h` | 76.0 | clearance render: food height in the 10 in, 50 mm deep pan |

**materials (g/cm3) and fixed masses (g)**

| key | value | meaning |
|---|---|---|
| (densities / fixed masses) | `rho_glass=2.5, rho_silicone=1.15, rho_steel=7.9, rho_pps=1.65, rho_pbt_gf30=1.53, rho_pbt_gf20=1.45` | |
| (densities / fixed masses) | `rho_pbt=1.40, rho_pc=1.20, rho_pa_gf=1.36, rho_pp_gf=1.12, rho_felt=0.18, rho_mesh=2.7` | |
| (densities / fixed masses) | `rho_cast_iron=7.2, rho_food=1.05, rho_frit=2.9` | |
| (densities / fixed masses) | `m_motor=18.0, m_pack=50.0, m_pcb=9.0, m_usb=1.0, m_pleats=18.0, m_honeycomb=26.0, m_misc=6.55, rho_potting=1.15` | |

**checks / export**

| key | value | meaning |
|---|---|---|
| `q_normal_lps` | 4.0 | Normal duty for the velocity report (lead decision D5) |
| `stl_tol` | 0.04 | fine STL linear deflection (mm) |
| `stl_ang` | 0.10 | fine STL angular deflection (rad) |
| `viewer_tol` | 0.25 | viewer STL linear deflection (model.bin must stay < 3 MB) |
| `viewer_ang` | 0.40 | viewer STL angular deflection |


## Open items (tracked)

1. **Guard-to-plug gap 1.25 mm** (spec draft D1 asks 3 mm). The 22 mm carbon plug was raised 1.75 mm (z -13.75 to +8.25) to give
   the 15 cm2 clean-plenum entry; accepted by the lead for now. To be reconciled with the spec and the position of the exhaust
   sensor bead in the document pass. Check: `clearance guard / cart_honeycomb` (>= 1.0).
2. **Perforated-cone open area 12.67 cm2 against the 13.0 cm2 of the interior CFD model** (cone 40 % open over its 32.6 cm2 gross).
   R1.5 T2.0 pattern, lowest hole edge >= 1.0 mm above the dish floor, highest >= 0.9 mm below the bend: the 8.75 mm band along
   the cone holds 5 rows (8.43 mm used); a 6th row needs 10.16 mm. Shown as `OPEN` in checks.txt (not a failure). Not resolved
   by shrinking the margins (lead ruling 1).
3. **Basket step variant**: `step_variant=step50w` is the CFD winner (lead 12.2); `step50` is one setting away (`--set step_variant=step50`).
   The cone open area 12.67 cm2 is accepted (lead 12.2 / 12.3 item 12: 12.0 cm2 or more after forming).
4. **Gaskets G1 / G2 stay 1.2 mm in CAD** (`gasket_t`). The 1.5 to 2 mm of lead 9.8 is a tracked open item (about +2 to 6 g, not in the
   1,094.7 g total).
5. **Not drawn (tracked):**
   - the clamp nut's locking tab;
   - the USB-C socket's tail to the head board;
   - grommets, screws and potting.
   Their masses sit in `m_misc`: 6.55 g, the earlier 8 g less the flex, tail, Hall, bead, magnets and thermostat now drawn.
6. **Fan board, variant C2 (lead 12.6; docs/_d4_pending/fan_board_for_cad.md)** is installed and counted in the mass total:
   - Plate: aluminium dia 40 x 1.5, insert-moulded flush as the skin centre, z 25.5 to 27.0, with a dia 2.6 lead hole. The PBT boss ring is moulded onto its underside. The running gap to the back plate is unchanged.
   - Fan board: dia 33 disc (r 1.5 to 16.5) with a 4.0-wide tongue to r 22.0 at 289 deg, on a 0.2 gap pad. Board z 27.20 to 28.00; parts envelope to z 31.00.
   - Motor leads: dia 2.0 bundle through a hollow stator stem.
   - Main flex: 12 x 0.2 at y = -15.5 with one S-fold, about 30 long, from the head board's L4.
   - Neck heat shield: PPS ring r 21.5 to 23.75 at z 35.05 to 36.05 in a groove (r 23.8, z 35.0 to 36.1), plus an aluminised film dia 46 with the flex slot and the USB-C notch. The brief's ring OD 46.5 would not reach the groove, so OD 47.5 is drawn.
   - Low-emissivity film under the head (r 25.05 to 35.0).
   The outer-deck board is withdrawn.
7. **Cartridge Hall switch:**
   - Hall in a pocket in the deck's inner flange at 289 deg, r 34.25. Element at z 11.78, 3.53 above the face of one of three N42SH magnets (2 x 1 x 2) in the chimney rim at 289, 49 and 169 deg.
   - Chimney wall left beside the magnets: 0.25 each side (insert-mould). Pocket floor: 0.45.
   - Hall tail, 5 traces (Hall 3, NTC 2), 1.8 x 0.1:
     - deck-top groove 2.0 x 0.3, potted, under the lower felt;
     - slot 2.0 x 0.4 in the **service strut at 289 deg (2.5 thick; side walls 0.25)**;
     - cap-band skin-underside groove 2.0 x 0.5, potted (skin left 1.0; back-plate clearance unchanged);
     - rises through the skin at r 21.5 to the board tongue.
8. **Exhaust NTC bead:** dia 1.2 in the seam roof at 295 deg, centre (r 56.6, z 19.44).
   - Seam net area: 13.48 before, 13.43 with the service strut; 13.20 at the bead's section. The narrowest fume section is still the cone, 12.67.
9. **Fire thermostat (lead 12.6 item 8, revised again):**
   - **Part:** strip-type bimetal, 20 x 7.3 x 3.8, trip about 150 C, 1.0 g (estimate).
   - **Position:** in a cut-out of the fan board, at x -10 to 10, y 4.5 to 11.8 (the +y half, away from the flex pad strip and the tongue).
   - **Heat path:** it sits on the plate through a 0.1 insulating interface, z 27.10 to 30.90, inside the 31.0 parts limit. Its end tabs solder to the board (tabs not drawn).
   - **Clearances:** shield ring 7.32, film 5.18, main flex 19.9, neck wall 8.03, USB-C 5.40, motor leads 3.50, cell pack 8.47. The cut-out leaves 0.30 to the board and the parts zone.
   - **Not used:** the guard and the seam roof. The service strut keeps its 5-trace tail.
   - **Fallback:** a thermostat on the collector floor, with a second hollow strut (seam 13.38 cm2).
10. **Cartridge and basket hold (lead 12.6 item 13):**
    - **Cartridge:** 3 bayonet ears on the chimney (r 34.7 to 36.0, z -9.45 to -8.45, 8 deg wide, at 45/165/285 deg when locked) run in 3 L-slots in the hub well (1.0 deep).
      - Vertical entry legs 10 deg wide at 25/145/265 deg; flat horizontal legs at z -9.6 to -8.0 over the 20 deg turn.
      - The ears rest on the legs' lower face.
    - **Basket, now drawn:**
      - The rim is curled inward as a hem: r 73.30 to 74.0, z -19.75 to -19.40. Its top is unchanged at -19.4.
      - The hem snaps over the G5 bead on the cap skirt: bead outer r 73.62 against hem inner r 73.30, a radial interference of 0.32 when pulled apart.
      - Three notches in the hem (1.3 wide) engage three ribs on the cap skirt (1.0 wide, r to 73.55, z -19.80 up to the cap) at 30/150/270 deg, so turning the basket turns the cartridge both ways.
      - Checks: cartridge pulled up out of the basket gives 49.3 mm3 common volume before the bead passes the hem (snap holds), and 0.00 from a lift of 1.35 to 40 (free). Both removal sweeps 0.00. Assembled clearances 0.03 to 0.09.
    - **Seals:** G4 chimney lip; G5 bead; G10 frame on the ledge (land 2.0, gap 0.05). The nut posts are 0.4 clear of the cap.
    - **Tracked open items (lead 12.6 item 13):** the ramp that brings the 12 ribs onto the glass in the last 5 degrees of the turn, the end-of-turn detent, and the spring travel of 1.5 mm that keeps the ribs on the glass (12.4 item 10). These are detail design for the tooling phase.
11. **Mesh sleeve:** the open mesh starts 1.0 above the dish floor (was 0.37). A solid welded band (`mesh_band`) lies below it. The lowest hole edge is 1.10 above the floor, so every hole is still covered. Open mesh face 25.98 cm2 (was 28.68). The hole pattern is unchanged (717 holes, R1.5 T2.0).

## Supplier notes: stainless basket (for the quote)

- Material: **0.35 mm 304 or 316 stainless**, bead-blast or brushed finish; one drawn part plus a welded ledge ring (r 71.0-73.65,
  0.4 mm, at z -31.05) that the cartridge frame seals on (G10: land 2.0, gap under 0.5, a flame-quenching joint).
- Form: drum dia 148, solid down to the flange; rim curled inward as a hem at the top (r 73.30 to 74.0, 0.35 high, top z -19.4)
  with three 1.3 mm notches at 30 / 150 / 270 deg (it snaps over the cartridge's G5 bead; the notches take the skirt ribs); flange r 50 to r 74 falling 1.0 mm outward
  (2.4 deg, drains grease to the drum corner, no lip at r 50); perforated cone r 50 -> 41 over 7 mm drop (**38 deg from horizontal**,
  slant 11.4 mm); flat solid drip dish dia 82. Total draw depth about 24 mm on dia 148 (one or two draws); bend radii about 0.4 mm.
- Perforation: **R1.5 T2.0** (hole 1.5 mm on a 2.0 mm 60-degree staggered pitch, about 51 % open in the field, web 0.5 mm),
  5 circumferential rows, 717 holes, 12.67 cm2 open; lowest hole edge 1.1 mm above the dish floor (rule: 1.0 or more), highest 0.9 mm below the bend
  line (holes only on the cone; drum, flange and dish solid).
- Process: **perforate after forming** (laser or rotary/5-axis), or perforate a flat blank only if the quote shows hole
  distortion near the bends within tolerance. Holes are cut or pierced **from the food side inward**: the food side
  (outside of the cone) smooth and free of burr; a raised edge up to 0.15 mm on the inside is accepted (lead 12.4 item 8;
  replaces the earlier "burrs to the outside" note). Flange flatness and the ledge weld (sealing face) to be quoted.
- A 2 x 40-mesh 304 sleeve lines the inside of the cone (flame trap), one formed ring, seam-welded at both edges; the lower edge is a
  solid welded band so that no open mesh lies within 1.0 mm of the dish floor (lead 12.4 item 7).
- Mass at 0.35 mm: basket 71.1 g (with the wider ledge and the hem; the earlier 63.4 g figure was low, see README), sleeve 4.2 g, lower band 0.6 g.
