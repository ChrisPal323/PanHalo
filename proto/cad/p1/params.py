"""PanHalo P1 (revision 2 design) - every dimension of the prototype, in one place.

FRAME (both design definitions): r from the lid's axis, z up, mm. z = 0 is the glass dome's OUTER surface at
r 46.0 (the hole edge of CAD V4). The pans sit on the seat plane z -73.0. Angles in degrees, counter-clockwise
from +x seen from above; +y is the back of the lid (USB-C), -y faces the cook.

SOURCES (every entry names one):
  [lid x.y]    proto/docs/P1_r2_lid_group.md revision 3, section x.y (sections 2, 3, 4, 10, 11 released)
  [lidN key]   proto/docs/P1_r2_lid_numbers.json (its "P" table or "NUM" results; it wins over older lid text)
  [arch x.y]   proto/docs/P1_architecture_r2.md revision 2.1, section x.y
  [archS key]  the "P" table of proto/docs/P1_r2_checks.py (it wins over the architecture's text)
  [brief x]    proto/PROTO_BRIEF.md section x (10.8 and 10.9 win)
  [R1..R10 x]  proto/research reports; [V4 key] cad/panhalo_v4.py PARAMS
  [DNr1 x]     proto/cad/p1_r1/DESIGN_NOTES.md (the basket's base shape, which the lid definition cites as [DN])
  [CAD]        a modelling value of this package (no part size depends on it)
  (est.) estimate; UNCONFIRMED: nobody has checked it (listed in out/unconfirmed.txt)

The two definitions meet at the joint of brief 10.8 item 2. Every joint value is asserted below against BOTH
sources (check_sources()); a disagreement stops the import and must be written in INTERFACES.md "Conflicts found".

    python3 params.py          runs the source checks and prints the height and mass budgets
    python3 params.py --md     writes PARAMS_P1.md (every key with its comment)
"""
import json
import math
import os
import re
import sys
from math import sqrt

HERE = os.path.dirname(os.path.abspath(__file__))
PROTO = os.path.dirname(os.path.dirname(HERE))
DOCS = os.path.join(PROTO, "docs")

