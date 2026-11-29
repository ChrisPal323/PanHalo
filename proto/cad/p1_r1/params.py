"""PanHalo P1 - every dimension of the prototype, in one place.

CAD frame (architecture section 3): r from the lid's axis, z up, mm; z = 0 at the dome's OUTER surface
at r 46 (the CAD V4 hole edge). Angles from +x, counter-clockwise seen from above; +x = pan handle side
in the context model, the seam faces 180 degrees, +y = back of the lid (USB-C).

Every entry carries its source:
  [arch x.y]   proto/docs/P1_architecture.md section x.y
  [rule 7.n] / [rule 8...]  lead rulings in proto/PROTO_BRIEF.md section 7 / 8 (they win over the architecture)
  [R1 n] / [R2 n] / [BP-nn]  research reports and bought_parts.csv rows
  [V4 key]     CAD V4 value of that key (cad/panhalo_v4.py PARAMS, cad/out_v4/checks.txt)
  [decided: ...]  chosen in this package, with the reason (DESIGN_NOTES.md has the working)
  UNCONFIRMED  not checked against a datasheet or a part in hand: listed in DESIGN_NOTES.md section 6

    python3 params.py            prints the derived numbers (heights, seam, rim, basket band)
    python3 params.py --md       writes PARAMS_P1.md (the table of every key)
"""
import math
import os
import re
import sys
from math import atan2, cos, degrees, pi, radians, sin, sqrt, tan

HERE = os.path.dirname(os.path.abspath(__file__))

