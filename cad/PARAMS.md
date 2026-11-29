# PanHalo V3 - PARAMS reference

Generated from the source with `python3 panhalo_v3.py --params-md` (mm, degrees, g/cm3); the body below is the raw output.
`[DEVIATION]` marks a value that differs from the spec tables (V2 spec draft D1 + lead decisions sections 8 and 9); README.md says why.
Every value can be overridden at the command line: `python3 panhalo_v3.py --set key=value` (tuples as `--set seat_r=128,139,149,158`).
The V2b model is kept unchanged; print its reference with `python3 panhalo_v2.py --params-md`.

**dome: glass + frit**

| key | value | meaning |
|---|---|---|
| `glass_R` | 172.0 | outer sphere radius (lead decision 8.2: R 172, edge at z -66) |
| `glass_t` | 3.0 | glass thickness (tempered soda-lime) |
| `glass_hole_r` | 46.0 | centre hole radius (dia 92) |
| `glass_edge_r` | 140.0 | glass edge radius (dia 280) |
| `contact_gap` | 0.03 | modelling clearance between touching parts (no coincident faces) |
| `frit_t` | 0.10 | graphite ceramic frit thickness (modelled as a thin separate ring on the outer surface) |
| `frit_hole_w` | 12.0 | frit band width around the hole (r 46-58), hides hub and gaskets |
| `frit_edge_w` | 8.0 | frit band width at the glass edge (r 132-140) |

**dome: stepped silicone rim + steel trim**

| key | value | meaning |
|---|---|---|
| `rim_r_out` | 166.0 | rim outer radius ([DEVIATION] 165 asked; 166 keeps height/diameter <= 0.38 with the 23 mm head) |
| `seat_r` | (128.0, 139.0, 149.0, 158.0) | pan-rim seat radii: 10 / 11 / 12 / 12.5 in pans (lead decision 8.4) |
| `seat1_z` | -66.0 | 10 in seat plane: silicone fin foot under the glass (sets the 30 mm headroom under the tray) |
| `rim_land_z` | -73.0 | outer seat land (11 / 12 / 12.5 in) at r <= rim_land_r0; must clear the glass edge (-71.1) |
| `rim_land_r0` | 141.5 | land is flat inward of this radius, then slopes down outward |
| `rim_land_slope_deg` | 3.0 | outer land slopes down outward (seat planes 11 / 12 / 12.5 in step down slightly) |
| `rim_lip_nose_r` | 137.0 | top lip starts here on the glass (over the edge frit) |
| `rim_lip_t` | 1.2 | top lip thickness at the glass edge |
| `rim_lip_nose_t` | 0.3 | feathered nose thickness |
| `rim_wrap_t` | 1.2 | silicone around the ground glass edge |
| `rim_grip_t` | 0.8 | silicone layer under the glass (r 124 .. 140) |
| `rim_flange_t` | 1.1 | outer flange (brim) thickness (the steel trim on top carries the stiffness) |
| `rim_bullnose_R` | 3.0 | outer edge: the brim rolls down (bullnose) so the silicone reads below the steel band |
| `rim_bullnose_deg` | 60 | bullnose sweep below horizontal |
| `rim_land_plate_t` | 1.2 | land plate under the glass edge (corner block cored from the inside) |
| `rim_fin_t` | 1.0 | 10 in seal fin wall thickness |
| `rim_fin_r_out` | 131.0 | 10 in seal fin outer face |
| `rim_foot_h` | 1.4 | 10 in seal foot height |
| `rim_rib_h` | 2.0 | locating rib height (11 / 12 / 12.5 in) |
| `rim_rib1_h` | 1.5 | locating rib height (10 in) |
| `rim_rib_w` | 1.0 | rib tip width |
| `rim_rib_lead_deg` | 30.0 | lead-in of the rib's outer face (from vertical) |
| `pan_wall_seat` | 3.0 | pan rim wall thickness assumed when placing the locating ribs |
| `trim_r0` | 142.4 | brushed-steel trim band inner radius (starts at the edge-wrap fillet) |
| `trim_r1` | 162.4 | trim band outer radius (20 mm wide, ends at the bullnose) |
| `trim_t` | 0.3 | trim band thickness |

**dome: PPS hub (inserted from above)**

| key | value | meaning |
|---|---|---|
| `hub_flange_r` | 56.0 | hub flange outer radius |
| `hub_top_z` | 3.7 | flange top / well rim (make-up channel floor) |
| `hub_step_r` | 50.0 | flange steps down to a thin clamping skirt outside this radius |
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
| `lug_r` | (49.8, 55.5) | lug radial extent (outward tabs on the flange step wall) |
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
| `post_r` | 58.0 | post pitch radius (posts land on the cartridge cap at r 58, lead 9.2) |
| `post_angle0` | 30.0 | angle of the first post |
| `slot_r_in` | 42.0 | slot inlet radius (cap cone starts here) |
| `slot_h_in` | 6.5 | slot height at the inlet (sleeve end -7.0 to the cap at -13.5) |
| `cap_cone` | ((42.0, -13.5), (74.0, -17.5)) | cartridge cap top = slot floor: straight cone (lead 9.2) |
| `slot_r_exit` | 74.0 | slot exit = cap edge (exit gap under the glass about 4 mm) |

**cartridge (consumable, loaded from below): flat mini-pleat disc, up-flow (lead 9.2)**

