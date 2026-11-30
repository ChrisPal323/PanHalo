"""mech_params.py: the numbers of the r4 head mechanics (definition proto/docs/r4/R4_head.md, REVISION B, closed;
section 10.2 is its copy). The scripts mech_calc.py, mech_sweep.py and mech_sketch.py read this dict; the model engineer
copies it to proto/cad/p1/params_r4_head.py. Lid frame: r from the axis, z up, mm, angles counter-clockwise from +x seen
from above, +y (90 deg) = USB side. Angles of cap features are given for the LOCKED cap.
Revision B changes against revision A are marked "# B:"."""

R4_HEAD = dict(
    # ---- envelope (unchanged from r3 / baseline)
    head_r=40.0,                 # head outer radius (dia 80)
    z_under=37.0,                # collar top = the base's underside inside r 35.6
    z_top=54.6,                  # head top (127.6 mm above the seat plane): unchanged
    board_r=37.3,                # head board M-E01 outline radius (measured on the model)
    board_z=(50.9, 51.9),        # board underside, top face
    # ---- B: the base's FOOT (brief 10.31 item 1): full diameter, the fingers lift on it
    foot_z=(36.5, 38.5),         # B: underside z 36.5 outside foot_inner_r (2.0 thick: general review 3), top face z 38.5
    foot_inner_r=35.6,           # B: inside this radius the base's underside stays at z 37.0 (0.4 clear of the collar's edge r 35.2)
    foot_edge_R=1.0,             # B: round on the foot's lower outer edge
    moat=(38.7, 39.6, 0.5),      # B: capillary break in the foot's top under the cap's wall: r from, r to, depth (sharp edges)
    release_hole=(37.0, 180.0, 2.0),   # B: hole through the foot from below for the 1.3 or 1.5 mm hex key: r, angle, dia
    # ---- B: the base's RIM WALL: pinch backing of the cap's wall and fence for the wire slack (hands review 3)
    rim_wall=(1.0, 38.5, 44.5),  # B: thickness, z from, z to; its outer face at base_rim_r (base_rim_r_pad where a pad passes or sits)
    rim_wall_gap_deg=(-33.0, 33.0),   # B: no rim wall over the pack's +x end (its corners reach r 37.68 at +-27.2 deg; the sweep found 0.000 to the pack): there the pack fills the space and no wire lies
    base_rim_r=38.2,             # 0.3 inside the cap's wall
    base_rim_r_pad=37.4,         # 0.3 inside the pads
    # ---- cap M-G02 (black MJF PA12): one cup
    cap_wall_r=(38.5, 40.0),     # side wall, 1.5 thick
    cap_bottom_z=39.0,           # B: the wall ends 0.5 over the foot: the even shadow line of 10.31 item 1
    cap_plate_z=(53.6, 54.6),    # top plate 1.0 thick; its underside rests on the tray's pads (the cap's down stop)
    cap_chamfer=2.2,             # 45 deg chamfer of the top outer edge (the window slots in it: light definition)
    cap_edge_R=0.3,              # edge break on the wall's bottom outer edge
    pass_r=37.7,                 # NOTHING of the cap below z 51.9 comes inside this radius (0.4 clear of the board)
    usb_relief=(38.9, 94.0, 110.0, 39.0, 51.2),   # B: relief in the cap's bore over the strip that passes the socket's nose while the cap is lowered and turned: r, from deg, to deg (locked), z from (the wall's bottom), z to; it opens into the plug opening (80.2 to 99.8 deg, z 45.6 to 52.9); wall 1.1 behind it (physics F5)
    # ---- closure: 4 keys on the base, 4 pads with L-pockets in the cap's wall
    turn_deg=12.0,               # cap turn from "dropped on" to "locked"
    turn_dir="counter-clockwise to lock, seen from above (the drum locks clockwise)",
    key_deg=(54.5, 131.0, 229.0, 305.5),   # key centres on the base; NOT 180 deg symmetric (5.5 deg off): the cap goes on one way only
    key_w=8.0,                   # key width along the circle at r 38.3 (mm)
    key_tip_r=38.85,             # key tip radius: 0.35 short of the pocket floor
    key_root_r=34.0,             # key block runs in to this radius (it merges with the floor screw boss beside it)
    key_step=(46.1, 36.0),       # B: above z 46.1 the key's inner face steps out to r 36.0: terminal J3 under the board (r 35.7, from z 46.4) stands over the key at 54.5 deg (the static check found 0.000)
    key_z=(41.9, 49.0),          # B: key underside at r 37.7 at its stop-side edge (raised 2.0 over the foot), key top (taller: 7.1 at r 37.7, 7.5 at the tip)
    cone_deg=20.0,               # B: key underside and lip top are a cone that falls 20 deg toward the outside (the key's tip hangs 0.42 lower than at r 37.7): a lift pulls the lip INWARD and centres the cap (general review 9 asked 30; 20 keeps the lip band under 12 MPa with two keys)
    key_foot_r=37.4,             # below the key's underside the block stays inside this radius (the cap's lip passes outside)
    pad_r_in=37.7,               # pad = wall thickened inward to this radius
    pocket_r=39.2,               # pocket floor radius: 0.8 of skin left to the outside (10.31 item 1)
    lip_z=(39.0, 41.3),          # B: the pad's bottom band: from the cap's bottom edge to its top at r 37.7 at the entry
    lift_ramp=(0.05, 0.6),       # lip top and key underside follow one helix: 0.05 mm per degree, 0.6 over the turn
    lift_play=0.0,               # nominal; print scatter is taken up by the tray's select fit (tray pad tops 53.4 / 53.6 / 53.8) and the board's spring
    pocket_z=(41.3, 49.5),       # B: pocket: lip top at the entry to the roof (0.5 over the key's top)
    pad_top_z=50.7,              # B: pad's top (1.2 of roof), 45 deg lead-out to (38.5, 51.5)
    entry_w=8.6,                 # entry channel width along the circle (key 8.0 + 0.3 per side)
    stop_wall=4.0,               # solid pad behind the pocket's closed end, along the circle
    key_stop_gap=0.3,            # B: the keys reach their stop walls 0.3 mm (at r 38.3) AFTER the bolt has reached its closing flank: the bolt is the first hard stop, the keys the second
    end_wall=1.7,                # B: was 2.0: the pad at 54.5 deg ends 0.48 from the port shroud (general review 4)
    # ---- B: latch = a separate BOLT M-G09 sliding radially in a guide of the base (replaces the spring bar's tooth)
    latch_deg=180.0,             # bolt centre (the cook's left; nothing hangs under the board there)
    bolt=(5.0, 9.5, 33.0, 39.0, 40.4),     # B: width along the circle, height, inner end r, tip r (bolt out), underside z  -> z 40.4 to 49.9; a release tab hangs under it to z 38.9 (r 36.0 to 37.9)
    bolt_travel=1.6,             # B: pushed in by 1.6 the tip is at r 37.4: 0.3 inside the latch pad's inner face
    bolt_chamfer=1.0,            # B: 45 deg chamfer on the bolt's top outer edge (the latch pad's bottom pushes it in when the cap is lowered); 0.3 on its tip's vertical edges
    bolt_shoulder_r=36.6,        # B: outward stop: a 0.4 high step on the bolt's top inside r 36.6 meets the guide's front roof (r 36.6 to 37.4, z 50.0 to 50.4): the tip stops at r 39.0, 0.2 short of the slot floor (the skin is never pushed)
    guide=(31.0, 37.4, 168.0, 192.0, 38.5, 50.4),   # B: guide block on the base: r from, r to, from deg, to deg, z from, z to; pocket 5.3 wide (0.15 a side), open at the top (the board above keeps the bolt in)
    guide_pocket_w=5.3,
    spring_tongue=(1.2, 8.0, 20.0),        # B: printed tongue of the base behind the bolt, running clockwise from the guide (r 31.6 to 32.8): thickness, height, free length; 0.3 N with the bolt out, 1.5 N pushed in; a spring only: the twist never reaches it
    release_ramp=((37.0, 38.9), (37.9, 39.8)),   # B: 45 deg face on the release tab's outer lower edge (bolt out): the hex key pushed up through release_hole meets it at z 38.9; about 1.8 mm more moves the bolt in 1.6 (check HEAD-M12)
    latch_pad_deg=(171.5, 197.5),          # B: latch pad on the cap (locked), z 39.0 to 50.7 like the other pads
    latch_slot=(5.3, 40.2, 50.1),          # B: slot for the bolt: width along the circle (0.15 a side), z from, z to; r 37.7 to 39.2 (0.8 of skin)
    latch_pad_top_z=50.7,
    # ---- top plate support (pads are part of the light tray M-G06, stationary)
    tray_pad_d=2.0, tray_pad_top_z=53.6,   # round pads on the tray; their tops carry the cap's plate
    tray_select=(53.4, 53.6, 53.8),        # B: the founder prints the tray with three pad heights and fits the tallest with which the cap turns home, clicks and does not tick (physics F4)
    tray_wall_top_z=53.4,                  # B: tray walls and baffles stand 0.1 under the foil (the plate rests on the same part's pads)
    lug_xy=24.7, lug_d=6.5, lug_t=1.3,     # tray's four countersunk screw lugs at (+-24.7, +-24.7), on the board
    # ---- button M-G03 (TPU 95A black, home-printed, pressed into the cap from above)
    btn_hole_r=(11.6, 12.4),     # conical hole in the plate: radius at z 53.6, at z 54.6
    btn_boss_r=4.5,              # B: the stiff centre (face disc) r 0 to 4.5, 0.5 to 0.55 thick
    btn_face_r=6.0,              # the button's face: dia 12
    btn_face_z=54.1,             # its face: 0.5 under the head's top
    btn_pad=(1.5, 53.55),        # B: centre pad radius, bottom z (0.15 above the switch's top 53.4); select fit: 53.40 / 53.55 / 53.70
    btn_ring=(4.5, 11.5, 0.45, 53.80),     # B: flexing ring: r from, r to, thickness, underside z (top 54.25 = 0.35 under the head's top); about 0.8 N/mm (est.)
    btn_section=((0, 53.55), (1.5, 53.55), (1.5, 53.6), (4.5, 53.6), (4.5, 53.8), (11.5, 53.8), (11.5, 53.6), (11.6, 53.6), (12.4, 54.6), (11.85, 54.6), (11.5, 54.25), (6.0, 54.25), (6.0, 54.1), (0, 54.1)),   # B: the insert's section (r, z), revolved; printed 0.1 large on the cone
    btn_lip_deg=(100.0, 220.0, 340.0),     # the three snap lips (cap frame, locked): r 11.6 to 12.1, z 53.2 to 53.6, 4 long
    btn_lips=(3, 0.5, 0.4),      # snap lips under the plate: count, reach beyond the hole, thickness
    switch_top_z=53.4,           # SW1 (1.5 tall); B: grade 2.5 N recommended (lead to rule)
    # ---- board and tray fixing
    post_xy=24.7, post_d=8.0, post_top_z=50.9,
    post_trim_r=37.4,            # every post is cut back to this radius over its whole height (the pads pass 0.3 outside from z 39.0 to 51.5)
    lug_trim_r=37.4,             # the tray's screw lugs are cut back to the same radius
    m2_insert=("94459A120", 3.3, 4.7),   # BP-71: part, hole dia, hole depth (from the post top)
    m2_screw=("92125A052", 6.0),         # M2 x 6 flat head, through lug 1.3 + board 1.0: 3.7 in the insert; flush, then stop (about 0.05 N m)
    # ---- head to collar
    collar_xy=(16.0, 26.5),      # BP-70 M3 inserts in the collar lobes at (+-16.0, +-26.5): as the r3 nuts
    m3_insert=("94459A130", 4.0, 5.0),   # part, hole dia, hole depth from the collar top z 37.0
    lobe_bottom_z=30.8,          # was 31.8: 1.2 of nylon under the 5.0 deep hole
    m3_screw=("91292A112", 8.0),         # M3 x 8 socket head: 3.64 of thread in the insert
    spacer=("M-S02", 5.0, 2.95),         # kept
    spreader_notch=(30.5, 9.0),  # B: the spreader plate M-G05 and the silicone ring are cut back to x -30.5 for |y| < 9.0 (the bolt's guide stands there)
    # ---- insulation
    sponge=(53.0, 0.8), recess=(54.0, 0.5),   # silicone sponge disc dia, thickness; floor recess dia, depth (0.2 of air over the disc)
    foil_disc=70.0,              # B: the foil under the base's floor is a disc of dia 70 (inside the collar): it cannot show under the foot (hands review 9)
)