PARAMS = dict(
    # ---------------------------------------------------------------- frame and modelling
    contact_gap=0.03,            # [V4 contact_gap] modelling gap between touching parts (no coincident faces)
    seat_plane_z=-73.0,          # [V4 seat1_z, rule 7.8] one seat plane for every pan 10 to 12.5 in: kept
    seat_r=(128.0, 139.0, 149.0, 158.0),   # [V4 seat_r] rim seat radii of the 10 / 11 / 12 / 12.5 in pans
    pan_contact_r=(125.0, 162.0),  # [arch 3.4] pans touch the silicone only between these radii
    head_top_target=163.0,       # [rule 8 height] grip-head top above the pan rim, mm, upper target

    # ---------------------------------------------------------------- dome M-D01 (machined clear PC)
    dome_R=172.0,                # [V4 glass_R] outer sphere radius
    dome_t=3.0,                  # [arch 2.3 M-D01, R1 row 1] wall, +-0.2 on the drawing
    dome_ref_r=46.0,             # [arch 3] radius at which the outer surface is at z = 0 (V4 hole edge)
    dome_hole_r=49.5,            # [arch 3.4, rule 8.5] hole dia 99.0 +0.2/0
    dome_flange_r_out=150.0,     # [arch 3.4] flat clamping flange, outer radius
    dome_flange_t=3.0,           # [arch 3.4] flange thickness
    dome_holes=(12, 10.0, 118.0),  # [arch M-D06, rule 8.9] fall-back air holes: count, dia, pitch radius (taped shut)
    dome_hole_angle0=15.0,       # [decided: off the section plane and off the 12 inner rim screws at 0/30/...]
    dome_edge_break=0.5,         # [R1 row 1] edges broken R0.5
    rho_pc=1.20,                 # [arch 2.3] g/cm3

    # ---------------------------------------------------------------- rim stack (rule 8 mass: 1.0 / 2.0 / 1.0)
    sil_t=2.0,                   # [rule 8] silicone ring thickness (2 mm sheet, BP-07 changed to the 2 mm sheet)
    sil_r=(114.0, 168.0),        # [decided: inner band narrowed to 7 mm round the r 117.5 screws; arch r 112-168] silicone ring
    sil_clamped_t=1.5,           # [decided: washer stack = hard stop, 25 % squeeze under the bands] silicone under the bands
    seat_ring_t=1.0,             # [rule 8] seat ring M-D02, 5052
    seat_ring_r=(114.0, 168.0),  # [decided: as the silicone] seat ring radii
    band_t=1.0,                  # [rule 8] clamp bands M-D03 / M-D04
    band_in_r=(114.0, 121.0),    # [decided: 7 mm wide, centred on the r 117.5 screws; 5.5 mm inside the 10 in pan's face r 126.5]
    band_out_r=(162.5, 168.0),   # [arch 2.3 M-D04] outer band
    clamp_t=1.0,                 # [rule 8] dome clamp ring M-D05, 5052
    clamp_r=(140.5, 168.0),      # [decided: inner edge 1.44 mm clear of the dome's outer surface at its underside] clamp ring
    gasket_t=1.6,                # [BP-08] dome gaskets, free thickness (1/16 in sheet)
    gasket_squeezed_t=1.25,      # [arch 3.4] assembled thickness each (spacer stack sets it; real squeeze shared with ring bending, DESIGN_NOTES 3)
    gasket_lo_r=(138.5, 150.5),  # [decided: covers the flange r 138.4-150] lower dome gasket
    gasket_up_r=(140.3, 150.5),  # [decided: 0.34 clear of the dome's outer surface at the flange top] upper dome gasket
    rim_screw_in=(12, 117.5, 8.0, 0.0),    # [arch 3.4; length decided: washer, band, stop, ring, nut + 1.6] inner circle: count, radius, M3 length, first angle
    rim_screw_out=(16, 165.5, 16.0, 11.25),  # [arch 3.4; length decided: 14.5 of stack + 1.5 past the nylock] outer circle: count, radius, M3 length, first angle
    rim_spacer=(6.0, 5.0),       # [BP-29, arch 3.4] round spacer OD, length (outer circle, seat ring to clamp ring)
    rim_washer_stack=3,          # [decided] ISO 7089 washers (0.5 each) in a dia 8 hole of the silicone at every screw: hard stop
    sil_hole_d=8.0,              # [decided] holes punched in the silicone for the washer stacks (8 mm punch)
    rho_al5052=2.68,             # [arch 2.3]
    rho_silicone=1.20,           # [BP-07 class, est.] silicone sheet density

    # ---------------------------------------------------------------- hub M-H01 and clamp nut M-H02 (lid group; values the interfaces need)
    hub_top_z=3.7,               # [V4 hub_top_z, arch 3.1] make-up channel floor
    hub_flange_r=54.0,           # [V4 hub_flange_r]
    hub_step_r=50.0,             # [V4 hub_step_r]
    hub_skirt_t=1.6,             # [V4 hub_skirt_t]
    hub_g_t=1.6,                 # [arch 3.5] G1 / G2 gasket free thickness (BP-08)
    hub_g_squeezed_t=1.25,       # [arch 2.2 class G, est.] assembled
    sleeve_r=(42.0, 44.75),      # [V4 sleeve_r_in / _out] sleeve inner / outer radius
    sleeve_z_bot=-7.0,           # [V4 sleeve_z_bot] sleeve end = slot inlet roof
    well_r=(35.2, 36.5, 37.7),   # [V4 well_r_in, well_r_out; arch 3.5 thickened to 37.7 at the slots] well bore / wall / slot wall
    well_z=(-12.0, -6.0),        # [V4 well_z_bot, well_z_low]
    hub_rib=(6, 1.2),            # [V4 hub_rib_n, hub_rib_t] ribs across the make-up annulus
    lug_angles=(90.0, 205.0, 330.0),  # [V4 lug_angles] bayonet lugs for the drum (one orientation)
    lug_w_deg=20.0,              # [V4 lug_w_deg]
    lug_r=(47.5, 55.5),          # [V4 lug_r]
    lug_z=(3.0, 4.2),            # [V4 lug_z]
    drum_turn_deg=30.0,          # [V4] drum unlocks by turning +30 deg then lifting
    hub_height_limit_under_hooks=0.8,  # [decided: hook feet 1.4 - class M 0.6] no hub part above this between r 51.4-58.1
    lslot_angles=(45.0, 165.0, 285.0),  # [V4 lslot_angles] cartridge ears when locked
    lslot_turn_deg=20.0,         # [V4] cartridge turn
    lslot_depth=1.5,             # [arch 3.5, R1 row 5] L-slot depth (V4 1.0)
    thread=(3.0, 1.2, 0.35),     # [arch 2.2 class T, R1 6.1] nut thread: pitch, depth, radial clearance
    nut_collar_r=(43.9, 49.0),   # [arch 3.5] nut collar: thread minor radius, outside (fills the dome hole)
    post=(6, 3.0, 58.0, 30.0, 0.7),  # [V4 post_*, arch 3.5] nut posts: count, dia, radius, first angle, clearance to the cap
    rho_mjf=1.01,                # [arch 2.3] MJF PA12 g/cm3

    # ---------------------------------------------------------------- cartridge (lid group; V4 + architecture 3.5)
    cap_t=1.5,                   # [R1 6.3, arch 3.5] POM cap walls (V4 1.2)
    nozzle=(76.0, 2.0, 12, 1.5, 72.5),  # [V4 nozzle_*, arch 3.5] lip radius, gap, ribs, rib width (V4 1.0), rib inner end
    cap_cone=((42.0, -13.5), (74.0, -17.9)),  # [V4 cap_cone] slot floor
    cap_skirt_r=(70.5, 73.2),    # [arch 3.5] skirt thickened inward
    cap_skirt_z_bot=-21.0,       # [V4 cap_skirt_z_bot]
    snap_finger=(3, 12.0, 1.5, 0.5),  # [arch 3.5, rule 8.8] cap snap fingers: count, length, thickness, interference (POM)
    oring_cord_d=3.18,           # [BP-09] 1/8 in silicone cord on the cap skirt
    chimney_r=(33.5, 35.0),      # [arch 3.5] chimney wall
    chimney_top_z=8.25,          # [V4 chimney_z] tube top
    chimney_boss_top_z=8.85,     # [arch 3.5] magnet bosses' top
    chimney_boss_r_in=31.5,      # [arch 3.5]
    honey=(33.0, -13.75, 6.25),  # [rule 7.3, arch 3.5] carbon plug radius, bottom z, top z (66 x 20)
    pack_r=69.0,                 # [V4 pack_r] pleat field dia 138
    pack_z=(-31.0, -21.0),       # [V4 pack_z] pleat pack bottom / top (10 mm)
    pleat_pitch=3.0,             # [rule 8.6] 46 pleats
    pleat_media_t=0.45,          # [arch 4.2, est.] media thickness used in the area estimate
    frame_r=(72.0, 73.0),        # [V4 frame_r] frame wall; its lower edge seals on the basket ledge (G10)
    frame_flange_t=1.2,          # [arch 3.5]
    magnet=(3.18, 1.59),         # [BP-11 changed, arch 2.5] N42SH disc dia, thickness
    magnet_r=33.25,              # [arch 5.7] magnet centre radius
    magnet_top_z=7.9,            # [decided: pocket 6.30-7.89 under the boss roof] magnet top face
    magnet_angles=(270.0, 30.0, 150.0),  # [decided: under the sensor tab at 270 deg in the locked state]

    # ---------------------------------------------------------------- basket M-K01 (rule 8 mass: machined 6061, wall 1.0-1.2)
    bk_t=1.0,                    # [rule 8] wall
    bk_r_in=73.65,               # [V4 basket_r - basket_wall] drum inside radius kept (inside shape as V4)
    bk_top_z=-19.7,              # [V4 -19.4 lowered 0.3: the cap's wall is 1.5 (V4 1.2), keep V4's 0.3 under it] rim top
    bk_flange_top_z=-35.65,      # [V4 flange_z_bot + wall] flange top at r 50 kept; the flange grows DOWN (food side)
    bk_flange_slope=1.0,         # [V4 flange_slope] falls 1.0 outward r 50 -> 74
    bk_dish_under_z=-43.0,       # [V4 dish_z_bot, rule 7.2] dish underside kept: 30.0 mm food room
    bk_cone_outer=((41.0, -43.0), (50.0, -36.0)),  # [V4 step_r, dish_z_bot, flange_z_bot] food-side cone line kept; wall grows inward
    bk_ledge=(71.0, -31.05),     # [V4 ledge_r_in, ledge_z] ledge inner radius and top (G10 land 2.0)
    bk_ledge_style='lip',        # [decided: 1.0 lip with an undercut (turned), 13 g lighter than 'solid' (3-axis from above)]
    bk_slot_w=1.5,               # [rule 8] radial slots, cutter dia 1.5, axis vertical (milled from above)
    bk_slot_web_min=0.8,         # [R1 6.3: machined metal wall >= 0.8] web between slots at their inner end
    bk_slot_clear_dish=1.0,      # [V4 step_row_clear rule] lowest slot edge >= 1.0 above the dish floor (vertical, inner surface)
    bk_slot_clear_bend=0.9,      # [V4 step_top_margin rule] highest slot edge >= 0.9 below the cone/flange corner (along the cone)
    bk_slot_angle0=1.0,          # [decided: no slot on the section plane]
    bk_open_target=12.7,         # [rule 8] cone open area, cm2 (V4 12.67)
    bk_bead=(0.4, 1.2, 2.6),     # [decided: detent for the O-ring of the cap skirt, DESIGN_NOTES 2.4] internal bead: radial height, axial length, top below the rim top
    bk_keys=(30.0, 150.0, 270.0),  # [V4 basket_keys] notches for the cap's key ribs
    bk_key_notch=(1.3, 1.2),     # [V4 cap_key + key_clear] notch width, depth from the rim top
    mesh_t=0.6,                  # [V4 mesh_t] two layers of 40 mesh (BP-28)
    mesh_retainer=(0.5, 3.0),    # [arch M-K02] split ring 304: thickness, radial width
    rho_al6061=2.70,             # [arch 2.3]

    # ---------------------------------------------------------------- Module B lower drum M-FB01 (rule 8 height: no plenum)
    puck_r=61.5,                 # [V4 puck_r] drum outer radius (dia 123)
    drum_wall=1.5,               # [V4 skirt_r_in] wall: inner radius 60.0
    drum_z0=0.14,                # [decided: V4 shadow-gap area 18.93 cm2 with the frit-less PC dome (V4 0.30 over a 0.16 frit)]
    skirt_chamfer=(61.0, 2.14),  # [V4 skirt_chamfer -0.16] inner chamfer of the foot
    deck_z0_outer=10.2,          # [V4 deck_z0_outer] deck underside outboard: 6.5 mm channel at r 42
    deck_step_r=38.5,            # [V4 deck_step_r]
    deck_top=11.7,               # [arch 3.2] deck top (1.5 mm MJF over the channel)
    deck_hole_r=30.5,            # [decided: blower inlet up to dia 48 offset up to 6 mm stays inside]
    guard=(36.95, 9.5, 10.0, 4.0, 4.8),  # [V4 guard_*] guard M-F01: radius, z bottom, z top, hole dia, hex pitch
    g3_r=(35.6, 37.4),           # [V4 g3_r; inner edge 0.6 clear of the chimney] fresh/clean seal ring on the drum
    hook=((52.0, 57.5), (1.4, 2.4), (56.0, 57.5), 6.0),  # [V4 hooks, class M 0.6 to the lugs] foot r, foot z, leg r, leg width deg
    hook_angle_offset=2.0,       # [V4 build_puck_hooks]
    # blower placement (BP-01; outline confirmed, the rest UNCONFIRMED - see bought/blower.py)
    blower_sponge=(3.2, 1.8),    # [decided: closed-cell silicone sponge, new bought part BP-42] free / compressed thickness
    blower_z0=13.5,              # [decided] bottom face = deck_top + compressed sponge
    blower_body=(75.7, 30.0, 0.5),  # [R2 1.5, BP-01] side, height, tolerance (est.)
    blower_outlet_side_deg=180.0,  # [decided: seam away from the pan handle] direction the outlet faces
    blower_side_clear=1.5,       # [arch 2.2 class K] clearance round the body, taken by pads
    sponge_seal_r=(31.5, 35.5),  # [decided] sponge ring round the inlet
    # diffuser and seam (rule 8: 120-180 deg, 30 deg up, sharp lower lip, net >= 13 cm2, rest closed)
    seam_arc=(120.0, 240.0),     # [decided: 120 deg; the far ends get about 71 % of the centre speed, studies/seam_study.py]
    seam_deg=30.0,               # [V4 reveal_deg, rule 8]
    seam_w=11.25,                # [decided: every section of the passage >= 13.0 cm2: entry r 55.2 13.0, net at the struts 13.4]
    seam_r_in=55.2,              # [decided: 1.0 clear of the blower corner r 54.24 incl. tolerance] passage inner end
    seam_top_z=41.0,             # [decided: cap band 4.0 under the drum-top edge at 45.0, as V4] seam upper edge on the face
    seam_lip_t=1.5,              # [V4 reveal_lip_t] lower lip wall normal to the passage, sharp edge
    seam_net_min=13.0,           # [rule 8] cm2
    struts=((158.0, 207.0), 1.5, (57.0, 59.5)),  # [decided: uneven (38/49/33 deg), MJF 1.5 wide, recessed 2.0] angles, width, radial extent
    diffuser_walls=(120.0, 240.0),  # [decided] side walls closing the diffuser (the rest of the drum is closed)
    diffuser_wall_t=1.5,         # [R1 6.1] MJF wall
    outlet_bottom_z=15.5,        # [decided: blower bottom 13.5 + 2.0 housing wall, UNCONFIRMED] lower edge of the blower outlet
    tstat_pos=(200.0, 51.6),     # [rule 8.16, decided: 1.5 mm clear of the worst-case blower] fire thermostat lying on the ramp in the gas: angle, r of its centre
    probe_pos=(180.0, 55.2),     # [arch 3.3, decided] exhaust probe bead at the seam entry: angle, r (mid passage height)
    grommet_pos=(240.0, 52.0, 25.0),  # [decided] wire grommet in the diffuser's side wall: angle, r, z
    tab_angle=270.0,             # [decided: all drum wires in the -y lobe] sensor tab M-E03 radial at this angle
    tab_r=(30.0, 54.0),          # [arch 5.2: 8 x 24 mm] tab inner / outer end radius
    tab_hall_r=33.25,            # [arch 5.7] Hall element radius (= magnet radius)
    tab_pocket=0.5,              # [decided] pocket in the deck top under the tab
    tab_hole_r=41.0,             # [decided] the tab's dia 3.2 hole takes a printed locating peg
    tab_low_zone_r=39.5,         # [decided] parts 0.6 tall or less inside this radius (under the blower)
    drum_top_screws=((0.0, 50.0), (60.0, 52.0), (113.0, 52.5), (247.0, 52.5), (300.0, 52.0)),  # [decided: in the dead lobes, 1.5 clear of the blower] angle, radius (M3 into captive nuts)

    # ---------------------------------------------------------------- drum top + neck M-T01 (one MJF part), plate M-T02
    top_edge_z=45.0,             # [decided: +18.0 over V4's 27.0, rule 8 "about 17 to 18"] drum-top edge (cap band top) at r 57.5
    edge_R=4.0,                  # [V4 edge_R] R4 top edge
    crown_z=47.0,                # [decided: 2.0 mm crawl space for the wires over the blower inside r 40] skin top inside r 40
    crown_r=40.0,                # [decided]
    skin_t=1.5,                  # [V4 shell_t, R1 6.1]
    cap_band_h=4.0,              # [V4] cap band above the seam
    plate=(29.0, 2.0, 43.5),     # [decided: plate on the blower's top face] radius, thickness, underside z
    plate_holes=((90.0, 210.0, 330.0), 21.0),  # [arch 5.2 r 21; angles decided] dia 3.4 with a 90-deg countersink dia 6.9 from below (ISO 10642 M3 x 10 up, nylock on top)
    plate_notch=(270.0, 10.0, 18.0),  # [decided] wire notch: angle, width, inner radius (to the rim)
    gap_pad_t=(0.5, 0.4),        # [BP-30] free / compressed
    neck_r=(26.0, 28.0),         # [rule 8.3 neck up to dia 56] neck bore / outside
    neck_top_z=60.0,             # [decided: power board parts 12.0 above its top face + 0.5] = head underside
    neck_lugs=((45.0, 135.0, 225.0, 315.0), 31.0, (56.0, 60.0)),  # [decided] head screws: angles, radius, z of the lugs
    corner_pads_r=(45.0, 52.0),  # [decided] drum-top pads bearing on the blower's top corners

    # ---------------------------------------------------------------- power board M-E02 (arch 5.2; INTERFACES B1-B3)
    pb_r=25.0,                   # [arch 5.2] dia 50 disc
    pb_t=1.6,                    # [arch 5.2] (1.44-1.76, JLCPCB +-10 %, recalled)
    pb_z0=45.9,                  # [decided] bottom face = plate top 45.5 + gap pad 0.4
    pb_holes=((90.0, 210.0, 330.0), 21.0, 3.2),  # [arch 5.2 r 21 dia 3.2; angles decided]
    pb_notch=(270.0, 10.0, 18.0),  # [decided, INTERFACES B2] angle, width, notch bottom radius
    pb_parts_h=12.0,             # [decided, INTERFACES B3] mated parts above the top face
    pb_envelope_r=25.5,          # [decided, INTERFACES B1]

    # ---------------------------------------------------------------- head M-G01..G04 and head board M-E01
    head_r=43.0,                 # [rule 8.3 head up to dia 86]
    head_wall=1.5,               # [arch 3.6] inside dia 83
    head_z0=60.0,                # [decided] head underside = neck top
    head_h=29.5,                 # [rule 8.3, arch 3.6] head height
    head_floor_t=1.5,            # [arch 3.6]
    head_wall_top_z=86.4,        # [decided] side wall top, 0.2 under the light ring's bottom face
    hb_r=41.0,                   # [arch 5.2] dia 82
    hb_flat_y=40.6,              # [head board job DESIGN.md] flat for the USB-C
    hb_t=1.6,                    # [arch 5.2]
    hb_z0=84.0,                  # [decided] bottom face = pack top 82.5 + 1.5 gap
    hb_holes=((60.0, 120.0, 240.0, 300.0), 37.0, 3.2),  # [head board job] mounting holes
    hb_top_parts_h=1.5,          # [head board job] top-side parts
    hb_led_r=39.5,               # [head board job]
    top_cap=(1.5, 22.6, 38.5),   # [arch 3.6] top cap thickness, inner radius (button opening), outer radius
    button=(22.0, 1.5, 0.6),     # [arch M-G03, R1 row 19] button cap radius, thickness, gap (class M)
    ring_chamfer=((43.0, 87.6), (41.1, 89.5)),  # [decided: PMMA section >= 1.5 inside 89.5; arch r 39-43] 45-deg chamfer ends (outer face r 43 from 86.6 to 87.6)
    ring_entry=(38.5, 43.0, 86.6),  # [decided] light-entry (bottom) face: r from, r to, z (0.2 over 0.8 mm LEDs)
    ring_dividers=((90.0, 210.0, 330.0), 4.0),  # [arch 3.6, head board job] angles, width deg
    pack=(20.0, 71.0, -39.0, 62.5),  # [rule 7.4, R2 2.2: 20 x 71] pack dia, length, x of its -x end, bottom z
    pack_bend=(32.0, 40.0, 10.0),  # [arch 3.6, R2 2.2] lead bend zone: x from, x to, |y| <
    foam_t=1.0,                  # [arch 3.6]
    usb=(8.94, 3.26, 7.35, 41.1),  # [BP-14 recalled; INTERFACES B7: mouth 0.16 inside the bore so the board drops straight in] width, height, depth, mouth y
    usb_open_clear=0.3,          # [R1 row 17] opening = socket + 0.3 per side
    usb_cbore=(13.0, 7.0, 1.0),  # [decided] counterbore round the opening on the outside for the plug's overmould: width, height, depth
    head_slot=((-10.0, 10.0), (13.0, 22.0)),  # [decided, INTERFACES B6] cable slot in the head floor: x, y

    # ---------------------------------------------------------------- masses of bought parts and estimates (g)
    m_blower=100.0,              # [R2 1.5: 80-100, class figure; worst case used] UNCONFIRMED
    m_pack=56.0,                 # [R2 2.2: cell 47.0 max + PCB, wire, shrink, est.]
    m_head_board=15.0,           # [arch 2.3 est.]
    m_power_board=12.0,          # [arch 2.3 est.]
    m_tab=1.0,                   # [arch 2.3 est.]
    m_carbon=24.0,               # [V4 26 g for 22 mm, scaled to 20 mm, est.]
    m_pleats=16.0,               # [V4 18 g at 55 pleats, scaled to 46, est.]
    m_potting=4.0,               # [V4 cart_potting 3.9]
    m_tstat=2.0,                 # [BP-12 est., with leads]
    m_probe=3.0,                 # [BP-04 est., bead + 1 m PTFE lead + plug, each]
    m_cable12=6.0,               # [BP-35 est.]
    m_wires_drum=6.0,            # [est.] blower leads in the drum, tab cable
    m_screw_misc=12.0,           # [est.] screws, nuts, washers outside the rim (drum, neck, head, plate, boards, cartridge)
    rho_pom=1.41, rho_pmma=1.19, rho_304=7.9, rho_sponge=0.5, rho_mesh=2.7, rho_gap_pad=2.5,  # [arch 2.3; sponge, mesh est.]
)