P = dict(
    # ======================================================================== frame, limits, modelling
    seat_z=-73.0,                    # [brief 10.1; lid 3; lidN P.seat_z] pan-rim seat plane
    ref_r=46.0,                      # [brief 10.1; lid frame] z = 0 is the glass's outer sphere at this radius
    limit_height=133.0,              # [brief 10.1] seat plane to the top of the grip head, at most (head top z 60.0)
    target_height=128.0,             # [brief 10.1] target (head top z 55.0)
    design_height=127.6,             # [brief 10.9 (2); arch 3.1; lidN P.head_top_z 54.6 + 73.0] nominal, held by the lead
    contact_gap=0.03,                # [CAD] modelling gap between parts that touch (no coincident faces); [V4 contact_gap]
    vol_tol=0.02,                    # [arch 8.2] interference pass: common volume 0.02 mm3 or less
    pan_band=(125.0, 162.0),         # [lidN P.pan_band] radii where a 10 to 12.5 in pan rim can touch the seat
    seat_r=(128.0, 139.0, 149.0, 158.0),   # [lidN P.seat_r] rim radii of the 10 / 11 / 12 / 12.5 in pans

    # ======================================================================== LOWER LID (owner: lid engineer)
    # ---- glass dome M-D01 [lid 3]: tempered soda-lime, from a pan-lid factory (not the parts suppliers)
    gl_R=172.0,                      # [lid 3; lidN P.gl_R] outer sphere radius (mould reference = outer surface)
    gl_t=3.0,                        # [lid 3; lidN P.gl_t] design thickness (3.0 or 3.2 asked first, 4.0 accepted)
    gl_t_tol=0.2,                    # [lid 3] +-0.2 on the thickness
    gl_t_accept=(2.8, 4.2),          # [brief 10.9; lid 3; lidN P.gl_t_accept] every interface takes this range
    gl_hole_d=92.0,                  # [brief 10.9; lid 3; lidN P.gl_hole_d] SMALLEST diameter, at the inner face, +0.5 / 0
    gl_hole_tol=(0.0, 0.5),          # [lid 3] hole tolerance (a 92.0 plug passes)
    gl_od=281.0,                     # [lid 3; lidN P.gl_od] largest diameter over the outer edge corners
    gl_od_tol=1.0,                   # [lid 3] +-1.0
    gl_C=68.0,                       # [lid 3] drawing height C: plate to the top face at the hole's upper edge (+-2.0); brief 10.9 writes 68.3 (sphere at r 46): same dome
    gl_C_tol=2.0,                    # [lid 3; brief 10.9] +-2.0
    gl_edge_flat=0.5,                # [lid 3; brief 10.9] no gap over 0.5 on a plate
    gl_hole_wall_deg=15.79,          # [lidN NUM glass.hole_wall_slope] hole wall square to the glass (from the axis)
    # ---- rim [lid 4.1, 4.2, 2.2]
    s1_t=2.0,                        # [lid 2.2; brief 10.9; lidN P.s1_t] pan silicone S1, solid sheet (3.0 under a low dome)
    s1_t_low=3.0,                    # [lid 2.2, 11.1] S1 for a low dome
    s1_r=(124.5, 163.0),             # [lid 2.2 template A: dia 249 / 326] S1 ring
    s1_tol=0.3,                      # [lid 7.4] +-0.3
    web_t=1.2,                       # [lid 4.1; brief 10.9; lidN P.web_t] seat-ring web, one plane with the land
    web_top_z=-69.8,                 # [lid 4.1; lidN NUM rim.z_web_top] web top face
    ring_r=(123.0, 164.5),           # [lid 4.1; lidN P.ring_r] seat ring M-D02 web radii
    lip_w=1.2,                       # [lid 4.1; lidN P.lip_w] edge lips: inner r 123.0-124.2, outer r 163.3-164.5
    lip_h=1.0,                       # [lid 4.1; lidN P.lip_h] lips hang 1.0 below the web, to z -72.0
    wall_r=(144.3, 145.5),           # [lid 4.1; lidN P.wall_r] gland wall, inner face dia 288.6 +-0.1, Ra 1.6
    wall_top_z=-61.32,               # [lid 4.1; lidN NUM rim.z_roof -61.319] wall and boss tops: 8.48 +-0.05 above the web top
    boss_n=12,                       # [lid 4.1; lidN P.boss_n] bosses with M3-6H tapped right through
    boss_r=148.0,                    # [lid 4.1; lidN P.boss_r]
    boss_d=6.5,                      # [lid 4.1; lidN P.boss_d]
    boss_angle0=15.0,                # [lid 4.1] every 30 deg from 15
    s2_t=1.6,                        # [lid 2.2; lidN P.s2_t] glass seat gasket S2 (2.4 only under thin narrow low glass)
    s2_sq=1.55,                      # [lid 3; lidN P.s2_squeezed] S2 squeezed under the glass
    s2_r=(133.0, 144.1),             # [lid 2.2 template B; lidN P.s2_r] S2 runs out to the wall: floor of the edge tube
    s2_tol=0.28,                     # [lid 7.4; R9 4.2] Zoro 1.6 sheet +-0.28
    tube_od=6.0,                     # [lid 2.2; lidN P.tube_od] edge tube S3 (BP-43), 70 Shore A first choice
    tube_id=4.0,                     # [lidN P.tube_id]
    tube_r=141.3,                    # [lid 4.1] tube centre radius, 3.0 above S2
    tube_len=890.0,                  # [lid 2.2] cut length, ends butted with RTV108 over a 10 mm sleeve of the 2 x 3 tube
    top_r=(139.0, 152.0),            # [lid 4.2; lidN P.top_r] top ring M-D05: bore 278.0 +0.2 / 0, outside 304.0
    top_t=2.0,                       # [lid 4.2; lidN P.top_t]
    top_hole_d=3.4,                  # [lid 4.2] 12 holes on dia 296.0 at 15 + 30k deg
    top_hole_pcd=296.0,              # [lid 4.2] (= 2 x boss_r)
    top_csk_d=6.5,                   # [lid 4.2; brief 10.9; lidN P.csk_d] 90 deg countersink to dia 6.5 +0.1 / 0 (head 0.1 proud to 0.5 under)
    rim_screw=("M3", 10.0),          # [lid 2.3 BP-17] 12 x M3 x 10 countersunk ISO 10642 A2, 2.0 key
    # ---- hub M-H01 [lid 4.3] (6061-T6, black anodise Type II, NO bead blasting)
    hub_flange_under=((46.0, 1.50), (54.0, -0.93)),   # [lid 4.3] flange underside cone, bears on G1 from r 50 to 54
    hub_spring_groove=(48.0, 4.4, 0.2),   # [lid 4.3; lidN P.spring_r, P.spring_groove] centre r, width, depth (r 45.8 to 50.2)
    hub_flange_r=54.0,               # [lid 4.3; lidN P.hub_flange_r]
    hub_rim_t=1.2,                   # [lid 4.3; lidN P.hub_skirt_t] rim 1.2 thick, top z 0.27 at r 54
    hub_flange_top=((54.0, 0.27), (51.0, 1.23), (47.0, 3.7)),   # [lid 4.3, 10] flange top under the lugs and up the R3 step to the hub top
    hub_step_R=3.0,                  # [lid 4.3] R3 on the step, as V4
    hub_top_z=3.7,                   # [brief 10.8; lid 4.3, 10; arch 3.9; lidN P.hub_top_z] flat, r 35.45 to 47.0, +-0.1
    hub_top_r=(35.45, 47.0),         # [lid 4.3, 10]
    sleeve_r_in=42.0,                # [lid 4.3; lidN P.sleeve_r_in] sleeve inner radius (annulus outer wall)
    sleeve_R3_z=1.5,                 # [lid 4.3] the R3 at the annulus mouth starts at z 1.5
    sleeve_z_bot=-7.0,               # [lid 4.3; lidN P.sleeve_z_bot] sleeve end
    thread=dict(major=87.6, pitch=1.5, ext_major=(87.57, -0.24), ext_pitch=(86.49, -0.16), ext_root_max=85.76,
                int_minor=(85.98, 0.30), int_pitch=(86.73, 0.21), z=(-7.0, 0.5)),   # [lid 4.3, 4.4, 2.1; lidN P.thread_*] custom M87.6 x 1.5 (6g / 6H less / plus 0.10 for anodising)
    relief_groove=(85.8, 0.5, 1.5),  # [lid 4.3; lidN P.relief_groove_d] dia, z from, z to
    notch_n=12,                      # [lid 4.3; lidN P.notch_n] lock notches across the sleeve end, every 30 deg from 0
    notch=(2.2, 1.2),                # [lid 4.3; lidN P.notch] width, depth
    well_r=(35.45, 36.6),            # [brief 10.8; lid 4.3, 10; arch 3.9; lidN P.well_r] bore dia 70.90 +0.07 / 0, outside r 36.6
    well_z_bot=-7.0,                 # [lid 4.3; lidN P.well_z_bot] well from z -7.0 to the hub top
    hub_rib=(6, 1.0, 30.0, (36.6, 42.0), (-6.0, 3.2)),   # [lid 4.3; lidN P.rib_n, rib_t] n, thickness, first angle (+60k), r, z
    lug_angles=(90.0, 205.0, 330.0), # [brief 10.8; lid 4.3; arch 3.9; lidN P.lug_angles] drum lugs
    lug_w_deg=20.0,                  # [lid 4.3; lidN P.lug_w_deg]
    lug_r=(47.5, 55.5),              # [brief 10.8; lidN P.lug_r]
    lug_z=(3.0, 4.2),                # [brief 10.8; lidN P.lug_z] the space under them is a turned groove
    # ---- gaskets and spring of the hub joint [lid 2.2]
    g1=(1.6, 1.5, (50.0, 54.0)),     # [lid 2.2; lidN P.g1_t, g1_sq, g1_r] hub gasket G1: sheet, squeezed, r
    s7=(2.0, 3.0, 48.0, 1.3),        # [lid 2.2, 4.3; lidN NUM hub.spring_ring_squeeze] spring ring S7 (2 x 3 tube): id, od, centre r, squeeze
    g2=(0.8, 0.75, (46.3, 62.0)),    # [lid 2.2; lidN P.g2_t, g2_sq, g2_r] nut gasket G2 (measured 0.70 to 0.90 on arrival)
    g6=(0.8, 4.0, 283.0),            # [lid 2.2] centring band G6 on the nut collar: thickness, width, length
    # ---- clamp nut M-H02 [lid 4.4] (6061-T6, black anodise Type II, NO bead blasting)
    nut_top=((46.0, -3.87), (62.0, -9.27)),   # [lid 4.4] top face cone (under G2)
    nut_roof=((43.95, -7.0), (44.75, -7.0), (56.0, -9.0)),   # [lid 4.4; lidN P.nut_roof] underside flat, then the line to r 62
    nut_lip=(62.0, 0.8),             # [lid 4.4; lidN P.nut_lip_r, nut_lip_t] lip ends at r 62 with an edge 0.8 thick
    nut_marks=(60.0, 180.0, 300.0, 1.5, 1.0),   # [lid 4.4] V-notches in the lip edge: angles, width, depth
    nut_collar=(43.95, 45.0, -0.6),  # [lid 4.4; lidN P.collar_r_out, collar_top_below_glass_top] collar r in, r out, top z
    nut_posts=(6, 3.0, 58.0, 30.0, -14.79),   # [lid 4.4; lidN P.post_*; NUM nut.post_tip_z] n, dia (0 / -0.1), r, first angle (+60k), tip z
    nut_spokes=((105.0, 235.0, 5.0), 3.0, (37.4, 43.95), (-10.5, -8.0)),   # [lid 4.4; lidN P.spoke_*] angles, width, r, z
    nut_lumps=(6.0, 42.9, (-11.0, -8.0)),   # [lid 4.4; lidN P.lump_*] dia, r, z: M3-6H through, on the spokes
    nut_sight=((135.0, 265.0, 35.0), 2.2, 0.5),   # [lid 4.4; lidN P.sight_*] sight notches: angles, width, depth
    bay_r=(35.5, 37.4),              # [lid 4.4; lidN P.bay_r] bayonet ring
    bay_z=(-12.0, -8.3),             # [lid 4.4; lidN P.bay_z] top outer corner chamfered 1 x 45
    bay_slot=dict(depth=1.1, entry=(25.0, 145.0, 265.0), entry_w=10.0, entry_top=-9.2, floor=-10.8, roof=-9.2,
                  locked=(45.0, 165.0, 285.0), dip=0.3, dip_deg=4.0, end_beyond=2.0),   # [lid 4.4; lidN P.bay_slot_*, lslot_*] L-slots
    cart_turn=20.0,                  # [brief 10.8; lid 10; lidN P.lslot_turn] cartridge locks clockwise as the cook looks into the upturned lid
    lock_screw=("M3", 6.0),          # [lid 2.3 BP-50(lid)] ISO 4028 dog point A2, dog dia 1.75-2.0 x 1.5-1.75, 1.5 key; one fitted
    # ---- cartridge cap with chimney M-C01 [lid 4.5] (6061-T6, black anodise Type II, NO bead blasting)
    cap_profile=((35.25, -12.7), (40.0, -12.7), (42.0, -13.5), (68.8, -17.19), (68.8, -20.4), (71.2, -20.4), (71.2, -21.4),
                 (75.5, -21.4), (75.5, -22.2), (73.0, -22.2), (73.0, -27.0), (70.85, -27.0), (70.85, -21.4), (69.2, -21.4),
                 (69.2, -21.0), (67.6, -21.0), (67.6, -18.22), (42.0, -14.7), (38.0, -14.5), (35.25, -13.75)),   # [lid 4.5] corner points in order
    cap_cone=((42.0, -13.5), (74.0, -17.9)),   # [lid 4.5; lidN P.cap_cone] slot floor line
    chim_r=(33.75, 35.25),           # [lid 4.5; lidN P.chim_r] outside dia 70.50 0 / -0.05
    chim_z=(-13.75, 8.25),           # [brief 10.8; lid 4.5, 10; lidN P.chim_z] chimney top z 8.25 (3.0 mm glass)
    ears=((45.0, 165.0, 285.0), 2.0, (-11.1, -9.8), 36.35),   # [lid 4.5; lidN P.ear, ear_under_z] angles, width, z, tip r (1.1 proud)
    mag_boss=((270.0, 30.0, 150.0), 29.6, 5.5, (5.75, 8.25)),   # [lid 4.5; lidN P.boss_mag] angles, inner r, width, z
    mag_pocket=(3.25, 1.7, 32.1, 0.8),   # [brief 10.9; lid 4.5; lidN P.pocket_mag] dia, depth from below, centre r, roof
    land_d=137.60,                   # [lid 4.5; lidN P.ring_land_r x2] 0 / -0.05
    land_relief=(0.25, (-20.4, -17.9)),   # [lid 4.5; lidN P.relief_z] depth, z
    cap_flat=(-20.4, (68.8, 71.2)),  # [lid 4.5; lidN P.flat_z]
    cap_ledge=(-21.4, (71.2, 75.5)), # [lid 4.5; lidN P.ledge_z, ledge_r] pad ledge, open to the outside
    cap_marks=((60.0, 180.0, 300.0), 0.3, 5.0, (63.0, 68.0)),   # [lid 4.5] engraved lines: angles, depth, length, r
    skirt=(146.0, 141.7, -27.0),     # [lid 4.5; lidN P.skirt_r, skirt_z_bot] outside dia 0 / -0.1, bore +0.1 / 0, bottom z
    cord_groove=(2.2, 143.3, -25.2), # [lid 4.5; lidN P.cord_groove_bottom_d, cord_z] width, bottom dia +-0.05, centre z
    cap_keys=((30.0, 150.0, 270.0), 1.0, 74.2, (-24.2, -22.2)),   # [lid 4.5; lidN P.key_r_out, key_z] angles, width, r out, z
    magnet=(3.18, 1.59),             # [lid 2.3 BP-11; lidN P.magnet_d, magnet_t] N42SH K&J D21SH
    magnet_r=32.1,                   # [brief 10.8; lid 10; arch 3.9; lidN P.magnet_r]
    magnet_top_z=7.45,               # [brief 10.8; lid 10; arch 3.9; lidN P.magnet_top_z] 3.0 mm glass, locked
    magnet_angles=(270.0, 30.0, 150.0),   # [brief 10.8; lid 10; arch 3.9; lidN P.magnet_angles]
    # ---- nozzle rings M-C02p (PEEK), M-C02 (acetal), M-C02b (acetal 1.5) [lid 4.6]
    ring_profile=((68.9, -17.20), (74.0, -17.9), (75.5, -16.54), (76.0, -17.14), (75.5, -17.74), (75.5, -19.4), (68.9, -19.4)),   # [lid 4.6] locked
    ring_ribs=(12, 1.5, 15.0, (72.5, 75.45)),   # [lid 4.6; lidN P.rib_n_noz, rib_w, rib_r0] n, width, first angle (+30k), r
    nozzle_gap=2.0,                  # [lid 4.6; lidN P.nozzle_gap] 2.00 +-0.05 rib height above the lip crest (1.50 on M-C02b)
    nozzle_r=76.0,                   # [lidN P.nozzle_r]
    ring_bore_d=137.80,              # [lid 4.6; lidN P.ring_bore_d] +0.05 / 0, both materials
    ring_bead_d=dict(peek=137.40, acetal=137.30),   # [lid 4.6; lidN P.bead_in_d] bead inside dia, 0.3 wide at the bore's lower edge
    ring_travel=(1.2, 1.0),          # [lid 4.6; lidN NUM ring.travel_up_locked, travel_down_locked] up, down
    s4_pads=(6, 8.0, 73.3, 0.0, 1.0),   # [lid 2.2, 4.6; lidN P.pad_*] n, length, r, first angle (+60k), squeeze locked (2 x 3 tube)
    # ---- filter frame M-C04, pack, carbon [lid 4.7, 2.3]
    frame_r=(69.2, 70.1),            # [lid 4.7; lidN P.frame_r]
    frame_z=(-31.0, -21.4),          # [lid 4.7; lidN P.frame_z]
    frame_flange=((70.1, 73.0), (-31.0, -30.0)),   # [lid 4.7; lidN P.frame_flange_r, frame_flange_t] underside is the G10 face, flat within 0.1
    frame_band_groove=(4.7, 0.1, (-26.2, -21.5)),   # [lid 4.7; lidN P.band_groove] width, depth, z
    comb=(2.0, (-32.0, -30.0), 30.0, 46, 1.0, 3.0),   # [lid 4.7; lidN P.comb_w] bar width, z, at y +-30, notches, depth, pitch
    pack_r=69.0,                     # [lidN P.pack_r] pleat pack radius
    pack_z=(-31.0, -21.0),           # [lid 4.7; lidN P.pack_z] 10 mm packs only
    pleat=(46, 3.0, 0.45),           # [lid 6; lidN P.pleat_n, pleat_pitch, media_t] pleats, pitch, media thickness
    honey=(33.0, -13.75, 5.75),      # [lid 10; lidN P.honey_r, honey_z] carbon plug dia 66, trimmed to 19.5: r, z bottom, z top
    g7=(0.8, 4.5, 440.0),            # [lid 2.2] frame band G7: thickness, width, length (two pieces)
    g8=(0.8, 19.0, 210.0),           # [lid 2.2] carbon wrap G8
    # ---- basket M-K01 [lid 4.8; DNr1 2] (6061-T6, clear anodise, NO bead blasting)
    bk_t=1.0,                        # [lid 4.8; lidN P.bk_t] wall
    bk_r_in=73.65,                   # [lid 4.8; lidN P.bk_r_in] bore dia 147.3 +0.1 / 0
    bk_top_z=-22.5,                  # [lid 4.8; lidN P.bk_top_z] rim top, 0.3 under the cap's flange (z -22.2)
    bk_flange_top_z=-35.65,          # [lid 4.8; lidN P.bk_flange_top_z] at r 50, falling 1.0 outward
    bk_flange_slope=1.0,             # [lid 4.8; DNr1 2] fall from r 50 to r 74
    bk_dish_under_z=-43.0,           # [lid 4.8; lidN P.bk_dish_under_z] food room 30.0
    bk_cone_outer=((41.0, -43.0), (50.0, -36.0)),   # [DNr1 2; V4 step_r, dish_z_bot, flange_z_bot] food-side cone line (38 deg)
    bk_ledge=(71.0, -31.05),         # [lid 4.8; lidN P.bk_ledge] ledge inner r and top (holds the frame: G10 gap 0.05)
    bk_ledge_style="lip",            # [DNr1 2] 1.0 lip turned with an undercut
    bk_slots=116,                    # [lid 4.8; lidN P.bk_slots] radial slots, 12.89 cm2
    bk_slot_w=1.5,                   # [lid 4.8; lidN P.bk_slot_w] +-0.1
    bk_slot_web_min=0.8,             # [R1 6.3] web between slots
    bk_slot_clear_dish=1.0,          # [V4 rule; DNr1 2] lowest slot edge 1.0 above the dish floor
    bk_slot_clear_bend=0.9,          # [V4 rule; DNr1 2] highest slot edge 0.9 below the cone/flange corner
    bk_slot_angle0=1.0,              # [DNr1 2] no slot on the section plane
    bk_open_target=12.67,            # [V4 checks] cone open area, cm2
    bk_bead=(0.4, 1.0, -23.4, 3, 10.0, (90.0, 210.0, 330.0)),   # [lid 4.8; lidN P.bk_bead, bk_bead_arcs] height, axial length, top z, arcs, arc length, angles; 45 deg flanks
    bk_keys=(30.0, 150.0, 270.0),    # [lid 4.8] key notches through the wall
    bk_key_notch=(1.3, 2.0),         # [lid 4.8, 2.1] width +0.1 / 0, depth from the rim top
    mesh=(2, 0.5),                   # [lid 4.8; R2 BP-28] two layers of 40-mesh 304 (wire 0.25: 0.5 per layer, est.), bonded with RTV108
    s5_cord=(2.0, 456.0),            # [lid 2.2] basket cord S5: dia, length (red 232 C grade)
    # ---- lower lid: values the CAD of the lid engineer adds (corrections L-n and readings RL-n are in INTERFACES.md)
    edge_break=0.3,                  # [lid 4] break every edge 0.2 to 0.3 (outside edges a hand or a pan can touch: 0.3)
    inside_R=0.5,                    # [lid 4; R1 6.3] inside corners R0.5 unless stated
    s1x_t=3.0,                       # [lid 2.2 S1x; brief 10.9] alternative pan ring, closed-cell silicone sponge 3.0 (BP-42), template A
    s2b_t=0.8,                       # [lid 2.2, 5, 11.1] second ring of 0.8 on S2 (2.4 in all) only under thin, narrow, low glass
    # ---- rim restyle (brief 10.14 item 4, 29 Nov): the band is closed from outside; glass seat, gland, bore, screws, lips unchanged [CAD, lid engineer]
    rim_outer_wall_t=1.2,            # [brief 10.14 item 4; R1 6.3 wall >= 0.8] outer wall on the seat ring, r 150.8 to 152.0, flush with the top ring's outside; its top is the same hard stop as the gland wall (8.48 +-0.05, one set-up)
    rim_pocket_end_R=2.65,           # [CAD; R1 6.3 inside corners] 12 lightening pockets between the gland wall and the outer wall (5.3 wide): full-round ends, so no cusp where a post met a wall (audit G-18); cutter dia 5 or less
    rim_web_min=6.5,                 # [lid 4.1 boss dia 6.5] solid web left at each screw between two pocket ends, at mid-channel: 1.75 of metal round the M3 thread, as the old boss
    rim_pocket_floor_R=0.5,          # [lid 4.1 (R0.5 at the wall's outer foot, as before)] pocket floor-to-wall radius (bull-nose cutter)
    rim_pocket_break=0.2,            # [lid 4] break on the pockets' top edge under the top ring
    rim_root_R=2.0,                  # [brief 10.14 item 4 "a soft root"] radius where the band meets the brim
    rim_joint_break=0.3,             # [brief 10.14 item 4; lid 4 "0.2 to 0.3"] 0.3 x 45 on both sides of the joint top ring / outer wall: an even V-line 0.6 wide that hides a step of 0.1
    rim_brim_edge_R=(1.0, 0.7),      # [brief 10.14 item 4] brim outer edge evenly rounded: top radius, bottom radius of the outer lip (the 2.2 tall edge keeps 0.5 straight)
    rim_vent=(12, 3.0, 0.3, 0.0),    # [brief 10.14 item 4 "a way out that does not show"] breather / weep slots across the outer wall's top, one per pocket: count, width, depth, first angle (+30k); the floor is level with the foot of the joint's V, so the slot lies inside the V
    rim_band_od_tol=0.05,            # [CAD] dia 304.00 +-0.05 on the top ring AND on the seat ring's band, so that the joint has no step (drawings)
    # ---- corrections after the audits of 29 Nov (review/AUDIT_geometry.md G-14 to G-21, AUDIT_looks.md L-6) [CAD, lid engineer]
    hub_window_R=1.5,                # [audit G-15, G-18; R1 6.3] corner radius of the six annulus windows between the hub's ribs (cutter dia 3, 10.7 deep: R0.5 cannot be cut there); the ribs run into the R3 mouth and blend with the same radius
    hub_rib_z0=-5.8,                 # [audit G-15/G-18 follow-on] rib underside: level with the roof of the 12 lock notches (2.2 x 1.2 from z -7.0), which already cut every rib's outer end to this height; the definition's -6.0 left a 0.2 step
    keyseat=(6.0, 1.6, 0.3),         # [lid 4.4 machine access; audit G-18] the nut's L-slots as the dia 6.0 x 1.6 keyseat cutter makes them: cutter dia, thickness, travel of its axis (deg) each side of the locked angle while it is 0.3 lower (the dip). The slot's end and the dip's two ends are the cutter's own R3.0; the ear's tip corners have 0.37 of room in the dip (0.26 with the slot 0.05 shallow)
    cap_root_R=dict(ear=0.5, key=0.4, stop=1.0),   # [audit G-18] upright inside corners a cutter leaves on the cap: ear flanks R0.5 (cutter dia 1), key flanks R0.4 (cutter dia 0.8; a key root over R1.0 would foul the basket's notch, 0.15 a side), plug stops R1.0 (cutter dia 2, 2.5 deep)
    nut_rot=5.0,                     # [CAD; lid 4.4, 11.2 step 11] the nut as locked in the model: turned on 5 deg so that the lump at 235 meets the notch at 240 (lock positions are 5 + 10k deg)
    nut_join_r=43.95,                # [CAD correction L-1] spokes and lumps rise to the nut's underside outboard of this radius (the hub's sleeve is inside r 43.785)
    nut_spoke_out=48.7,              # [CAD correction L-1] spoke ends where a 45 deg chamfer from its bottom (z -10.5) meets the roof line
    lock_hole=(2.5, -5.8, -4.4),     # [CAD correction L-2] lump hole: tap drill dia; M3-6H thread up to z (nut frame); drill on to z, through the nut's thread
    mag_ring=(36, 5.0, 10.0),        # [CAD correction L-3] magnet pockets: count, first angle, pitch (cap frame): one pocket lies under the Hall element in every lock position
    ring_bore=dict(acetal=137.68, peek=137.80),   # [brief 10.10 item 2; lidN NUM ring.material_decision_numbers] acetal bore sized for 15 C (first-build ring, +0.05 / 0); PEEK 137.80 [lid 4.6]
    ring_bead_h=0.3,                 # [lidN P.bead] bead 0.3 tall at the bore's lower edge
    ring_bead_chamfer=0.15,          # [CAD; lid 4 edge break] lead chamfer on the bead's lower inner edge (it snaps over the land)
    ring_rib_R=0.5,                  # [lid 4.6] rib top edges R0.5
    nozzle_gap_b=1.5,                # [lid 4.6] M-C02b: lip crest 0.5 higher, ribs 0.5 shorter (1.50 +-0.05)
    ear_R=0.3,                       # [lid 4.5] ears' lower corners R0.3
    detent_ramp_deg=30.0,            # [lid 4.4] 30 deg ramp into the 0.3 dip (RL-1: the dip floor spans the last 4 deg, the ramp leads into it)
    cap_mark_w=0.5,                  # [CAD est.] width of the three engraved lines (0.3 deep x 5 long, lid 4.5)
    cart_lock_text=("LOCK", 3.5, 0.3, 183.0, 65.15),   # [brief 10.8 item 2; audit L-6, G-16] text, height, depth, start angle, mid radius: single-line letters on the cap's slot floor after the 180 deg mark, tops towards the axis, reading with the arrow (counter-clockwise seen from above = the locking turn); r 63.4 to 66.9, outside the nut's lip (r 62), so it shows through the glass
    lid_marks_arrow=(12.0, 0.5),     # [CAD] arrow length (along the rim) and line width, engraved after the text on the same radius
    cap_engrave=(0.5, 2.2, 1.2),     # [audit G-16: letter gaps >= 0.5; engraving cutter dia 0.5] stroke width (= cutter dia) of the lines, letters and arrow; letter width; clear gap between letters
    comb_notch_w=1.2,                # [CAD est.] top width of the HOLDING comb's (M-X02c, printed) trapezoid notches (1.0 deep, 3.0 pitch, lid 4.7)
    comb_slot=(1.0, 0.8),            # [audit G-14; R1 6.3] the FRAME's comb notches are plain slots: width (a dia 1.0 end mill, 1.0 deep; the definition's V would pinch the 0.45 media and a 0.6 flat needs a 0.6 cutter), least tooth left after the last slot
    pad_free=3.0,                    # [lid 2.2; lidN P.pad_od] pad height free (2 x 3 tube lying on the ledge)
    g6_z=4.0,                        # [lid 2.2] band G6 stands 4.0 up the collar from the nut's top face (RL-2: it ends 0.9 above the collar top, in the hole)
    g8_t=0.69,                       # [CAD] carbon wrap G8 drawn at 0.69 (0.8 sheet squeezed in the r 33.0 to 33.75 gap)
    mesh_overlap=5.0,                # [CAD est.] template E: the cone development closes with a 5 mm overlap, bonded under the RTV108 beads
    # ---- tools of the lower lid [lid 2.1, 4.9]
    key_disc=dict(d=128.0, open_d=78.0, holes=(6, 3.6, 58.0, 0.0), tongue=(20.0, 60.0, 50.0, 64.0), t=2.0, top_z=-12.29),   # [lid 2.1 M-X06b, 4.9; lidN NUM key.top_face_z] nut key, 304 2.0, tongue w, L, bend deg, bend r
    spanner=dict(open_d=96.0, notch_r=(48.0, 56.5), notch_deg=21.0, handle=(25.0, 150.0), hole=(6.0, 130.0), t=2.0),   # [lid 2.1 M-X06a] hub spanner, 304 2.0, above the glass
    gauge=dict(hole=(66.0, 70.0), r100=(40.5, 44.5), plug_d=91.9, t=2.0, r_hole=46.8, foot_r=(145.0, 152.0)),   # [lid 2.1 M-X07; lidN NUM glass.hole_upper_edge] dome gauge, 5052 2.0; foot outside the Ø282 glass [CAD]
    templates=dict(A=(124.5, 163.0), B=(133.0, 144.1), C=(50.0, 54.0), D=(46.3, 62.0), t=1.5, pin=3.2),   # [lid 2.1 M-X03] 5052 1.5, two pin holes each
    disc_guide=(138.0, 1.5),         # [lid 2.1 M-X01] filter-disc cutting guide, 5052 1.5
    press=dict(pitch=3.0, depth=10.0, width=170.0, grooves=50, base=6.0, land=0.6, pins=(4.0, 4.3)),   # [arch r1 2.2 M-X02; lid 2.1] male and female combs and holding comb, MJF PA12; 50 grooves for 46 pleats [CAD], guide pins dia 4 in 4.3 holes [CAD]
    corer=dict(block=(100.0, 100.0, 20.0), saw_od=70.0, plug_d=66.0),   # [arch r1 2.2 M-X04; R2 BP-06, BP-23] carbon coring jig, MJF PA12; 70 mm hole saw

    # ======================================================================== JOINT (brief 10.8 item 2: binding for both)
    drum_turn=30.0,                  # [brief 10.8; arch 3.2] drum locks 30 deg clockwise seen from above
    drum_press=0.5,                  # [arch 3.2] pressed down 0.5 onto the seat ribs to fit or remove
    hall_r=32.1,                     # [brief 10.8; arch 3.9; lidN P.hall_r] Hall element radius
    hall_z=11.0,                     # [arch 3.3, 3.9; archS hall_z] element height (rule: z 11.5 or lower; the lower lid computed at 11.5)
    hall_z_max=11.5,                 # [brief 10.8; lidN P.hall_z]
    guard_z=(9.5, 10.0),             # [brief 10.8; arch 3.2; lid 10; lidN P.guard_z] never lower than z 9.5
    guard_fine=(29.0, 35.0, 2.4, 3.0),   # [brief 10.8; arch 2.3, 3.2; archS guard_holes] r from, r to, hole dia, hex pitch (rule: 2.5 or smaller)
    drum_z0=0.3,                     # [brief 10.8; arch 3.2; lid 10; lidN P.drum_z0; V4 drum_z0] drum foot
    carbon_top_z=5.75,               # [lid 10; archS carbon_top_z]
    seal_r=(35.5, 37.0),             # [brief 10.8; arch 3.2; archS seal_r] fresh-air sponge ring on the well rim
    lid_mass_t3=1202.4,              # [lidN NUM mass.lower_lid_t3.0] g
    lid_mass_t4=1374.0,              # [lid 9; lidN NUM mass.lower_lid_t4.0] g (the hooks' load case: 1.40 kg)
    hook_load=45.0,                  # [brief 10.8; arch 3.7] N on the three hooks

    # ======================================================================== PUCK (owner: puck engineer) [arch 3]
    # ---- drum outside and air path: CAD V4 [arch 3.2]
    drum_r=61.5,                     # [arch 3.2; archS drum_r; V4 puck_r] dia 123.0
    drum_top_z=27.0,                 # [arch 3.2; V4 puck_top_z] at the neck
    crown=0.5,                       # [arch 3.2; V4 crown] z 26.5 at r 57.5
    edge_R=4.0,                      # [arch 3.2; V4 edge_R]
    skin_t=1.5,                      # [arch 3.2; V4 shell_t]
    skirt_r_in=60.0,                 # [arch 3.2; V4 skirt_r_in]
    skirt_chamfer=(61.0, 2.3),       # [arch 3.2; V4 skirt_chamfer] inner chamfer from (60.0, 2.3) to (61.0, 0.3)
    deck_z0_outer=10.2,              # [arch 3.2; V4 deck_z0_outer] deck underside r 38.6 to 60.0
    deck_land=(37.0, 38.6, 9.5),     # [arch 3.2] land the inlet sleeve seats on (V4 to r 38.5)
    deck_recess=(31.0, 37.0, 11.0),  # [arch 3.2] recess over the guard: underside z 11.0
    deck_top=((31.0, 38.0, 12.0), (38.0, 60.0, 11.5)),   # [arch 3.2] deck top by radius band
    deck_e03=(12.8, (38.6, 56.9), 9.0),   # [arch 3.2, 3.3] deck thickened downward under the Hall board's pocket
    bm=(26.0, 16.0, 5.0, 1.0),       # [arch 3.2; V4 bm_*] bellmouth throat r, top z, lip R about (31.0, 16.0), wall
    guard_d=73.3,                    # [arch 2.3, 3.2; archS guard_r 36.65] inlet guard M-F01, 304 0.5, in the recess r 37.0 (0.35 per side)
    guard_t=0.5,                     # [arch 2.3]
    guard_coarse=(4.0, 4.8),         # [arch 2.3; V4 guard_hole_d, guard_pitch] holes outside r 29 to 35
    guard_recess_r=37.0,             # [arch 3.2; archS guard_recess_r]
    guard_pips=(6, 2.0, 35.5),       # [arch 3.2] six printed pips dia 2 at r 35.5 hold the guard 1.0 below the recess ceiling
    sleeve_flange=((35.8, 38.5), (8.5, 9.5)),   # [arch 3.2; archS slv_flange] inlet sleeve M-F02 flange
    sleeve_tube=((35.8, 37.0), (5.9, 8.5)),     # [arch 3.2; archS slv_tube] tube to its foot at z 5.9
    seal_sheets=(2.4, 3.2, 4.0),     # [arch 3.2; archS seal_sheets] sponge sheet chosen at assembly: squeeze 20 to 40 %
    seal_free_gap=(2.2, 1.5, 2.9),   # [arch 3.2] foot to rim: nominal, min, max over the print tolerances
    seam_deg=30.0,                   # [brief 10.1; arch 3.2; V4 reveal_deg]
    seam_len=6.5,                    # [arch 3.2; V4 reveal_len]
    seam_floor_r=55.87,              # [arch 3.2; V4 reveal_floor_r]
    seam_face_z=(18.45, 22.98),      # [arch 3.2; archS seam_face_z] lower and upper wall at the drum face (normal width 3.92)
    seam_lip_t=1.5,                  # [arch 3.2; V4 reveal_lip_t] sharp lower lip as printed
    seam_pins=(4.3, 4.7),            # [arch 3.2, 6.2] arrival gauge: enters / does not enter, vertically
    skin_under=((26.0, 25.40), (40.0, 25.26), (59.0, 25.0)),   # [arch 3.2] underside of the crowned skin
    cap_band=(59.0, 61.5),           # [arch 3.2]
    neck_fillet=5.0,                 # [arch 3.2, 3.5; archS neck_fillet] R5 at the neck's foot
    hooks=dict(angles=(90.0, 205.0, 330.0), deg=24.0, foot_r=(52.0, 57.5), foot_z=(2.0, 3.0), leg_r=(56.0, 57.5),
               tooth_r=55.8, tooth_z=(3.0, 4.2)),   # [arch 3.2; archS hook_*] bayonet hooks; locked with the hook tops on the lug undersides
    seat_ribs=((0.0, 120.0, 240.0), 1.5, (42.5, 46.5), 4.2),   # [arch 3.2; archS seat_rib_*] angles, thickness, r, bottom z
    lock_text=(3.0, 0.3),            # [arch 3.2] LOCK and arrow on the drum top: text height, raised
    # ---- drum construction [arch 3.2]
    cols=dict(n=4, r=51.2, angles=(40.0, 125.0, 225.0, 310.0), split_z=17.0, stub_d=8.0, stub_z0=11.5, hole_d=5.3,
              head=(8.4, 8.65, 17.0, 22.7), nut_slot=(5.8, 2.7, 19.2, 21.9, 1.3, 0.3), screw_hole=(3.5, 24.5),
              sleeve=(5.0, 9.0, 10.2), screw=("M3", 12.0)),   # [arch 3.2; archS col_*] four screw columns with steel sleeves
    svc=dict(r=52.5, deg=285.8, w=10.0, d=6.0, wall=1.0, funnel=4.0, lips=0.5, skin_hole=(11.0, 5.0)),   # [arch 3.2, 3.3; archS svc_col] service channel
    groove=(7.0, 1.0, (28.0, 50.0), 285.8),   # [arch 3.3] cable groove on the skin: width, depth, r, angle
    neck_cable_hole=(11.0, 5.0, (27.0, 32.0), 285.8),   # [arch 3.3, 3.5; archS mouse] in the neck's foot
    # ---- sensor boards in the drum [arch 3.3, 5.4]
    e03=dict(r=(30.5, 56.5), w=12.0, t=0.8, top_z=10.8, deg=270.0, pocket=(26.8, 12.8), floor=(9.0, 10.0),
             hall_x=1.6, j1=(43.0, 54.4, 1.8, 6.0), j2=(43.0, 50.65, -6.0, -1.8), sock_h=3.4, plug_top=14.7),   # [arch 3.3; archS e03_*]
    deck_plug_hole=(44.0, 49.6, -11.7, -7.5),   # [arch 3.3; archS e03_hole] r0, r1, t0, t1 (t mm along the rim from 270 deg)
    e04=dict(L=22.0, W=8.0, body=12.0, neck=(2.0, 10.0), t=0.8),   # [arch 5.4; archS e04] probe board
    e04_in=(48.0, 56.0, -36.0, -14.0, 5.3),    # [arch 3.3; archS e04_in] intake probe: r0, r1, t0, t1, board underside z
    e04_exh=(47.0, 55.0, -3.0, 9.0, -12.0),    # [arch 3.3] exhaust probe: r0, r1, body t0, t1, sensor t (archS e04_exh t -13..9 includes the sensor)
    # ---- motor, hat, hub cup, wheel [arch 3.4; R6]
    z_bell=14.8,                     # [arch 3.4; archS z_bell] bell face = hub cup floor inside
    motor_H=13.5,                    # [arch 3.4; R6 4.1] mounting face to bell face, est. UNCONFIRMED until gate G1
    hat_seat_offsets=(-0.4, -0.2, 0.0, 0.2, 0.4),   # [brief 10.8 item 1; arch 3.4] five hat files: seat for H = 13.5 + offset
    hat_flange=(25.9, (25.5, 27.0)), # [arch 3.4; archS hat_flange_r, hat_flange_z] dia 51.8 in the skin opening dia 52.4 with 3 crush ribs
    hat_key_notch=(3.8, 1.2, 180.0), # [arch 3.4] width, depth, angle (the skin's key is 3.0 wide)
    hat_boss=(15.0, 30.25),          # [arch 3.4; archS hat_boss_r, hat_top_z] dia 30.0, top 0.10 to 0.20 above (post tops - 0.5)
    hat_pocket_r=13.8,               # [arch 3.4; archS hat_pocket_r] dia 27.6
    hat_ceiling_min=1.5,             # [arch 3.4]
    hat_motor_holes=(12.0, 2.2, 4.4, 45.0),   # [arch 3.4; R6 4.1; CORRECTED: arch gives csk dia 3.6 "heads flush", but the M2 head is 3.8-4.0 x 1.2 with a 0.2 band (arch 2.4 BP-59): it would stand 0.4 proud; 4.4 seats a 4.0 head flush, a 3.8 head 0.1 under. INTERFACES Conflicts C-5] bolt circle (G1), hole, csk dia, first angle (G1, UNCONFIRMED)
    hat_relief_d=7.0,                # [arch 3.4]
    hat_lead_slot=(4.6, (8.0, 15.0), 0.0),   # [arch 3.4] width, r, angle (leads at 0 deg, G1)
    hat_posts=(3, 6.5, 21.0, (15.0, 135.0, 255.0), 30.6, 4.5),   # [arch 3.4; archS post_*] n, dia, r, angles, top z, M3 depth (blind)
    tstat_seat=(21.0, 8.0, 0.6, 19.5, 75.0),   # [arch 3.4] length (tangential), width, depth, centre r, angle
    cup=dict(floor=(13.6, 14.8), r_in=14.0, r_out=15.0, wall_top=23.3, flange=((15.0, 19.0), (20.8, 22.3)), pcd=34.0,
             bore=1.50, bell_screws=5.0, vent=(6, 3.0, 18.0), recess=(9.0, 0.3)),   # [arch 3.4; archS cup_*] hub cup M-FW03
    clamp_ring=((15.3, 19.3), (23.3, 24.3), (3, 2.8, 0.95)),   # [arch 3.4] M-FW05: r, z, bosses (n, dia, height)
    wheel=dict(r=40.0, le_r=27.0, blades=11, blades_b=13, beta=(25.0, 40.0), beta2_b=60.0, blade_t=1.2, exit_w=8.5,
               back_z=(23.1, 24.1), back_r=(19.5, 40.0), hub_ring=((15.3, 19.5), (22.3, 23.3)), bore=30.6,
               shroud_t=1.0, lip_r=(29.6, 30.6), lip_z=(13.4, 14.4), tip_shroud_z=(13.6, 14.6),
               bal_rib=((24.0, 25.0), (21.6, 23.1))),   # [arch 3.4; archS imp_*; V4 imp_*] wheel A (B: 13 blades, 60 deg exit)
    nose_min=13.5,                   # [arch 3.4; R6] hub cup nose z 13.5 or higher
    tip_min=11.0,                    # [arch 3.4; R6] shaft tip z 11.0 or higher
    # ---- neck [arch 3.5]
    neck=(28.0, 26.0, (27.0, 37.0)), # [arch 3.5; archS neck_*] r out (dia 56), bore r (dia 52), z
    collar=(28.0, 35.0, 37.0, (33.0, 35.0)),   # [arch 3.5] r, top z, underside cone z at the neck / at its edge (archS collar_z 34-37 is a simplification)
    collar_nuts=(((16.0, 26.5), (-16.0, 26.5), (-16.0, -26.5), (16.0, -26.5)), 9.0, 32.5, 5.8, 2.9, 1.6, 3.5),   # [arch 3.5] xy, boss dia, boss bottom z, nut AF, depth, roof, hole
    pilasters=((34.0, 163.0, 209.4, 348.5), 16.0, (24.2, 26.0), (27.0, 28.6), 3.2),   # [arch 3.5; archS pil_*] angles, deg long, r, z, pad sheet
    hat_skin_hole=(52.4, 3, 0.4, 1.0),   # [arch 2.3, 3.4] skin opening dia, crush ribs (n, proud, width) [arch 2.2 class R]
    hat_key=(3.0, 1.0, 180.0),       # [arch 3.5] key on the skin's opening: width, proud, angle (z 25.5 to 27.0)
    # ---- fan board M-E02 [arch 5.3]
    fb=dict(d=50.0, t=1.0, z=(30.6, 31.6), top_max=4.5, under_max=3.4, under_r=(15.5, 24.3), pad_r=(4.0, 14.5),
            slot=(8.0, 17.0, -2.4, 2.8), notch_n2=(7.0, 1.5, 235.0), holes=(3.4, 21.0, (15.0, 135.0, 255.0)), washer_d=7.0),
    fb_pad=(0.5, 0.35),              # [arch 3.4; archS fb_pad] thermal pad on the hat boss: free, squeezed
    # ---- head [arch 3.6]
    head=dict(r=40.0, z0=37.0, wall_top=52.8, wall_r=(38.5, 40.0), chamfer=1.0, floor=1.5, recess=(54.0, 0.5),
              bosses=(8.0, 3.0, 5.2), ring_gap=0.3),   # [arch 3.6; archS head_*] shell M-G01
    kidney=dict(y_in=21.25, y_in_out=21.75, x_mid=6.0, x_cut=14.0, w_mid=4.75),   # [arch 3.6; archS kidney_x] kidney slots in the floor
    pocket=(55.0, 35.5, 44.5),       # [brief 10.12 item 4: one pack, the Jauch LP103450JH 54 x 34.5 (listed), class K 0.5 per side; arch 3.6 had 63.0 x 41.5 for the USE pack] between ribs, rib top z
    pocket_ribs=dict(t=1.0, y=(17.75, 18.75), x=(15.0, 25.0), stop_x=27.5, stop_y=(10.0, 16.5), x0=6.5, stop_y_plus=(3.0, 9.0)),   # [arch 3.6, resized for the Jauch pack and moved +6.5 in x so that its wires reach E1-J2, brief 10.12]: ribs at x0 +- x, stops at x0 +- stop_x
    head_posts=(((24.7, 24.7), (-24.7, 24.7), (-24.7, -24.7), (24.7, -24.7)), 7.6, 50.9, 2.4, 9.0, (4.3, 1.9, 47.0, 48.9), 1.3),   # [arch 3.6; archS hb_posts] xy, dia, top z, hole dia, depth, M2 nut slot (AF, h, z0, z1), wall
    usb_notch=(13.7, 45.2, 90.0),    # [arch 3.6] width, bottom z, angle (+y)
    stack=(("head floor, nylon (1.0 over the neck bore in a dia 54 x 0.5 recess); foil tape 0.1 under it", 1.5),
           ("silicone sheet 0.5 on the outer floor; aerogel disc 1.0 in the recess", 0.5),
           ("aluminium spreader plate M-G05 (polyimide tape 0.06 on it)", 0.5),
           ("battery pack (first choice 10.0 at most)", 10.0),
           ("room for the pack to swell (1.34 over the tape)", 1.4),
           ("head board M-E01", 1.0),
           ("top ring M-G02 on its four bosses: bosses 1.2 above the board, ring 1.5", 2.7)),   # [arch 3.1; archS stack]
    ring=((24.3, 40.0), 1.5, (53.1, 54.6), 0.8, (7.0, 1.2)),   # [arch 3.6; archS ring_*] top ring: r, thickness, z, outer chamfer, bosses (dia, height)
    cap=(47.4, 1.0, (53.4, 54.4), (2.2, (90.0, 210.0, 330.0), 25.9, 0.5), 0.6),   # [arch 3.6; archS btn_r] button cap: dia, t, z, tabs (w, angles, r, free), side gap
    switch=(5.1, 1.5, (0.15, 0.25)), # [arch 3.6; R8 SW1] TS-1187A body, height, travel (UNCONFIRMED)
    plate=(75.0, 0.5, 2.2),          # [arch 3.6] spreader plate dia, thickness, rib slot width
    aerogel=(53.0, 1.0),             # [arch 3.6] disc
    head_sil_ring=((27.0, 37.5), 0.5),   # [arch 3.6] silicone ring on the outer floor
    pack_gate_t=10.34,               # [arch 3.6 gate G2] a pack is used only if it measures this thick or less
    # ---- head board M-E01 [arch 5.2]
    hb=dict(d=74.6, t=1.0, z=(50.9, 51.9), holes=2.4, slots=(3.4, (23.1, 26.5), (90.0, 210.0, 330.0)),
            top_max=1.1, top_switch=1.5, under_dzone_max=9.0, pack_free_y=21.9),   # [arch 5.2]
    led=(36.1, 0.8, tuple(c + d for c in (180.0, 270.0, 0.0) for d in (-30.0, -18.0, -6.0, 6.0, 18.0, 30.0))),   # [arch 5.2; archS led_*] r, height, angles

    # ---- UPPER LID after brief 10.14 (appearance corrections, 29 November). Owner: puck engineer. The keys above keep the two
    #      definitions' values (the source checks compare them); the upper lid's model is built from the keys below where they differ.
    up14=dict(
        # head: base M-G01 (floor, posts, lip) + cap M-G02 (one printed cup: top, wall, port) [brief 10.14 item 1, 2]
        seam=0.5,                    # [brief 10.14: one narrow even shadow line, 0.3-0.5] cap skirt to base rim, and cap bore to button cap
        base_R=1.3,                  # [audit L-10] round on the head's bottom outer edge (was a 1.0 chamfer); height unchanged
        base_rim_z=38.5,             # [CAD] base rim top = the floor's top: the R1.3 round ends at z 38.3, then a 0.2 land with its edge broken
        lip=((37.1, 38.2), 39.2),    # [CAD] base lip 1.1 inside the cap's skirt (r, top z): closes the shadow line (z 38.5-39.0) to light and sight, 0.2 above the skirt's edge; 0.3 to the skirt; 0.36 under the pack's corners (z 39.56); 0.3 to the plate's edge r 36.8
        cap_wall=(38.5, 40.0),       # [arch 3.6 wall r] the cap's skirt (the head's side), from z 39.0 to the top
        cap_skirt_z=39.0,            # [CAD] skirt bottom: 0.5 above the base rim
        cap_plate=(53.1, 54.6),      # [arch 3.6 ring z] top plate; head top z 54.6 unchanged
        cap_top_R=2.0,               # [brief 10.14: outer edge rounded, R 1.5 or more] outer top edge (wall on the diagonal 1.29)
        cap_bore_r=24.2,             # [CAD] button cap r 23.7 + 0.5 seam (was 24.3)
        cap_boss=(7.0, 1.2, 4.2, 0.25),   # [arch 3.6] seat boss dia, height (board top 51.9 to 53.1); countersink dia, band depth (M2 head 4.0 x 1.2, 0.05 under flush)
        edge_R=0.3,                  # [audit L-10] small edge breaks on the head (bore edge, skirt edge, button cap, base rim)
        post_d=8.0,                  # [audit G-10] post dia (walls of the M2 nut slot >= 1.0); posts trimmed at r 38.2 inside the skirt
        post_nut_af=4.3,             # [fits class N] M2 nut pocket across flats (4.0 + 0.3), slot along the wall, a flat facing outward
        plate=(73.6, 17.4, 1.0),     # [audit G-5] spreader plate M-G05: dia, half width (a strip between the pocket ribs: no web under 0.5), corner R
        # light slits and diffuser [brief 10.14 item 1]; LED positions from pcb/head_board/reports/board_dump.json (D1-D18, r 36.1)
        slit=(1.2, 5.0, 36.33),      # width, length along the circle, centre radius (outer edge r 36.93 = the screw heads' outer edge)
        slit_deg=tuple(c + d for c in (180.0, 270.0, 0.0) for d in (-30.0, -18.0, -6.0, 6.0, 18.0, 30.0)),   # regular 12 deg rhythm (LED D14 sits at 249: 1.9 mm from its slit's centre, still under it)
        slit_web=1.0,                # nylon left over the diffuser pockets (MJF wall rule), z 53.6-54.6
        arc_pocket=((34.0, 38.0), 36.5, 53.6),   # pocket in the cap's underside per LED group: r, half angle, ceiling z (outer wall 0.5 inside the skirt: 1.0 of nylon over it under the R2 top round)
        arc=((34.45, 37.95), 36.1, (52.70, 53.55), 53.10),   # light arc M-G06: r (3.5 wide, drawn 0.05 off the pocket's outer wall), half angle, z (0.85 thick), LED window ceiling z (0.45 left)
        arc_windows=((6.0, 2.8), (19.5, 4.7), (30.0, 2.8)),   # LED windows: centre angle (+-), length along the circle; 2.0 radial about r 36.1
        arc_foot=(34.6, 2.0, 2.0, 52.0),   # feet at both ends: centre angle (+-), size, bottom z (0.1 above the board top): the arc cannot drop onto the LEDs
        arc_crush=(0.65, 3),         # crush ribs on the pocket's inner wall: proud, count (class R): pocket 4.0 wide, arc 3.5: 0.15 squeeze against the outer wall holds the arc in the cap before it goes on
        # USB-C port and cover [brief 10.14 item 2]; socket J4 USB4105-GF-A from the board dump: x +-4.47, z 47.5-50.9, mouth y 37.95
        usb=dict(w=13.4, h=7.5, zc=49.25, R_out=0.5, plug=(12.35, 6.5), seat_y=37.95,
                 cheek_x=(4.85, 5.85), cheek_y0=29.0, cheek_z1=50.5, web_z1=50.85, notch_z=45.0,
                 face_plate=((36.55, 37.55), (6.75, 45.4, 50.85), (4.77, 47.29), (2.3, 45.3, 46.25)),   # [audit L-3] y from, y to (flat), (half width, z from, z to), socket window (half width, z from), strap slot (half width, z, z)
                 strap=(4.0, 0.45, 11.0), bar=(16.0, 2.0, 1.2), nail=(6.0, 1.0, 0.8), fit=0.10),   # strap 0.45 (it lies under a plug of the largest overmould in the opening: 0.5 of room), bar 1.2
        # drum top M-T01 [brief 10.14 item 3]
        collar_r=35.2,               # [CAD] collar outer radius (35.0 in arch 3.5): 1.2 of wall outside each nut slot
        collar_t=1.2,                # [CAD] collar ring thickness on the grip sides (underside z 35.8): finger room
        lobe=(31.8, 20.5, 27.5, 3.6),   # two lobes over the nut pairs (front and back): bottom z, flat to |x|, blended out by |x|, blend R
        lobe_edge_R=0.5,             # [audit L-10] collar and lobe lower edges (one chain all round)
        collar_root_R=1.0,           # [CAD] round where the collar's underside meets the neck (one chain: ring, blends, lobes)
        seam_lip_R=0.3,              # [audit L-10] both exhaust seam lips (M-FW01 r 61.5 z 18.45, M-T01 r 61.47 z 22.98): R0.3, MJF prints about that anyway
        foot_R=2.0,                  # [audit G-26] round at the neck's foot (R5 in the definition, neck_fillet): finger room 8 high to r 28.4 (11.6 deep of the 12)
        nut_slot=(5.8, 33.0, 35.7, 0.3),   # collar nut slot: width across flats (5.5 + 0.3), z from, z to (nut 2.4 + 0.3), snap bump [fits class N]
        lock=dict(text="LOCK", h=3.2, stroke=0.8, w=2.4, gap=1.1, depth=0.45, r=46.0, deg=270.0, arrow_r=51.3, arrow_deg=(277.5, 262.5), head=(2.4, 2.2)),   # [audit L-5, G-3] engraved 0.45 (skin 1.05 left) with a 0.8 cutter (MJF: strokes and lands >= 0.8), single-line capitals 3.2 + 0.8 = 4.0 tall, 2.4 + 0.8 wide, 1.1 clear between letters; reads from the cook's side (-y) left to right, tops towards the head; the arrow under the word points clockwise (tail, tip angle), head length and width
        # other audit findings
        hat_post_hole=(4.2, 3.7),    # [audit G-7] M3 holes in the hat posts: flat-bottomed tap-drill depth, full thread (floor 0.9 to the flange underside)
        clamp_bore_r=14.2,           # [audit G-8] clamp ring bore (inner countersink land 0.8; the outer land 0.3 stays, stated on the drawing)
        snap=dict(leg_r=(39.2, 40.3), catch_r=38.25, z=(7.85, 8.45), w=4.0, chamfer=0.4),   # [audit G-6] inlet-sleeve snap hooks on the lower drum
        blade_start_r=30.4,          # [audit G-9] the blades' lower part starts with its own round nose 0.2 outside the lip's inner face (r 29.6): its tip clear of the lip's corner
        blade_embed=0.35,            # [audit G-9] blade foot embedded in the shroud (no crack at the shroud's edge round)
    ),

    # ======================================================================== densities (g/cm3) and screw family
    rho=dict(PA12=1.01, AL=2.70, PC=1.20, FR4=1.85, POM=1.41, PEEK=1.30, GLASS=2.50, SS=7.93, SIL=1.15, SIL_SPONGE=0.5,
             CARBON=0.37, MAG=7.5),   # [arch 2.3 for PA12, 6061, PC, FR-4; lid script for glass (528 g at 3.0); R2 for carbon (est.)]
)


