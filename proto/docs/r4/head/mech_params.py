"""mech_params.py: the numbers of the r4 head mechanics (definition proto/docs/r4/R4_head.md, section 10.2).
The two scripts mech_calc.py and mech_sweep.py read this dict; the model engineer copies it to
proto/cad/p1/params_r4_head.py. Lid frame: r from the axis, z up, mm, angles counter-clockwise from +x seen from above,
+y (90 deg) = USB side. Angles of cap features are given for the LOCKED cap."""

R4_HEAD = dict(
    # ---- envelope (unchanged from r3 / baseline)
    head_r=40.0,                 # head outer radius (dia 80)
    z_under=37.0,                # head underside = collar top
    z_top=54.6,                  # head top (127.6 mm above the seat plane): unchanged
    board_r=37.3,                # head board M-E01 outline radius (measured on the model)
    board_z=(50.9, 51.9),        # board underside, top face
    # ---- cap M-G02 (black MJF PA12): one cup
    cap_wall_r=(38.5, 40.0),     # side wall, 1.5 thick, from z_under to the top
    cap_plate_z=(53.6, 54.6),    # top plate 1.0 thick; its underside rests on the tray's pads (the cap's down stop)
    cap_chamfer=2.2,             # 45 deg chamfer of the top outer edge (the windows in it: light definition)
    cap_edge_R=0.3,              # edge break on the wall's bottom edge
    pass_r=37.7,                 # NOTHING of the cap below z 51.9 comes inside this radius (0.4 clear of the board)
    # ---- closure: 4 keys on the base, 4 pads with L-pockets in the cap's wall
    turn_deg=12.0,               # cap turn from "dropped on" to "locked"
    turn_dir="counter-clockwise to lock, seen from above (the drum locks clockwise)",
    key_deg=(54.5, 131.0, 229.0, 305.5),   # key centres on the base; mirror pairs about the x axis; NOT 180 deg symmetric (5.5 deg off): the cap goes on one way only
    key_w=8.0,                   # key width along the circle at r 38.3 (mm)
    key_tip_r=38.85,             # key tip radius: 0.35 short of the pocket floor
    key_root_r=34.0,             # key block runs in to this radius (it merges with the floor boss beside it)
    key_z=(39.9, 44.9),          # key's engaged part: underside (lift face), top
    key_foot_r=37.4,             # below key_z[0] the block stays inside this radius (the cap's lip passes outside)
    pad_r_in=37.7,               # pad = wall thickened inward to this radius
    pocket_r=39.2,               # pocket floor radius: 0.8 of skin left to the outside (r 40.0)
    lip_z=(37.0, 39.3),          # the pad's solid bottom band under the pocket: it hooks under the key; top at z 39.3 at the entry
    lift_ramp=(0.05, 0.6),       # lip top and key underside follow one helix: 0.05 mm per degree, 0.6 over the turn: lip top z 39.9 at the stop wall, 39.3 at the entry; key underside z 39.9 at its stop-side edge
    lift_play=0.0,               # play left when locked, nominal (print scatter: -0.3 = pressed onto the tray pads, to +0.3, est.)
    pocket_z=(39.3, 45.6),       # pocket: lip top to roof (0.7 above the key's top)
    pad_top_z=47.1,              # pad's top (1.5 of roof over the pocket), with a 45 deg lead-out above it
    entry_w=8.6,                 # entry channel width along the circle (key 8.0 + 0.3 per side)
    stop_wall=4.0,               # solid pad behind the pocket's closed end (the hard stop), along the circle
    end_wall=2.0,                # solid pad beyond the entry channel, along the circle
    base_rim_r=38.2,             # base floor rim: 0.3 inside the cap's wall
    base_rim_r_pad=37.4,         # base floor rim where a pad passes or sits: 0.3 inside the pad
    # ---- latch (printed on the base) and its pad on the cap
    latch_deg=180.0,             # tooth centre (the -x grip side; nothing hangs under the board there)
    latch_root_deg=218.4,        # the beam grows out of the flank of the post at 225 deg (beam in tension when the cap is forced open)
    latch_beam=(35.7, 37.3, 39.5, 49.5),   # beam r in, r out, z from, z to (1.6 thick, 10 high, 24.5 long from 218.4 to 180 deg)
    latch_tooth=(4.0, 10.0, 1.5, 5.0),     # tooth: width along the circle, height, depth in the slot, back rake deg
    latch_free_r=39.6,           # tooth tip radius with the cap off (0.4 beyond the slot floor: the preload)
    latch_slot_w=4.6,            # slot in the latch pad, along the circle
    latch_pad_deg=(173.0, 196.0),# latch pad on the cap (locked), z 37.0 to 50.5
    latch_pad_top_z=50.5,
    nail_groove=(8.0, 39.0, 38.5),   # groove in the latch pad's inner bottom edge: width, out to r, up to z (the nail goes in here)
    # ---- top plate support (pads are part of the light tray M-G06, stationary)
    tray_pad_d=2.0, tray_pad_top_z=53.6,   # round pads on the tray, their tops carry the cap's plate
    lug_xy=24.7, lug_d=6.5, lug_t=1.3,   # tray's four countersunk screw lugs at (+-24.7, +-24.7), on the board
    # ---- button M-G03 (TPU 95A black, pressed into the cap from above)
    btn_hole_r=(11.6, 12.4),     # conical hole in the plate: radius at z 53.6, at z 54.6
    btn_boss_r=6.0,              # the button: dia 12
    btn_face_z=54.1,             # its face: 0.5 under the head's top
    btn_pad=(2.0, 53.55),        # centre pad radius, bottom z (0.15 above the switch's top 53.4)
    btn_ring=(6.0, 11.5, 0.6, 53.65),   # flexing ring: r from, r to, thickness, underside z (its top z 54.25 = 0.35 under the head's top)
    btn_section=((0, 53.55), (2.0, 53.55), (2.0, 53.65), (11.5, 53.65), (11.5, 53.6), (11.6, 53.6), (12.4, 54.6), (11.85, 54.6), (11.5, 54.25), (6.0, 54.25), (6.0, 54.1), (0, 54.1)),   # the insert's section (r, z), revolved; printed 0.1 large on the cone
    btn_lip_deg=(100.0, 220.0, 340.0),   # the three snap lips (cap frame, locked): r 11.6 to 12.1, z 53.2 to 53.6, 4 long
    btn_lips=(3, 0.5, 0.4),      # snap lips under the plate: count, reach beyond the hole, thickness
    switch_top_z=53.4,           # SW1 (1.5 tall)
    # ---- board and tray fixing
    post_xy=24.7, post_d=8.0, post_top_z=50.9,
    post_trim_r=37.4,            # every post is cut back to this radius over its whole height (the cap's pads pass 0.3 outside); 0.82 of nylon is left outside the insert hole at the thinnest point
    lug_trim_r=37.4,             # the tray's screw lugs are cut back to the same radius
    m2_insert=("94459A120", 3.3, 4.7),   # part, hole dia, hole depth (from the post top)
    m2_screw=("92125A052", 6.0),         # M2 x 6 flat head, through lug 1.3 + board 1.0: 3.7 in the insert
    # ---- head to collar
    collar_xy=(16.0, 26.5),      # M3 inserts in the collar lobes at (+-16.0, +-26.5): as the r3 nuts
    m3_insert=("94459A130", 4.0, 5.0),   # part, hole dia, hole depth from the collar top z 37.0
    lobe_bottom_z=30.8,          # was 31.8: 1.2 of nylon under the 5.0 deep hole
    m3_screw=("91292A112", 8.0),         # M3 x 8 socket head: 3.64 of thread in the insert
    spacer=("M-S02", 5.0, 2.95),         # kept
    # ---- insulation
    sponge=(53.0, 0.8), recess=(54.0, 0.5),   # silicone sponge disc dia, thickness; floor recess dia, depth (0.2 of air over the disc)
)