# ============================================================================================ derived numbers


class Dome:
    """Spherical shell of the dome. z_at(r, d): surface at normal offset d from the OUTER surface (d = -t: inner)."""

    def __init__(self, P):
        self.R, self.t = P["dome_R"], P["dome_t"]
        self.zc = -sqrt(self.R ** 2 - P["dome_ref_r"] ** 2)

    def z_at(self, r, d=0.0):
        return self.zc + sqrt((self.R + d) ** 2 - r * r)

    def r_at(self, z, d=0.0):
        return sqrt((self.R + d) ** 2 - (z - self.zc) ** 2)

    def top(self, r):
        return self.z_at(r, 0.0)

    def under(self, r):
        return self.z_at(r, -self.t)


def derive(P):
    """Every number that follows from the PARAMS. Returns a dict D (no CadQuery needed)."""
    D = {}
    G = D["dome"] = Dome(P)
    # ---- rim stack (assembled): from the seat plane up
    z = P["seat_plane_z"]
    D["sil_z"] = (z, z + P["sil_t"])                                # free silicone in the pan band
    D["seat_ring_z"] = (z + P["sil_t"], z + P["sil_t"] + P["seat_ring_t"])
    zs = D["seat_ring_z"][1]
    D["gasket_lo_z"] = (zs, zs + P["gasket_squeezed_t"])
    D["flange_z"] = (D["gasket_lo_z"][1], D["gasket_lo_z"][1] + P["dome_flange_t"])
    D["gasket_up_z"] = (D["flange_z"][1], D["flange_z"][1] + P["gasket_squeezed_t"])
    D["clamp_z"] = (D["gasket_up_z"][1], D["gasket_up_z"][1] + P["clamp_t"])
    D["spacer_stack"] = D["clamp_z"][0] - zs                        # spacer + one washer between the rings
    zb = D["seat_ring_z"][0] - P["sil_clamped_t"]                   # bands' top under the clamped silicone
    D["band_z"] = (zb - P["band_t"], zb)
    D["band_below_seat"] = P["seat_plane_z"] - D["band_z"][0]
    # ---- dome: where the shell turns into the flange
    D["dome_flange_r_in"] = G.r_at(D["flange_z"][0], -P["dome_t"])  # inner surface meets the flange underside
    D["dome_flange_r_top"] = G.r_at(D["flange_z"][1], 0.0)          # outer surface meets the flange top
    D["dome_hole_z"] = (G.under(P["dome_hole_r"]), G.top(P["dome_hole_r"]))
    D["clamp_clear"] = P["clamp_r"][0] - G.r_at(D["clamp_z"][0], 0.0)
    D["gasket_up_clear"] = P["gasket_up_r"][0] - D["dome_flange_r_top"]
    # ---- basket (inside shape of V4, wall bk_t)
    t = P["bk_t"]
    (ax, az), (bx, bz) = P["bk_cone_outer"]
    ang = atan2(bz - az, bx - ax)
    d = (cos(ang), sin(ang))
    n_in = (-sin(ang), cos(ang))
    Ai = (ax + t * n_in[0], az + t * n_in[1])                       # inner cone line through Ai, direction d
    z_floor = P["bk_dish_under_z"] + t
    s_floor = (z_floor - Ai[1]) / d[1]
    s_corner = (P["bk_flange_top_z"] - Ai[1]) / d[1]
    s_lo = (z_floor + P["bk_slot_clear_dish"] - Ai[1]) / d[1]
    s_hi = s_corner - P["bk_slot_clear_bend"]
    D["bk_cone"] = dict(ang=ang, d=d, n_in=n_in, Ai=Ai, s_floor=s_floor, s_corner=s_corner, s_lo=s_lo, s_hi=s_hi,
                        r_lo=Ai[0] + s_lo * d[0], r_hi=Ai[0] + s_hi * d[0], z_lo=Ai[1] + s_lo * d[1], z_hi=Ai[1] + s_hi * d[1],
                        band=s_hi - s_lo, r_corner=Ai[0] + s_corner * d[0], r_floor=Ai[0] + s_floor * d[0])
    D["bk_dish_floor_z"] = z_floor
    D["bk_flange_under_z"] = (P["bk_flange_top_z"] - t, P["bk_flange_top_z"] - t - P["bk_flange_slope"])
    D["bk_r_out"] = P["bk_r_in"] + t
    # outer cone line meets the flange underside at:
    zf = D["bk_flange_under_z"][0]
    D["bk_cone_outer_top"] = (ax + (zf - az) / tan(ang), zf)
    c = D["bk_cone"]
    w, web = P["bk_slot_w"], P["bk_slot_web_min"]
    r1 = c["r_lo"] + w / 2                                          # where the slots' straight sides begin (plan): narrowest web
    n = int(2 * pi * r1 / (w + web))
    L = c["band"]
    plan1 = (c["r_hi"] - c["r_lo"] - w) * w + pi * w * w / 4        # plan area of one slot (stadium cut by a vertical dia-w cutter)
    face = n * plan1 / cos(ang)                                     # mm2 on the cone's surface (V4 measured its holes this way)
    loss = n * w * t * tan(ang)                                     # a flow crossing the wall along its normal sees this much less
    D["bk_slots"] = dict(n=n, length=L, face_mm2=face, normal_mm2=face - loss, plan_mm2=n * plan1,
                         web_in=2 * pi * r1 / n - w, web_out=2 * pi * (c["r_hi"] - w / 2) / n - w)
    D["food_room_dish"] = P["bk_dish_under_z"] - P["seat_plane_z"]
    D["food_room_flange"] = (D["bk_flange_under_z"][0] - P["seat_plane_z"], D["bk_flange_under_z"][1] - P["seat_plane_z"])
    # ---- blower and drum
    s, h, tol = P["blower_body"]
    D["blower_z"] = (P["blower_z0"], P["blower_z0"] + h)
    D["blower_corner_r"] = (s + 2 * tol) / sqrt(2)
    D["drum_inner_r"] = P["puck_r"] - P["drum_wall"]
    D["corner_gap"] = D["drum_inner_r"] - D["blower_corner_r"]
    D["blower_side_r"] = s / 2 + tol + P["blower_side_clear"]       # lobe starts here at a side midpoint
    # ---- seam (Module B)
    k = tan(radians(P["seam_deg"]))
    face_h = P["seam_w"] / cos(radians(P["seam_deg"]))
    z_lip = P["seam_top_z"] - face_h
    R = P["puck_r"]
    D["seam_face_h"] = face_h
    D["seam_lip_z"] = z_lip
    D["seam_lo"] = lambda r: z_lip - (R - r) * k                    # noqa: E731  passage floor (lower wall top)
    D["seam_up"] = lambda r: P["seam_top_z"] - (R - r) * k          # noqa: E731  passage roof
    D["seam_len"] = (R - P["seam_r_in"]) / cos(radians(P["seam_deg"]))
    a0, a1 = P["seam_arc"]
    arc = radians(a1 - a0)
    rs0, rs1 = P["struts"][2]
    rm = 0.5 * (P["seam_r_in"] + R)
    D["seam_rm"] = rm
    D["seam_net_mm2"] = (rm * arc - len(P["struts"][0]) * P["struts"][1]) * P["seam_w"]
    D["seam_entry_mm2"] = P["seam_r_in"] * arc * P["seam_w"]
    D["seam_exit_mm2"] = R * arc * P["seam_w"]
    D["ramp_check_deg"] = degrees(atan2(D["seam_lo"](P["seam_r_in"]) - P["outlet_bottom_z"], P["seam_r_in"] - D["blower_side_r"]))
    # ---- drum top skin
    D["skin_top"] = lambda r: (P["crown_z"] if r <= P["crown_r"] else                       # noqa: E731
                               P["crown_z"] + (P["top_edge_z"] - P["crown_z"]) * (r - P["crown_r"]) / (P["puck_r"] - P["edge_R"] - P["crown_r"]))
    D["skin_under"] = lambda r: D["skin_top"](r) - P["skin_t"]       # noqa: E731
    D["crawl_h"] = D["skin_under"](P["crown_r"]) - D["blower_z"][1]
    pr, pt, pz = P["plate"]
    D["plate_z"] = (pz, pz + pt)
    # ---- boards and head
    D["pb_z"] = (P["pb_z0"], P["pb_z0"] + P["pb_t"])
    D["pb_parts_top"] = D["pb_z"][1] + P["pb_parts_h"]
    D["head_top"] = P["head_z0"] + P["head_h"]
    D["head_top_above_rim"] = D["head_top"] - P["seat_plane_z"]
    D["hb_z"] = (P["hb_z0"], P["hb_z0"] + P["hb_t"])
    D["pack_z"] = (P["pack"][3], P["pack"][3] + P["pack"][0])
    D["drum_height_vs_v4"] = P["top_edge_z"] - 27.0
    D["blower_inlet_gap"] = P["blower_z0"] - P["guard"][2]           # guard top to the inlet face
    return D