# ============================================================================================ derived geometry
GL_CZ = -sqrt(P["gl_R"] ** 2 - P["ref_r"] ** 2)          # sphere centre z (-165.735) [lid 4]


def glass_top(r):
    """Outer surface of the glass, z at radius r [lid 4: z = -165.735 + sqrt(172^2 - r^2)]."""
    return GL_CZ + sqrt(P["gl_R"] ** 2 - r * r)


def glass_under(r, t=None):
    """Inner surface along the vertical (concentric sphere of radius 172 - t) [lid 4]."""
    t = P["gl_t"] if t is None else t
    return GL_CZ + sqrt((P["gl_R"] - t) ** 2 - r * r)


def skin_under(r):
    """Underside of the drum-top skin under the V4 crown [archS skin_under]: z 25.40 at r 26, 25.26 at r 40, 25.0 at r 59."""
    R_c = 57.5 ** 2 / (2 * P["crown"])
    return P["drum_top_z"] - r * r / (2 * R_c) - P["skin_t"]


def head_top():
    return P["head"]["z0"] + sum(t for _, t in P["stack"])


# ============================================================================================ budgets from params alone
def height_budget():
    """Layer by layer from the seat plane to the head top, nominal and worst case [arch 3.1; lidN height.*]."""
    lidN = load_lid_numbers()["NUM"]
    lid_worst = lidN["height.tallest_with_our_sheet_tolerances"] - P["design_height"]
    rows = [
        ("S1 pan silicone (solid 2.0)", P["s1_t"], P["seat_z"]),
        ("seat-ring web M-D02", P["web_t"], P["seat_z"] + P["s1_t"]),
        ("S2 glass seat gasket 1.6, squeezed", P["s2_sq"], P["web_top_z"]),
        ("glass: from its inner edge corner to the outer sphere at r 46 (3.0 mm glass, dia 281, C nominal)",
         -(P["web_top_z"] + P["s2_sq"]), P["web_top_z"] + P["s2_sq"]),
        ("drum: foot z 0.3 riding on the hub; top at the neck", P["drum_top_z"], 0.0),
        ("neck", P["neck"][2][1] - P["neck"][2][0], P["neck"][2][0]),
    ]
    z = P["head"]["z0"]
    for name, t in P["stack"]:
        rows.append((name, t, z))
        z += t
    worst = [
        ("lower lid: glass 4.2 thick, +2.0 tall, +1 wide, and its sheets [lidN]", round(lid_worst, 3)),
        ("hub: lug underside to the hub top, machined [arch 3.1]", 0.10),
        ("lower drum, printed: hook-foot top to the column face [arch 3.1]", 0.30),
        ("drum top with neck, printed: column face to collar top [arch 3.1]", 0.30),
        ("head base, printed: floor underside to the post tops [arch 3.1]", 0.30),
        ("head board 1.0 [arch 3.1]", 0.10),
        ("head cap with its bosses, printed MJF PA12 (brief 10.14 item 1): boss face to top face 2.70 [R1 6.1: +-0.3; arch 3.1 had a machined ring, +0.05]", 0.30),
    ]
    nominal = z - P["seat_z"]
    w = nominal + sum(v for _, v in worst)
    rss = sqrt(sum(v * v for _, v in worst[1:]) + (lid_worst / 3.0) ** 2 * 0 + 0.0)
    design_glass = nominal + 3.5 + sum(v for _, v in worst[1:])
    return dict(rows=rows, worst=worst, nominal=nominal, worst_total=w, design_glass_worst=design_glass,
                margin_limit=P["limit_height"] - w, margin_target=P["target_height"] - nominal, upper_rss=rss,
                cap_top=P["cap"][2][1] - P["seat_z"])