| key | value | meaning |
|---|---|---|
| `cap_r_in` | 35.03 | top cap inner radius (meets the chimney) |
| `cap_t` | 1.2 | top cap wall |
| `cap_skirt_r` | (72.4, 73.4) | cap outer skirt (the basket hooks onto it; G5 bead outside) |
| `cap_skirt_z_bot` | -21.0 | cap skirt bottom |
| `pack_r` | 66.0 | pleat field radius (dia 132) |
| `pack_z` | (-31.0, -21.0) | pleat pack bottom / top (10 mm pleat depth) |
| `pleat_pitch` | 2.5 | straight parallel pleats, pitch |
| `pleat_t` | 0.40 | mini-pleat media thickness |
| `frame_r` | (68.55, 70.05) | frame wall (dia 140 OD; 3.6 mm annular gap to the basket wall) |
| `frame_flange_t` | 1.0 | frame bottom flange (r 66 .. frame) carrying the pleat ends |
| `comb_y` | (-30.0, 30.0) | two moulded comb ribs across the pleats (hold the pitch), under the pack |
| `comb_w` | 1.4 | comb rib width |
| `comb_h` | 1.0 | comb rib depth below the pack |
| `chimney_r` | (33.5, 35.0) | chimney wall |
| `chimney_z` | (-15.5, 6.5) | chimney bottom / top |
| `honey_r` | 33.0 | carbon honeycomb radius (dia 66) |
| `honey_z` | (-15.5, 6.5) | honeycomb bottom / top (22 mm) |
| `honey_cell` | 1.8 | 200 cpsi cell pitch |
| `honey_wall` | 0.30 | modelled cell wall |
| `honey_pocket` | 1.0 | depth of the modelled cell pattern at both faces |
| `ear_w_deg` | 8.0 | bayonet ear angular width |
| `ear_r_out` | 36.0 | ear outer radius (into the L-slot) |
| `g4_z` | (1.0, 2.0) | chimney lip seal G4 |

**basket (washable, stainless; lead 9.2)**

| key | value | meaning |
|---|---|---|
| `basket_r` | 74.0 | basket outer radius (dia 148) |
| `basket_wall` | 0.35 | wall / tray thickness |
| `basket_curl_r` | 0.7 | rolled rim tube radius |
| `basket_top_z` | -18.9 | top of the rolled rim (under the cap edge overhang) |
| `basket_corner_r` | 1.0 | bottom corner radius |
| `tray_z_bot` | -36.0 | flat tray underside (lead 8.3 / 9.2) |
| `band_z` | (-34.0, -22.5) | perforated band (plain 3 mm band above, 2 mm raised lip below) |
| `band_hole_d` | 2.2 | perforation diameter |
| `band_pitch` | 3.3 | hex pitch (40 percent open) |
| `band_rows` | 4 | rows |
| `mesh_r` | (72.9, 73.5) | two-layer 40-mesh flame-trap sleeve |
| `mesh_z` | (-34.0, -22.5) | mesh sleeve z extent |

**puck (twist-off)**

| key | value | meaning |
|---|---|---|
| `puck_r` | 61.5 | puck radius (dia 123) |
| `puck_top_z` | 27.0 | crown top (lead decision 8.5) |
| `crown` | 1.0 | crown rise |
| `edge_w` | 5.0 | soft top edge: horizontal extent ([DEVIATION] about R6 asked; 5 x 2.5 keeps a 1.5 mm vertical side above the reveal) |
| `edge_h` | 2.5 | soft top edge: vertical extent (G2 spline, vertical at the side) |
| `shell_t` | 1.5 | upper shell skin |
| `foot_lip_z` | 9.0 | skirt lip (bottom of the puck) |
| `deck_z0` | 9.5 | deck underside (make-up channel roof) |
| `deck_top` | 10.8 | deck top (1.3 mm plate) |
| `deck_skirt_r_in` | 60.0 | inner face of the skirt |
| `reveal_z` | (15.0, 19.0) | exhaust reveal at the surface ([DEVIATION] D1: 19-24, 5 mm; lead review: 4 mm at 15-19 so the cap above is 8 mm) |
| `reveal_deg` | 15.0 | jet angle above horizontal |
| `reveal_liner_t` | 0.3 | matte-black liner (two-shot / pad) on both reveal lips so the outlet reads as a dark seam |
| `reveal_floor_r` | 58.0 | reveal lips end here; collector inside |
| `strut_n` | 8 | struts across the reveal |
| `strut_r` | (55.5, 57.5) | strut radial extent (recessed 4 mm) |
| `strut_w` | 2.0 | strut tangential width |
| `strut_lean_deg` | 30.0 | struts lean along the swirl |
| `strut_angle0` | 22.5 | first strut angle |
| `drop_lip_r` | (54.5, 55.5) | 2 mm drop lip on the upper shell (dog-leg) |
| `drop_lip_h` | 2.0 | drop lip height |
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
| `felt_lo_r` | (44.0, 50.5) | lower felt on the deck ([DEVIATION] ends at r 50.5 so the dog-leg under the drop lip stays open) |
| `felt_up_r` | (44.0, 54.5) | upper felt under the skin |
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
| (densities / fixed masses) | `m_motor=18.0, m_pack=50.0, m_pcb=9.0, m_usb=1.0, m_pleats=16.0, m_honeycomb=26.0, m_misc=8.0, rho_potting=1.15` | |

**checks / export**

| key | value | meaning |
|---|---|---|
| `q_normal_lps` | 4.0 | Normal duty for the velocity report (lead decision D5) |
| `stl_tol` | 0.04 | fine STL linear deflection (mm) |
| `stl_ang` | 0.10 | fine STL angular deflection (rad) |
| `viewer_tol` | 0.25 | viewer STL linear deflection (model.bin must stay < 3 MB) |
| `viewer_ang` | 0.40 | viewer STL angular deflection |