def summary(P=None):
    P = P or PARAMS
    D = derive(P)
    G = D["dome"]
    L = []
    a = L.append
    a("P1 derived numbers (mm, cm2)")
    a("  rim: silicone z %.2f..%.2f, seat ring %.2f..%.2f, flange %.2f..%.2f, clamp ring %.2f..%.2f" % (
        *D["sil_z"], *D["seat_ring_z"], *D["flange_z"], *D["clamp_z"]))
    a("       bands z %.2f..%.2f (%.2f below the seat plane); spacer + washer %.2f" % (*D["band_z"], D["band_below_seat"], D["spacer_stack"]))
    a("  dome: hole r %.1f at z %.2f..%.2f; flange r %.2f (inner) / %.2f (outer surface) to %.1f; clamp ring %.2f clear; upper gasket %.2f clear" % (
        P["dome_hole_r"], *D["dome_hole_z"], D["dome_flange_r_in"], D["dome_flange_r_top"], P["dome_flange_r_out"], D["clamp_clear"], D["gasket_up_clear"]))
    c = D["bk_cone"]
    s = D["bk_slots"]
    a("  basket: wall %.1f; dish floor z %.2f; cone %.2f deg; slot band %.2f along the cone (r %.2f..%.2f)" % (
        P["bk_t"], D["bk_dish_floor_z"], degrees(c["ang"]), c["band"], c["r_lo"], c["r_hi"]))
    a("          %d slots %.1f wide: surface area %.2f cm2, through-area normal to the wall %.2f, plan %.2f; webs %.2f..%.2f" % (
        s["n"], P["bk_slot_w"], s["face_mm2"] / 100, s["normal_mm2"] / 100, s["plan_mm2"] / 100, s["web_in"], s["web_out"]))
    a("          food room under the dish %.2f, under the flange %.2f..%.2f" % (D["food_room_dish"], *D["food_room_flange"]))
    a("  blower z %.1f..%.1f; corner r %.2f (with tolerance); corner gap %.2f; lobe from r %.2f; inlet face %.2f above the guard" % (
        *D["blower_z"], D["blower_corner_r"], D["corner_gap"], D["blower_side_r"], D["blower_inlet_gap"]))
    a("  seam: arc %.0f-%.0f, normal %.2f, face %.2f (z %.2f..%.2f), length %.2f, net %.2f cm2 (entry %.2f, exit %.2f); ramp %.1f deg" % (
        *P["seam_arc"], P["seam_w"], D["seam_face_h"], D["seam_lip_z"], P["seam_top_z"], D["seam_len"], D["seam_net_mm2"] / 100,
        D["seam_entry_mm2"] / 100, D["seam_exit_mm2"] / 100, D["ramp_check_deg"]))
    a("  drum: foot z %.2f, edge z %.1f (+%.1f over V4), crown %.1f; crawl space %.2f" % (P["drum_z0"], P["top_edge_z"], D["drum_height_vs_v4"], P["crown_z"], D["crawl_h"]))
    a("  plate z %.1f..%.1f; power board z %.2f..%.2f, parts to %.2f; head z %.1f..%.1f; head board %.2f..%.2f; pack %.1f..%.1f" % (
        *D["plate_z"], *D["pb_z"], D["pb_parts_top"], P["head_z0"], D["head_top"], *D["hb_z"], *D["pack_z"]))
    a("  HEAD TOP above the pan rim: %.1f mm (target %.0f)" % (D["head_top_above_rim"], P["head_top_target"]))
    a("  shadow gap at r %.1f: vertical %.2f" % (P["puck_r"], P["drum_z0"] - G.top(P["puck_r"])))
    return "\n".join(L)


def params_markdown():
    src = open(os.path.join(HERE, "params.py")).read()
    blk = src[src.index("PARAMS = dict("):src.index("# ======")]
    L = ["# P1 parameters (generated from params.py; do not edit by hand)", "",
         "mm, degrees, g/cm3, g. Sources: [arch] architecture, [rule] lead rulings, [R1]/[R2]/[BP] research, [V4] CAD V4, [decided] this package.", ""]
    for line in blk.splitlines():
        m = re.match(r"\s*# -+ (.*)$", line)
        if m:
            L += ["", "**%s**" % m.group(1).strip(), "", "| key | value | source and meaning |", "|---|---|---|"]
            continue
        m = re.match(r"\s*(\w+)=(.+?),\s*#\s*(.*)$", line)
        if m:
            L.append("| `%s` | %s | %s |" % (m.group(1), m.group(2).strip().replace("|", "/"), m.group(3).strip().replace("|", "/")))
    L += ["", "## Derived", "", "```", summary(), "```", ""]
    return "\n".join(L)


if __name__ == "__main__":
    if "--md" in sys.argv:
        open(os.path.join(HERE, "PARAMS_P1.md"), "w").write(params_markdown())
        print("wrote PARAMS_P1.md")
    print(summary())