MASS_LOWER = None   # filled from the lid numbers file (its mass table, 3.0 mm glass)
MASS_UPPER = [      # [arch 7.4] g, estimates from sizes; the CAD replaces each with volume x density once modelled
    ("M-FW01", "lower drum", 27.3), ("M-F01", "inlet guard", 7.7), ("M-F02", "inlet sleeve with its sponge ring", 1.6),
    ("M-T01", "drum top with neck and collar", 27.8), ("M-T02", "hat", 11.1), ("BP-50", "motor with leads (Flash 2004)", 16.6),
    ("M-FW03", "hub cup", 5.0), ("M-FW05", "wheel clamp ring", 1.3), ("M-FW02", "wheel", 9.6),
    ("M-E02", "fan board with parts, thermal pad", 11.1), ("cables", "six-wire cable 100 mm and two supply wires 140 mm (est.)", 3.0),
    ("M-G01", "head shell", 15.2), ("M-G02", "top ring (1.5 thick)", 5.9), ("M-G03", "button cap", 2.1),
    ("M-G05", "spreader plate, aerogel disc, silicone ring", 7.6), ("M-E01", "head board with parts", 14.0),
    ("BP-52", "pack Jauch LP103450JH (the one pack, brief 10.12)", 35.0), ("hardware", "screws, nuts, spacers, sleeves, washers", 17.7),
    ("consumables", "tapes, sealant", 2.0),
]


def mass_budget():
    lidN = load_lid_numbers()["NUM"]
    lower = [(pn, name, g) for pn, name, g in lidN["mass.table"]]
    glass = lidN["glass.mass_t3.0"]
    lower = [("M-D01", "glass dome 3.0 mm", glass)] + lower
    tl = sum(g for _, _, g in lower)
    tu = sum(g for _, _, g in MASS_UPPER)
    return dict(lower=lower, upper=MASS_UPPER, lower_total=tl, upper_total=tu, total=tl + tu,
                total_t4=tu + lidN["mass.lower_lid_t4.0"], lower_t4=lidN["mass.lower_lid_t4.0"])


# ============================================================================================ source checks
def load_lid_numbers():
    return json.load(open(os.path.join(DOCS, "P1_r2_lid_numbers.json")))


def load_arch_P():
    sys.path.insert(0, DOCS)
    argv, sys.argv = sys.argv, ["P1_r2_checks"]
    try:
        import P1_r2_checks as C  # noqa: E402  (import is cheap: its checks run only from its main)
    finally:
        sys.argv = argv
    return C.P


# Values that brief 10.12 changes on purpose (the source files keep their text): label -> new value and reason
SUPERSEDED = {
    "pocket (arch)": "pack pocket 55.0 x 35.5 for the one pack, the Jauch LP103450JH (54 x 34.5 listed), class K [brief 10.12 item 4]",
    "pack_gate_t (arch)": "no measuring gate (no calipers); the Jauch pack is drawn at its listed 10.5 [brief 10.12 item 5]",
}

CONFLICTS = []   # (item, lower lid says, upper lid says, value taken, why) found by check_sources(); also in INTERFACES.md

# ---- round r4 (brief 10.15 to 10.22): one parameter file per work package (cartridge = params_r4_lid, rim, joint, head), so that engineers working at the same time never edit
# the same file. Each file gives KEY (its block in P, e.g. P["r4_lid"]), R4 (the new values), OVERRIDE (r3 keys of P whose
# value changes in r4) and SUPERSEDED (labels of check_sources() that r4 changes on purpose, with the reason). Values that
# are computed from P at import time ABOVE this line (module constants such as GL_CZ) do not follow an OVERRIDE: check.
import params_r4_head  # noqa: E402
import params_r4_joint  # noqa: E402
import params_r4_lid  # noqa: E402
import params_r4_rim  # noqa: E402

for _m in (params_r4_lid, params_r4_rim, params_r4_joint, params_r4_head):
    P.update(_m.OVERRIDE)
    P[_m.KEY] = _m.R4
    SUPERSEDED.update(_m.SUPERSEDED)


def _eq(a, b, tol=1e-6):
    if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)):
        return len(a) == len(b) and all(_eq(x, y, tol) for x, y in zip(a, b))
    try:
        return abs(float(a) - float(b)) <= tol
    except (TypeError, ValueError):
        return a == b


def check_sources(verbose=False):
    """Assert every value that one of the two numeric sources also holds. Returns the count of assertions."""
    L = load_lid_numbers()["P"]
    LN = load_lid_numbers()["NUM"]
    A = load_arch_P()
    n = 0

    def same(label, mine, other, tol=1e-6):
        nonlocal n
        n += 1
        if label in SUPERSEDED:          # changed on purpose by brief 10.12 (simplification); listed in SUPERSEDED with the reason
            return
        assert _eq(mine, other, tol), "params %s = %r but the source says %r" % (label, mine, other)

    # ---- lower lid against its numbers file
    for k_mine, k_lid in [("seat_z", "seat_z"), ("seat_r", "seat_r"), ("pan_band", "pan_band"), ("gl_R", "gl_R"), ("gl_t", "gl_t"),
                          ("gl_hole_d", "gl_hole_d"), ("gl_od", "gl_od"), ("gl_t_accept", "gl_t_accept"), ("s1_t", "s1_t"),
                          ("web_t", "web_t"), ("s2_t", "s2_t"), ("s2_sq", "s2_squeezed"), ("ring_r", "ring_r"), ("lip_w", "lip_w"),
                          ("lip_h", "lip_h"), ("wall_r", "wall_r"), ("boss_n", "boss_n"), ("boss_r", "boss_r"), ("boss_d", "boss_d"),
                          ("s2_r", "s2_r"), ("tube_od", "tube_od"), ("tube_id", "tube_id"), ("top_r", "top_r"), ("top_t", "top_t"),
                          ("hub_top_z", "hub_top_z"), ("hub_flange_r", "hub_flange_r"), ("hub_rim_t", "hub_skirt_t"),
                          ("sleeve_r_in", "sleeve_r_in"), ("sleeve_z_bot", "sleeve_z_bot"), ("notch_n", "notch_n"), ("notch", "notch"),
                          ("well_r", "well_r"), ("well_z_bot", "well_z_bot"), ("lug_angles", "lug_angles"), ("lug_w_deg", "lug_w_deg"),
                          ("lug_r", "lug_r"), ("lug_z", "lug_z"), ("bay_r", "bay_r"), ("bay_z", "bay_z"), ("cart_turn", "lslot_turn"),
                          ("cap_cone", "cap_cone"), ("chim_r", "chim_r"), ("chim_z", "chim_z"), ("magnet_r", "magnet_r"),
                          ("magnet_top_z", "magnet_top_z"), ("magnet_angles", "magnet_angles"), ("nozzle_gap", "nozzle_gap"),
                          ("nozzle_r", "nozzle_r"), ("ring_bore_d", "ring_bore_d"), ("frame_r", "frame_r"), ("frame_z", "frame_z"),
                          ("pack_r", "pack_r"), ("pack_z", "pack_z"), ("bk_t", "bk_t"), ("bk_r_in", "bk_r_in"), ("bk_top_z", "bk_top_z"),
                          ("bk_ledge", "bk_ledge"), ("bk_dish_under_z", "bk_dish_under_z"), ("bk_flange_top_z", "bk_flange_top_z"),
                          ("bk_slots", "bk_slots"), ("bk_slot_w", "bk_slot_w"), ("drum_r", "puck_r"), ("drum_z0", "drum_z0"),
                          ("deck_z0_outer", "deck_z0_outer"), ("guard_z", "guard_z"), ("hall_r", "hall_r"), ("hall_z_max", "hall_z")]:
        same("%s (lid %s)" % (k_mine, k_lid), P[k_mine], L[k_lid])
    same("design head top z", P["design_height"] + P["seat_z"], L["head_top_z"])
    same("csk", P["top_csk_d"], L["csk_d"][0])
    same("spring groove", (P["hub_spring_groove"][0],) + P["hub_spring_groove"][1:], (L["spring_r"],) + tuple(L["spring_groove"]))
    same("g1", (P["g1"][0], P["g1"][1], P["g1"][2]), (L["g1_t"], L["g1_sq"], L["g1_r"]))
    same("g2", (P["g2"][0], P["g2"][1], P["g2"][2]), (L["g2_t"], L["g2_sq"], L["g2_r"]))
    same("hub ribs", P["hub_rib"][:2], (L["rib_n"], L["rib_t"]))
    same("thread", (P["thread"]["major"], P["thread"]["pitch"]), (L["thread_major_d"], L["thread_pitch"]))
    same("relief groove", P["relief_groove"][0], L["relief_groove_d"])
    same("nut roof", P["nut_roof"][1] + P["nut_roof"][2], tuple(L["nut_roof"]))
    same("nut lip", P["nut_lip"], (L["nut_lip_r"], L["nut_lip_t"]))
    same("nut collar", (P["nut_collar"][1], -P["nut_collar"][2]), (L["collar_r_out"], L["collar_top_below_glass_top"]))
    same("nut posts", (P["nut_posts"][0], P["nut_posts"][1], P["nut_posts"][2]), (L["post_n"], L["post_d"], L["post_r"]))
    same("nut post tip", P["nut_posts"][4], LN["nut.post_tip_z"], 0.01)
    same("spokes", (tuple(P["nut_spokes"][0]), P["nut_spokes"][1], P["nut_spokes"][2], P["nut_spokes"][3]),
         (tuple(L["spoke_angles"]), L["spoke_w"], tuple(L["spoke_r"]), tuple(L["spoke_z"])))
    same("lumps", P["nut_lumps"], (L["lump_d"], L["lump_r"], tuple(L["lump_z"])))
    same("sight notches", P["nut_sight"], (tuple(L["sight_angles"]),) + tuple(L["sight_notch"]))
    bs = P["bay_slot"]
    same("bayonet slot", (bs["depth"], bs["floor"], bs["roof"], bs["dip"], tuple(bs["locked"])),
         (L["bay_slot_depth"], L["bay_slot_z"][0], L["bay_slot_z"][1], L["bay_dip"], tuple(L["lslot_angles"])))
    same("ears", (P["ears"][1], P["ears"][2][1] - P["ears"][2][0], P["ears"][3] - P["chim_r"][1], P["ears"][2][0]),
         (L["ear"][0], L["ear"][1], L["ear"][2], L["ear_under_z"]))
    same("magnet", P["magnet"], (L["magnet_d"], L["magnet_t"]))
    same("magnet boss", (P["mag_boss"][1], P["mag_boss"][2]) + P["mag_boss"][3], tuple(L["boss_mag"]))
    same("magnet pocket", P["mag_pocket"][:2], tuple(L["pocket_mag"]))
    same("land", P["land_d"] / 2, L["ring_land_r"])
    same("relief", P["land_relief"][1], tuple(L["relief_z"]))
    same("flat", P["cap_flat"][0], L["flat_z"])
    same("ledge", P["cap_ledge"], (L["ledge_z"], tuple(L["ledge_r"])))
    same("skirt", (P["skirt"][1] / 2, P["skirt"][0] / 2, P["skirt"][2]), (tuple(L["skirt_r"]) + (L["skirt_z_bot"],)))
    same("cord groove", (P["cord_groove"][1], P["cord_groove"][2]), (L["cord_groove_bottom_d"], L["cord_z"]))
    same("cap keys", (P["cap_keys"][2], P["cap_keys"][3]), (L["key_r_out"], tuple(L["key_z"])))
    same("ring ribs", (P["ring_ribs"][0], P["ring_ribs"][1], P["ring_ribs"][3][0]), (L["rib_n_noz"], L["rib_w"], L["rib_r0"]))
    same("ring bead", (P["ring_bead_d"]["acetal"], P["ring_bead_d"]["peek"]), (L["bead_in_d"]["acetal"], L["bead_in_d"]["peek"]))
    same("ring bottom", P["ring_profile"][-1][1], L["ring_bottom_z"])
    same("ring inner r", P["ring_profile"][0][0], L["ring_r_in"])
    same("pads", (P["s4_pads"][0], P["s4_pads"][1], P["s4_pads"][2]), (L["pad_n"], L["pad_len"], L["pad_r"]))
    same("frame flange", (P["frame_flange"][0][1], P["frame_flange"][1][1] - P["frame_flange"][1][0]), (L["frame_flange_r"], L["frame_flange_t"]))
    same("band groove", P["frame_band_groove"][1], L["band_groove"])
    same("comb", P["comb"][0], L["comb_w"])
    same("pleats", P["pleat"], (L["pleat_n"], L["pleat_pitch"], L["media_t"]))
    same("carbon", P["honey"], (L["honey_r"],) + tuple(L["honey_z"]))
    same("basket bead", (P["bk_bead"][0], P["bk_bead"][1], P["bk_bead"][2], P["bk_bead"][3], P["bk_bead"][4]),
         tuple(L["bk_bead"]) + tuple(L["bk_bead_arcs"]))
    same("web top", P["web_top_z"], LN["rim.z_web_top"])
    same("wall top", P["wall_top_z"], LN["rim.z_roof"], 0.005)
    same("glass sphere at r 46", glass_top(P["ref_r"]), 0.0)
    same("ring travel", P["ring_travel"], (LN["ring.travel_up_locked"], LN["ring.travel_down_locked"]))
    # ---- upper lid against the architecture's check script
    for k_mine, v_arch in [("hub_top_z", A["hub_top_z"]), ("lug_z", A["lug_z"]), ("lug_r", A["lug_r"]), ("lug_angles", A["lug_angles"]),
                           ("lug_w_deg", A["lug_w_deg"]), ("magnet_r", A["magnet_r"]), ("magnet_top_z", A["magnet_top_z"]),
                           ("magnet_angles", A["magnet_angles"]), ("hall_r", A["hall_r"]), ("hall_z", A["hall_z"]),
                           ("well_r", A["well_r"]), ("carbon_top_z", A["carbon_top_z"]), ("seat_z", A["seat_z"]), ("gl_R", A["glass_R"]),
                           ("ref_r", A["glass_hole_r"]), ("drum_r", A["drum_r"]), ("drum_z0", A["drum_z0"]), ("drum_top_z", A["drum_top_z"]),
                           ("crown", A["crown"]), ("edge_R", A["edge_R"]), ("skin_t", A["skin_t"]), ("skirt_r_in", A["skirt_r_in"]),
                           ("skirt_chamfer", A["skirt_chamfer"]), ("deck_z0_outer", A["deck_z0_outer"]), ("guard_z", A["guard_z"]),
                           ("guard_recess_r", A["guard_recess_r"]), ("seam_deg", A["seam_deg"]), ("seam_len", A["seam_len"]),
                           ("seam_floor_r", A["seam_floor_r"]), ("seam_face_z", A["seam_face_z"]), ("seam_lip_t", A["seam_lip_t"]),
                           ("seal_r", A["seal_r"]), ("seal_sheets", A["seal_sheets"]), ("z_bell", A["z_bell"]),
                           ("motor_H", A["motor_H"]), ("nose_min", A["nose_min"]), ("tip_min", A["tip_min"]),
                           ("neck_fillet", A["neck_fillet"]), ("pocket", A["pocket"] + (44.5,)), ("pack_gate_t", 10.34)]:
        same("%s (arch)" % k_mine, P[k_mine], v_arch)
    same("chimney top (arch)", P["chim_z"][1], A["chimney_top_z"])
    same("chimney r (arch)", P["chim_r"][1], A["chimney_r_out"])
    same("guard dia (arch)", P["guard_d"] / 2, A["guard_r"])
    same("guard fine holes (arch)", P["guard_fine"], A["guard_holes"][0])
    same("guard coarse holes (arch)", P["guard_coarse"], A["guard_holes"][1][2:])
    same("bellmouth (arch)", P["bm"], (A["bm_throat_r"], A["bm_top"], A["bm_lip_R"], A["bm_wall"]))
    same("sleeve flange (arch)", P["sleeve_flange"][0] + P["sleeve_flange"][1], A["slv_flange"])
    same("sleeve tube (arch)", P["sleeve_tube"][0] + P["sleeve_tube"][1], A["slv_tube"])
    h = P["hooks"]
    same("hooks (arch)", (h["foot_z"], h["tooth_r"], h["deg"]), (A["hook_foot_z"], A["hook_tooth_r"], A["hook_deg"]))
    same("seat ribs (arch)", (P["seat_ribs"][0], P["seat_ribs"][2], P["seat_ribs"][3]), (A["seat_rib_angles"], A["seat_rib_r"], A["seat_rib_z"]))
    c = P["cols"]
    same("columns (arch)", (c["n"], c["r"], c["d"] if "d" in c else c["stub_d"], c["angles"], c["split_z"], c["head"][:2], c["sleeve"]),
         (A["col_n"], A["col_r"], A["col_d"], A["col_angles"], A["col_split_z"], A["col_head"], A["col_sleeve"]))
    same("service channel (arch)", (P["svc"]["r"], P["svc"]["w"], P["svc"]["d"]), A["svc_col"])
    e = P["e03"]
    same("Hall board (arch)", (e["r"], e["w"], e["t"], e["top_z"], e["hall_x"], e["j1"], e["j2"]),
         (A["e03_r"], A["e03_w"], A["e03_t"], A["e03_top_z"], A["e03_chip_x"], A["e03_j1"], A["e03_j2"]))
    same("deck plug hole (arch)", P["deck_plug_hole"], A["e03_hole"])
    same("probe board (arch)", (P["e04"]["L"], P["e04"]["W"], P["e04"]["body"], P["e04"]["neck"][1]), A["e04"])
    same("intake probe (arch)", P["e04_in"][:4], A["e04_in"])
    same("neck cable hole (arch)", P["neck_cable_hole"][:2], A["mouse"])
    same("pilasters (arch)", (P["pilasters"][0], P["pilasters"][1], P["pilasters"][2], P["pilasters"][3], P["pilasters"][4]),
         (A["pil_angles"], A["pil_deg"], A["pil_r"], A["pil_z"], A["pad_t"]))
    same("hat (arch)", (P["hat_flange"][0], P["hat_flange"][1], P["hat_boss"][0], P["hat_boss"][1], P["hat_pocket_r"]),
         (A["hat_flange_r"], A["hat_flange_z"], A["hat_boss_r"], A["hat_top_z"], A["hat_pocket_r"]))
    same("hat posts (arch)", (P["hat_posts"][0], P["hat_posts"][2], P["hat_posts"][1], P["hat_posts"][3]),
         (A["post_n"], A["post_r"], A["post_d"], A["post_angles"]))
    cu = P["cup"]
    same("hub cup (arch)", (cu["floor"][1] - cu["floor"][0], cu["r_in"], cu["r_out"], cu["flange"][1], cu["flange"][0][1], cu["pcd"]),
         (A["cup_floor"], A["cup_r_in"], A["cup_r_out"], A["cup_flange_z"], A["cup_flange_r"], A["cup_pcd"]))
    w = P["wheel"]
    same("wheel (arch)", (w["r"], w["le_r"], w["blades"], w["beta"], w["blade_t"], w["back_z"], w["tip_shroud_z"], w["lip_r"][0], w["lip_z"][0],
                          w["hub_ring"][0], w["hub_ring"][1], w["bal_rib"][0], w["bal_rib"][1][1] - w["bal_rib"][1][0]),
         (A["imp_r"], A["imp_le_r"], A["imp_blades"], A["imp_beta"], A["imp_blade_t"], A["imp_back_z"], A["imp_shroud_tip_z"], A["imp_lip_r"],
          A["imp_lip_z"], A["hub_ring_r"], A["hub_ring_z"], A["bal_ring_r"], A["bal_ring_h"]))
    same("clamp ring z (arch)", P["clamp_ring"][1], A["clamp_ring_z"])
    same("neck (arch)", (P["neck"][0], P["neck"][1], P["neck"][2]), (A["neck_r"], A["neck_bore_r"], A["neck_z"]))
    same("collar nuts (arch)", P["collar_nuts"][0], A["collar_nuts"])
    same("kidney cut x (arch)", P["kidney"]["x_cut"], A["kidney_x"])
    f = P["fb"]
    same("fan board (arch)", (f["d"] / 2, f["t"], f["top_max"], f["under_max"]), (A["fb_r"], A["fb_t"], A["fb_parts_top"], A["fb_parts_bot"]))
    same("fan board pad (arch)", P["fb_pad"][1], A["fb_pad"])
    hd = P["head"]
    same("head (arch)", (hd["r"], hd["z0"], hd["r"] - hd["wall_r"][0]), (A["head_r"], A["head_z0"], A["head_wall"]))
    same("head stack (arch)", tuple(t for _, t in P["stack"]), tuple(t for _, t in A["stack"]))
    same("head top (arch)", head_top(), A["head_top_z"])
    same("pack (arch)", (62.0, 40.5, 10.0), A["pack"])
    same("head board (arch)", (P["hb"]["d"] / 2, P["hb"]["t"]), (A["hb_r"], A["hb_t"]))
    same("head posts (arch)", (P["head_posts"][0], P["head_posts"][1], P["head_posts"][3]), (A["hb_posts"], A["hb_post_d"], A["hb_hole_d"]))
    same("button cap r (arch)", P["cap"][0] / 2, A["btn_r"])
    same("cap tabs (arch)", (P["cap"][3][1], P["cap"][3][2], P["cap"][3][3]), (A["cap_tab_angles"], A["cap_tab_r"][1], A["cap_tab_free"]))
    same("ring (arch)", (P["ring"][0], P["ring"][1]), (A["ring_r"], A["ring_t"]))
    same("ring bosses (arch)", P["ring"][4][1], A["ring_boss_h"])
    same("switch (arch)", P["switch"][1], A["switch_h"])
    same("LEDs (arch)", (P["led"][0], P["led"][2]), (A["led_r"], A["led_angles"]))
    same("limits (arch)", (P["limit_height"], P["target_height"]), (A["limit_mm"], A["target_mm"]))
    # ---- the joint, both sides at once (brief 10.8 item 2)
    same("joint: magnet top face, lid vs arch", L["magnet_top_z"], A["magnet_top_z"])
    same("joint: well rim, lid vs arch", L["well_r"], A["well_r"])
    same("joint: chimney top, lid vs arch", L["chim_z"][1], A["chimney_top_z"])
    same("joint: hub top, lid vs arch", L["hub_top_z"], A["hub_top_z"])
    same("joint: drum foot, lid vs arch", L["drum_z0"], A["drum_z0"])
    same("joint: lugs, lid vs arch", (L["lug_r"], L["lug_z"], L["lug_angles"]), (A["lug_r"], A["lug_z"], A["lug_angles"]))
    same("joint: head top, lid vs arch", L["head_top_z"], A["head_top_z"])
    same("joint: guard z, lid vs arch", L["guard_z"], A["guard_z"])
    same("joint: lower-lid height tolerance, lid vs arch", LN["height.tallest_with_our_sheet_tolerances"] - 127.6, 4.226, 0.001)
    assert P["hall_z"] <= P["hall_z_max"], "Hall element above the brief's z 11.5"
    assert P["guard_fine"][2] <= 2.5, "guard holes over the magnets must be 2.5 or smaller"
    assert P["guard_z"][0] >= 9.5
    n += 3
    if verbose:
        print("params: %d values checked against the lid numbers file and the architecture's check script: all agree" % n)
    return n


# ============================================================================================ table for the engineers
def params_markdown():
    src = open(os.path.abspath(__file__)).read()
    rows = []
    for m in re.finditer(r"^\s{4}(\w+)=(.*?),?\s+#\s*(.*)$", src, re.M):
        k, v, c = m.group(1), m.group(2).strip(), m.group(3).strip()
        if k in P:
            rows.append("| `%s` | `%s` | %s |" % (k, v[:90].replace("|", "/"), c.replace("|", "/")))
    return ("# P1 parameters (generated by `python3 params.py --md`; do not edit)\n\nFrame: z = 0 at the glass's outer sphere at r 46; "
            "seat plane z -73.0; mm, degrees counter-clockwise from +x seen from above.\n\n| key | value | source |\n|---|---|---|\n" + "\n".join(rows) + "\n")


if __name__ == "__main__":
    check_sources(verbose=True)
    hb = height_budget()
    print("height: nominal %.2f, worst %.3f (limit %.1f, margin %.3f), with 3.0-3.2 glass %.2f; button cap %.2f" % (
        hb["nominal"], hb["worst_total"], P["limit_height"], hb["margin_limit"], hb["design_glass_worst"], hb["cap_top"]))
    mb = mass_budget()
    print("mass: lower %.0f g, upper %.0f g, total %.0f g (4.0 mm glass %.0f g)" % (mb["lower_total"], mb["upper_total"], mb["total"], mb["total_t4"]))
    if "--md" in sys.argv:
        open(os.path.join(HERE, "PARAMS_P1.md"), "w").write(params_markdown())
        print("wrote PARAMS_P1.md")
