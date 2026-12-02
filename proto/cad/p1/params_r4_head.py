"""PanHalo P1, round r4 (brief 10.15 to 10.22): the head's parameters. Owner: the head model engineer ONLY.
Definition(s): proto/docs/r4/R4_head.md revision B (closed) section 10.2 = docs/r4/head/mech_params.py, copied unchanged
below; proto/docs/r4/R4_head_light_port.md revision B (closed) section C2, copied unchanged as R4["light_port"]; then the
lead's rulings of brief 10.35 that change the closed light definition (R4["r35"], applied over light_port in LIGHT), and
the values the model adds (R4["model"]).

params.py merges this file into P after its own table:
  P["r4_head"] = R4          the new values of round r4 (every value with a comment naming its reason)
  P.update(OVERRIDE)         r3 keys of P whose value changes in r4 (key -> new value)
  SUPERSEDED.update(...)     labels of params.check_sources() that r4 changes on purpose (label -> reason), so that the
                             comparison with the r2/r3 definitions' numbers skips them
The r3 keys of the head (P["head"], P["up14"], P["cap"], P["head_posts"], P["collar_nuts"] ...) are NOT overridden: other
modules and the r3 check rows still read them; puck_head.py of r4 reads P["r4_head"] (and P["collar_nuts"] for the four
floor-screw places, which r4 keeps).
"""
KEY = "r4_head"

R4 = dict(
    rev="B",
    # =============================================== R4_head.md revision B, section 10.2 (copy of head/mech_params.py)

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
    # =============================================== R4_head_light_port.md revision B, section C2 (copy)
    light_port=dict(
    # ---- light: board and tray M-G06 (white PETG, stationary, on the board)
    board_mask="white",                    # B: head board ordered with white solder mask (10.31 item 7): the channel's floor
    groups_deg=(0.0, 180.0, 270.0),        # centres of the three lit arcs (right, left, front)
    tray_wall_r=(34.5, 35.3),              # inner wall and hoop: between the ballast resistors (to r 34.18) and the LED pads (from r 35.62)
    tray_wall_z1=53.4,                     # B: top of walls, baffles, end walls: 0.1 under the foil roof (same part as the plate's pads)
    tray_hoop_z1=52.5,                     # the hoop between the chambers is only 0.6 tall
    tray_floor=None,                       # B: no floor (white mask)
    floor_strips=(35.3, 36.9, 0.4, 1.0, (2.0, 3.0)),   # B: strips tying each baffle to the inner wall: r from, r to, thickness, width, at these mm each side of the white LED's centre
    tray_arc_half_deg=37.0,                # chamber with its end walls, each side of the group's centre
    tray_end_wall_deg=(35.8, 37.0),        # end wall, each side; r 34.5 to 37.5
    led_r=36.1,                            # LED centres (board file)
    led_deg_front=(240.0, 249.0, 264.0, 276.0, 288.0, 300.0),   # D14 sits at 249, not 252 (board DESIGN C-9)
    baffle_r=(36.9, 37.5),                 # low wall between each WHITE LED and the window (0.6 white PETG: about 29 % passes, est.)
    baffle_half_len=3.0,                   # mm each side of the LED along the ring (at r 36.1)
    white_led_deg=(-30.0, -6.0, 6.0, 30.0),   # from the group's centre; baffles stand here
    lug_d=6.5, lug_t=1.3,                  # four screw lugs at the board's holes (+-24.7, +-24.7), on the hoop
    lug_csk=(4.2, 90.0, 2.3),              # countersink dia, angle, through hole: M2 flat head 92125A052 flush to 0.1 under
    pad_tops=(53.4, 53.6, 53.8),           # B: the plate's 20 + 12 pads (mech_tray_pads.json): three trays for the select fit
    slide_mark=True,                       # B: moulded arrow and "SLIDE" on the tray's top near the back (hidden)
    # ---- light: the cap's roof and window slots
    foil_t=0.1,                            # aluminium foil tape under the top plate (UNCONFIRMED thickness)
    foil_r=(33.5, 37.6), foil_half_deg=36.0,
    chamfer=(40.0, 52.4, 37.8, 54.6),      # r, z of its lower and upper edge (baseline, unchanged)
    win_band=(0.55, 2.55),                 # the slot on the chamfer face, mm from the chamfer's lower edge: 2.0 wide
    win_half_deg=35.0,                     # slot length at the outer face, each side of the group's centre
    win_end_taper_deg=45.0,                # slot ends: longer inside; the segment's stop
    wall_relief=0.72,                      # 45 degree cut on the wall's top inside edge in the lit arcs (the lower lip)
    corner_fillet=(37.39, 53.6, 38.5, 52.49),   # 45 degree fillet in the cap's inside corner where there is no slot: 1.0 of nylon under the chamfer
    line_edge_break=0.2,                   # B: edge break on the black lines' edges (MJF prints 0.3 to 0.5 radii)
    # ---- light: window segment M-G08 (white PETG, 3 identical)
    seg_under_flush=0.1,                   # outer face under the chamfer (r + z = 92.26)
    seg_inner_r=37.8,                      # B: inner face, from z 51.9 to the roof: 0.68 to 1.81 thick square to the chamfer
    seg_inner_z0=51.9,                     # B: was 52.6 (no tray floor any more)
    seg_t_gap=0.45,                        # thinnest, at the dips (square to the chamfer)
    seg_dip_deg=(-18.0, 18.0),             # dip centres from the group's centre (amber and red LED)
    seg_dip_half_deg=12.0,                 # B: cosine ramp each side of a dip (was 10)
    seg_crush=(0.1, 2),                    # crush ribs: proud, number per long side
    # ---- port: opening, cover, tether
    port_open=(13.2, 7.3, 49.25),          # stadium width, height, centre z: plug body 12.35 x 6.5 + 0.4 a side
    port_edge_R=0.5,                       # round on the opening's outer edge
    cover_depth=1.5,                       # stopper = wall thickness; nothing inside r 38.5
    cover_fit=0.1,                         # printed large a side (TPU)
    cover_nail=(6.0, 1.0, 0.8),            # fingernail scallop in the TOP edge: width, height, depth
    cover_tongue=(4.0, 2.3),               # B: tongue on the cover's face that fills the strap notch, 0.1 under flush
    strap=(4.0, 0.5, 7.0),                 # strap width, thickness, length (behind the tongue)
    strap_notch=(4.4, 2.5),                # notch in the opening's lower edge: width, depth
    anchor=(8.4, 3.0, 0.45),               # anchor flange behind the notch
    anchor_recess=(9.0, 3.4, 0.5),         # recess in the wall's inner face: 1.0 of wall stays
    # ---- port: shroud (part of the base M-G01)
    shroud_half_w=9.0,                     # x extent each side
    shroud_face_r=38.2,                    # front face follows the bore, 0.3 inside it
    shroud_z=(38.5, 53.3),                 # front block from the base's floor to the board's underside (50.9); band above to 53.3
    shroud_block_y0=34.5,                  # back of the front block: 0.55 in front of D20 and U5 (to y 33.95) under the board
    shroud_cheek=(1.0, 28.0, 50.5),        # cheeks beside the shell: thickness, back y, top z; shelf 1.0 under the shell
    shroud_web_y=(28.0, 29.0),             # back web: 1.6 behind the socket's rear, so the board can come down 1.2 forward
    shell=(8.94, 47.59, 50.90, 37.95),     # socket shell: width, z0, z1, front y (board model)
    shell_clear=0.15,                      # channel and window to the shell: each side and below (0.2 or less)
    band_r_in=37.45,                       # upper band's back face: 0.15 in front of the board's edge; the board's slide stops on it
    brow_z0=50.95,                         # B: brow underside (was 50.90): 0.05 to 0.10 over the shell
    brow_leadin=0.3,                       # B: 45 degree lead-in on the brow's back lower edge
    board_slide=1.2,                       # the board is lowered this far toward 270 degrees, then slid back
    marker_strip=(6.0, 8.0),               # B: blackened by hand: board underside each side of the socket; board edge over the socket (width)
    ),
    # =============================================== brief 10.35 (the lead's rulings on the closing note): change the closed light definition
    r35=dict(
        all_white=True,                    # 10.35 item 2: all eighteen LEDs white (parts-list change of the head board only); six per group
        white_led_deg=(-30.0, -18.0, -6.0, 6.0, 18.0, 30.0),   # every LED of a group; a baffle before each (12 deg = 7.6 mm at r 36.1)
        front_led_deg=(-30.0, -21.0, -6.0, 6.0, 18.0, 30.0),   # the front group as the board places it: D14 at 249 deg (board DESIGN C-9), not 252
        baffle_half_len=2.5,               # docs/r4/head/light_mc_six_white.py: 5.0 mm long baffles (W1 1.88 to 1; rev B 6.0 long: W0 2.26; 4.0 long: W2 1.89)
        floor_strips_mm=(1.5, 2.5),        # strips tying each baffle to the inner wall: under the baffle, 1.5 to 2.5 mm each side of its LED (LED body to 0.84)
        seg_dips=None,                     # no dips any more (no amber or red LED); the window is EVEN: the slot's real thickness 0.68 to 1.81
        seg_grade=None,                    # EVEN window chosen (three identical symmetric segments, LP-10; the front group has D14 at -21 deg, so a graded window would differ per group). Graded 1.0 / 0.6 with the 12 deg period (W5, 1.41 to 1) is the first tuning print on the real board
        evenness_est=(1.88, 2.86, 1.98, 2.61),   # light_mc_six_white.txt (est., noise +-0.4): W1 right and left groups; W6 front group (D14 at -21); W7 LEDs 1.1 tall; W8 dull white
        grip=dict(kind="ribs", depth=0.25, width=0.7, pitch_deg=3.0, z=(40.0, 51.0), margin_deg=1.0),   # 10.35 item 8: fine vertical grooves in the wall's outer face, only where the wall is whole (never over a pocket, the bolt slot or the port). REPLACED by fix["grip_ring"] (10.44 item 3: raised ribs all round)
        bases_ordered=2,                   # 10.35 item 7 (order sheet; model shows one)
        hex_key=1.3,                       # 10.35 item 4
        bolt_part="M-G09",                 # 10.35 item 6
    ),
    # =============================================== corrections after the independent check (head_check.md F1..F15) and the
    # geometry audit (head_geometry_audit.md HG-1..HG-15), brief 10.38 and 10.40 (F-head corrections). These win over the
    # copies above where they name the same thing.
    fix=dict(
        # ---- 1. bolt and its release (10.38 item 1, 10.40 item 1 = HG-1, F1, F2, HG-6, HG-12)
        pinhole=(180.0, 45.15, 2.0),       # 10.38 item 1: dia 2.0 through the cap's side wall at the bolt slot's centre (cap frame, locked): angle, z (bolt's mid height), dia. Replaces release_hole (deleted with the bolt's tab and ramp)
        rod=(1.5, 37.40),                  # release check: rod dia (1.3 hex key across corners 1.5), its tip radius with the bolt released (bolt tip 0.30 inside the latch pad's face r 37.70)
        bolt_lug=(34.0, 38.6),             # HG-1: the bolt's outward stop is a lug under its inner end (r 33.0 to 34.0, full 5.0 width, down to z 38.6, 0.1 over the floor): its outer face meets the guide's back face r 34.0, a wall 3.4 thick (r 34.0 to 37.4). No roof, no 0.4 ledge
        guide_r_in=34.0,                   # guide block r 34.0 to 37.4 (was 31.0 / 33.4): its back face is the lug's stop; 0.6 slit to the free tongue (HG-6)
        guide_cutback=(36.9, 165.0, 181.0, 43.0, 46.5),   # F2: guide's outer face cut back to r 36.9 over the rod's path while the cap turns open (rod tip r 37.4 sweeps 180 -> 168 deg): r, from deg, to deg, z from, z to
        rim_notch=(36.3, 163.0, 168.0, 43.0, 44.6),       # F2: the stepped rim wall (r 36.4-37.4) in the rod's path clockwise of the guide is notched to r 36.3 (else it would be 0.5 thin)
        tongue=(32.2, 33.4, 41.5, 49.5, 20.0),            # F2: spring tongue as PRINTED (free): r from, r to (0.4 beyond the bolt's inner end r 33.0 = the preload: 0.3 N with the bolt out, est.), z from, z to, free length (mm, along r 32.8); rooted by an arm into the rim wall; the r3 root block that shortened it to 7.7 mm is deleted
        # ---- 2. open USB port (10.40 item 2 and 6; F3, HG-2, HG-3 = F4)
        window_stadium=True,               # F3: the shroud's window follows the shell's stadium (8.94 x 3.31, R 1.655) 0.15 off all round from y 36.85 to the face (was a rectangle: open corners)
        port_wall_top=50.85,               # F3: cheeks, back web and fins up to z 50.85 (0.05 under the board's underside 50.90): no level line passes over them
        cheek_plus_y0=29.1,                # F11b / 10.38 item 6: the +x cheek starts at y 29.1: the supply wire "+" (dia 1.7) enters J3 at (6.1, 28.15, 48.65) and cannot reach it past a cheek that starts at y 28.0 (the wire is not moved: its entry is fixed by J3)
        back_fins=(4.40, 28.0, 29.3),      # F3: fins inside the channel at |x| 4.40 to 4.62, y 28.0 to 29.3 (behind the slid-forward socket's rear y 29.4)
        block_solid_to_web=True,           # HG-2: the port block is solid back to the web (no sealed hollow)
        brow_leadin_revolved=True,         # HG-3 / F4: the brow's 0.3 x 45 lead-in is a revolved cut (no fin)
        marker_strip=(10.0, 10.0),         # F3 (b): the strips blackened by hand: board underside 10 mm wide over the socket, board edge 10 mm (x -5 to 5)
        # ---- 3. the plate's support (10.38 item 2, F10)
        sheet=(0.4, 13.0, 34.45, 0.4),     # tray floor sheet: thickness (on the board's top face), open inside this r (under the button), out to the inner wall, window clearance round every top-face part
        pad=(2.0, 53.40, 10.0, (14.0, 33.0)),   # pads on the sheet: dia, top z (0.2 under the plate's underside 53.6), largest spacing (10.38 item 2), r range of the candidate rings (to r 33: more pads round the crowded strip y 24-30); pads 4.0 apart or more wherever the sheet is whole
        sheet_windows=(                    # 10.38 item 2: plan boxes (x0, x1, y0, y1) and top z of every part on the board's top face that the floor sheet must clear (0.4 all round), from the board model (boards.py / board_models.py, r4 parts list) by puck_head.sheet_windows_from_board(); row LP-21 compares them with the live board
            ('C1', 13.85, 14.65, 10.07, 11.67, 52.70),
            ('C3', 11.01, 12.61, 8.11, 8.91, 52.70),
            ('C4', 19.95, 20.75, 16.20, 17.80, 52.70),
            ('C6', 10.80, 12.40, 28.50, 29.30, 52.70),
            ('C7', 13.20, 14.00, 24.70, 26.30, 52.70),
            ('C8', 6.00, 6.80, 24.70, 26.30, 52.70),
            ('C9', -8.00, -7.20, 23.80, 25.40, 52.70),
            ('C10', -4.97, -4.17, 24.78, 26.38, 52.70),
            ('C11', -13.80, -13.00, 23.80, 25.40, 52.70),
            ('C12', -13.80, -13.00, 27.10, 28.70, 52.70),
            ('C13', -3.10, -1.50, -23.00, -22.20, 52.70),
            ('C14', -3.04, -1.44, -21.50, -20.70, 52.70),
            ('C15', 0.96, 2.56, -21.50, -20.70, 52.70),
            ('C18', 7.81, 8.61, -24.80, -23.20, 52.70),
            ('C20', 10.14, 11.74, -23.38, -22.58, 52.70),
            ('C21', -7.78, -6.18, -11.43, -10.63, 52.70),
            ('C22', 10.08, 11.68, -21.83, -21.03, 52.70),
            ('D1', 30.52, 32.01, -18.94, -17.16, 53.00),
            ('D6', 30.52, 32.01, 17.16, 18.94, 53.00),
            ('D7', -32.01, -30.52, 17.16, 18.94, 53.00),
            ('D12', -32.01, -30.52, -18.94, -17.16, 53.00),
            ('D13', -18.94, -17.16, -32.01, -30.52, 53.00),
            ('D18', 17.16, 18.94, -32.01, -30.52, 53.00),
            ('F2', -18.10, -14.90, 21.60, 23.20, 52.45),
            ('L1', -11.75, -9.25, 21.70, 23.70, 53.10),
            ('Q1', 15.99, 19.21, 15.95, 19.25, 52.90),
            ('Q7', 9.85, 11.85, 4.86, 6.96, 52.90),
            ('Q8', 13.19, 15.19, 16.94, 19.04, 52.90),
            ('Q10', 8.95, 11.05, 20.60, 22.60, 52.90),
            ('Q12', 6.50, 8.60, -21.93, -19.93, 52.90),
            ('Q13', 11.44, 13.54, -20.43, -18.43, 52.90),
            ('R3', 11.20, 12.80, 9.60, 10.40, 52.35),
            ('R4', 11.01, 12.61, 11.09, 11.89, 52.35),
            ('R5', 19.27, 20.07, 13.12, 14.72, 52.35),
            ('R6', 20.78, 21.58, 12.66, 14.26, 52.35),
            ('R7', 21.55, 22.35, 15.80, 17.40, 52.35),
            ('R8', -2.70, -1.10, 28.50, 29.30, 52.35),
            ('R9', 1.10, 2.70, 28.50, 29.30, 52.35),
            ('R10', 5.98, 6.78, 10.02, 11.62, 52.35),
            ('R11', 3.23, 4.83, 11.10, 11.90, 52.35),
            ('R12', 7.60, 9.20, 28.50, 29.30, 52.35),
            ('R15', 15.50, 16.30, 24.70, 26.30, 52.35),
            ('R16', 4.40, 6.00, 28.50, 29.30, 52.35),
            ('R17', 5.60, 7.20, 22.00, 22.80, 52.35),
            ('R18', 13.20, 14.00, 21.50, 23.10, 52.35),
            ('R19', 5.84, 7.44, 20.41, 21.21, 52.35),
            ('R20', 15.00, 15.80, 21.50, 23.10, 52.35),
            ('R21', 16.80, 17.60, 21.50, 23.10, 52.35),
            ('R22', -6.52, -5.72, 24.34, 25.94, 52.35),
            ('R23', -13.69, -12.89, 20.50, 22.10, 52.35),
            ('R25', 0.90, 2.50, -23.00, -22.20, 52.35),
            ('R26', 5.26, 6.86, -26.74, -25.94, 52.35),
            ('R30', 2.15, 2.95, -25.80, -24.20, 52.35),
            ('R31', -4.80, -3.20, -17.40, -16.60, 52.35),
            ('R32', -4.74, -3.14, -15.90, -15.10, 52.35),
            ('R33', 9.17, 9.97, 9.45, 11.05, 52.35),
            ('R34', 7.66, 8.46, 9.70, 11.30, 52.35),
            ('R35', 12.82, 13.62, -23.46, -21.86, 52.35),
            ('R38', -0.13, 1.47, -27.68, -26.88, 52.35),
            ('R39', 10.01, 11.61, -24.93, -24.13, 52.35),
            ('R41', -9.01, -8.21, -8.94, -7.34, 52.35),
            ('R43', 14.36, 15.16, -22.66, -21.06, 52.35),
            ('R44', 4.54, 5.34, -21.37, -19.77, 52.35),
            ('R45', 9.41, 10.21, -19.50, -17.90, 52.35),
            ('R101', 28.09, 29.59, -17.54, -15.76, 52.35),
            ('R102', 31.04, 32.30, -11.17, -9.41, 52.35),
            ('R103', 32.64, 33.60, -4.32, -2.64, 52.35),
            ('R104', 32.64, 33.60, 2.64, 4.32, 52.35),
            ('R105', 31.04, 32.30, 9.41, 11.17, 52.35),
            ('R106', 28.09, 29.59, 15.76, 17.54, 52.35),
            ('R107', -29.59, -28.09, 15.76, 17.54, 52.35),
            ('R108', -32.30, -31.04, 9.41, 11.17, 52.35),
            ('R109', -33.60, -32.64, 2.64, 4.32, 52.35),
            ('R110', -33.60, -32.64, -4.32, -2.64, 52.35),
            ('R111', -32.30, -31.04, -11.17, -9.41, 52.35),
            ('R112', -29.59, -28.09, -17.54, -15.76, 52.35),
            ('R113', -16.78, -15.00, -30.00, -28.53, 52.35),
            ('R114', -19.51, -17.73, -28.39, -26.83, 52.35),
            ('R115', -0.80, 0.80, -34.10, -33.30, 52.35),
            ('R116', 2.69, 4.36, -34.00, -33.03, 52.35),
            ('R117', 9.53, 11.30, -32.68, -31.42, 52.35),
            ('R118', 15.76, 17.54, -29.59, -28.09, 52.35),
            ('U2', 8.50, 11.50, 24.00, 27.00, 52.70),
            ('U3', -11.96, -9.04, 24.65, 27.65, 52.90),
            ('U4', 5.00, 9.00, -9.00, -5.00, 52.65),
        ),
        # ---- 4. button (10.40 item 2 = HG-4, HG-7, F5, F6)
        btn_section=((0, 53.55), (1.5, 53.55), (1.5, 53.60), (4.5, 53.60), (4.5, 53.65), (6.0, 53.65), (6.0, 53.80), (11.0, 53.80), (11.0, 53.20), (12.0, 53.20), (11.6, 53.60), (12.4, 54.6), (11.85, 54.6), (11.5, 54.25), (6.0, 54.25), (6.0, 54.1), (0, 54.1)),   # stiff centre r 0-4.5 (0.5); flexing ring 0.45 from r 4.5 to 11.0 (HG-7: was 0.30 from 4.5 to 6.0); skirt r 11.0-11.6 down to z 53.2 with a retaining bead 0.4 proud (r 12.0) whose 45 deg upper flank snaps under the plate hole's lower edge (r 11.6, z 53.6). Its lower face is flat at z 53.2 (not a second 45 deg flank): Q4, Q5, Q7 (tops 52.9, 1.1 tall at most) and U4, C23 stand under the rim at r 11 to 12, so 53.2 is as low as it may go (0.3 over 52.9); the plate hole's cone (0.8 over 1.0) is the lead-in when it is pressed in
        btn_relief_deg=((20.0, 50.0), (226.0, 246.0)),   # over Q7, Q5 (22-48 deg) and Q4 (229-244 deg), 1.0 nominal / 1.1 at most, the skirt ends at z 53.3 (bead 0.3 proud there), so that it clears them by 0.3 at their largest height (10.26 item 3); 0.4 proud on the other 310 deg
        btn_pull_est=(3.0, 8.0),           # est. pull to take the button out (N): bead 0.4 on r 11.8, TPU 95A, 45 deg flank
        # ---- 5. thin places (10.40 items 3 and 4)
        moat=(38.5, 39.0, 0.5),            # HG-5 / F7: capillary groove r 38.5 to 39.0, 0.5 deep: the lip outside it 1.0 wide (was 38.7-39.6: 0.40)
        key_root_r=33.5,                   # HG-9: key block runs in to r 33.5 (was 34.0), so no 0.15 slit is left beside the floor screw's clearance
        cover_flange=(8.4, 42.85, 46.0, 0.45),   # F8: anchor flange as an arc r 38.52 to 38.97 (0.45 constant), width, z from, z to (overlaps the stopper's round: no hairline)
        cover_strap_t=0.6,                 # HG-8: strap 0.6 thick, bent to the cap's radius (r 38.52 to 39.12, only inside the notch)
        skirt_0deg=(37.2, 38.2, 39.3, -33.0, 28.5, 38.98, 33.0),   # F13: black skirt on the base where the rim wall is open over the pack's end: r from, r to; to z 39.3 (0.26 under the pack's lowest corner) from -33 to 28.5 deg; to z 38.98 from 28.5 to 33 deg, where the pad of the key at 54.5 passes over it at the cap's entry angle (to 30.1 deg; its bottom edge z 39.0): no silicone shows in the shadow line
        # ---- 6. radii and the segments' hold (10.38 item 4)
        root_R=0.5,                        # keys: R0.5 between the block's face r 37.4 and the coned underside (a 70 deg corner: the round runs 0.71 along each face); bolt guide: R0.5 in the pocket's bottom corners
        lip_relief=(38.10, 0.30),          # the cap's lip top is relieved from r 37.55 (0.30 down) to r 38.10 so that the key's root round clears it: the lip bears from r 38.10 to the key tip 38.85 (0.75 wide, 6.0 mm2 a key); the hooked overlap (key tip r 38.85 to the pad face r 37.70) stays 1.15
        pocket_R=0.2,                      # the pocket's inside corner (lip top to the pocket's back wall r 39.2): R0.2, the most the key tip's 0.35 leaves; R0.5 there would need the key's tip at r 38.4 (overlap 0.70): lead to rule
        bolt_edge_chamfer=0.3,             # bolt's bottom long edges 0.3 x 45, clear of the guide pocket's R0.5
        seg_ribs=(0.1, 0.4, (13.9, 15.0)), # crush ribs on each end of a window segment: proud, width, at these z - r (two per end): they press on the slot's ends (0.03 gap) so a segment cannot fall out with the cap off
        # ---- 7. brief 10.44 (F-head-2 follow-up): crush lands that centre the locked cap (F9) and one even ring of grip ribs (F12)
        crush_land=(1.0, 0.45, 30.0, 1.95, 39.5, 44.5),   # brief 10.46: 0.45 proud = 0.15 interference nominal (was 0.40 / 0.10): still touches at the worst small print; too tight is filed at first fit  #   # 10.44 item 2: one land on the base's stepped-in rim wall (r 37.40) behind each of the cap's four pads (measured on the solids: pad face r 37.70 from z 39.44 up; leading edges, locked, 75.44 / 151.94 / 249.94 / 326.44 deg; stepped wall to z 44.50 and to about 0.8 deg past each leading edge): top width (mm, at r 37.80), proud (to r 37.80: 0.10 into the pad's face, class R), lead-in angle to the wall face (deg, on the clockwise side, where the pad comes from), where the lead-in crosses r 37.70 (deg clockwise of the pad's leading edge: the pad rides on only in the last 1.95 deg of the 12 deg turn), z from (the pad face's lower edge), z to (the stepped wall's top)
        grip_ring=(0.25, 0.7, 3.0, 40.0, 51.0, (80.5, 99.5), 4.0),   # 10.44 item 3 / 10.40 item 10 (F12): raised ribs on the cap's outer face r 40.0 (they replace the grooves in patches of r35["grip"]): proud, width, pitch (deg, from 0 deg), z from, z to; no rib whose width reaches the USB opening's span (x -6.6 to 6.6 at r 40 = 80.5 to 99.5 deg); plain disc of this dia round the pinhole
    ),
)

OVERRIDE = dict(
)

SUPERSEDED = {
}

# ---- brief 10.48 (final check, F-final corrections, 1 December 2026)
# F7 (item 4): the grip ribs 0.40 proud and 0.80 wide (were 0.25 x 0.70); same count, pitch, height and gaps for the port and the pinhole
R4["fix"]["grip_ring"] = (0.40, 0.80) + tuple(R4["fix"]["grip_ring"][2:])
# F6 (item 3): the window segments' end ribs were 0.40 wide along z on a 45 deg band = 0.28 across (a feather a 0.4 nozzle cannot
# print): 0.65 along z = 0.46 across (ruled 0.45 or more); same proud 0.1 and places
R4["fix"]["seg_ribs"] = (0.1, 0.65, (13.9, 15.0))
# F6 (item 3): the latch bolt's stop lug is 1.0 thick radially all across (its inner face is now the circle r 33.0, concentric with its
# outer face r 34.0 on the guide's back face; it was a flat end, 0.92 thick at the lug's two corners)
R4["fix"]["bolt_lug_round_in"] = True
# F6 (item 3): the tray's floor sheet: a web between two windows (or a window and the sheet's edge) narrower than this is removed (the
# two windows become one)
R4["fix"]["sheet_min_web"] = 0.8


# ---- brief 10.54 item 2 (1 December 2026, evening): the four small head parts are outsourced (no home prints on the product).
# M-G06 tray and M-G08 segments: laser-sintered nylon 12, natural white (fits.PROCESS "SLS_PA12"); M-G03 button and M-G07 cover:
# Multi Jet Fusion TPU 88A, dyed black (fits.PROCESS "MJF_TPU"). Rule: no wall, rib, web or sheet under 0.8 (0.6 at the least for a
# small lip or bead); fits that allow +-0.3 on each part. Every value below replaces the one named beside it.
R4["out"] = dict(
    # tray M-G06
    sheet=(0.8, 13.0, 34.45, 0.4),          # floor sheet 0.8 (was 0.4, fix["sheet"]); open inside r 13.0, out to the inner wall; 0.4 round every part
    sheet_open=0.8,                         # the sheet in plan is "opened" by 0.8 (puck_head.sheet_polygon): no web, peninsula or wedge under 0.8 is left (the scan found 0.02 to 0.34 left by the rectangle bridges)
    pad=(2.0, 53.30, 10.0, (14.0, 33.0)),   # pad tops 0.30 under the plate's underside 53.6 (was 0.20, fix["pad"]): the process tolerance is larger
    tray_top_z=53.30,                       # inner wall, end walls and baffles end level with the pads (were 53.4 = 0.2 under the plate): they are never the stop
    baffle_r=(36.70, 37.40),                # brief 10.58 item 1: baffles 0.70, outer face r 37.40 (it was 37.61: the cap's pads, inner face r 37.70, slide down past the baffles and the end walls' outer ends
                                            # when the cap is lowered at the entry angle: 0.09 was left; now 0.30). 0.20 to the LED bodies (faces r 36.50, corners r 36.51); 0.51 to the segments (r 37.91).
                                            # 0.70 is the supplier's guidance for a nylon 12 wall; the 0.8 rule gives way here (the room between LED and pad is 1.20). Were 36.81-37.61 (0.8), before 36.9-37.5 (0.6)
    strip_t=0.8,                            # floor strips under the baffles 0.8 thick (were 0.4)
    end_wall_deg=(35.65, 37.0),             # chamber end walls 1.35 deg wide = 0.81 at r 34.5 (were 35.8-37.0 = 0.72 at r 34.5)
    arm_t=0.8,                              # the lugs' arms to the hoop 0.8 thick (were 0.6)
    fillet_gap=0.30,                        # walls cut 0.30 under the cap's inner corner round (was 0.20)
    # segments M-G08
    seg_inner_r=37.91,                      # inner face r 37.91 (was 37.8): 0.30 to the thicker baffles; cross-section 0.81 wide or more
    seg_end_gap=0.35,                       # per end, along the arc at r 38.5 (was 0.03 with 0.1 crush ribs): no end fit at any print size (SLS +-0.3 and MJF +-0.3 leave 0.05 at the large end)
    seg_hold="adhesive",                    # held by two dots of clear silicone adhesive per segment, from inside (crush ribs deleted; lead to rule: HANDOVER_small_parts.md)
    # button M-G03 (TPU 88A): stiff centre 0.55 (face 54.1 = 0.5 under the top; 0.15 over the switch: both fixed), membrane 0.6 (brief 10.56),
    # skirt r 10.8-11.6 (0.8) down to 53.0 with the bead 0.4 proud (r 12.0) and 0.6 tall at its root (53.0-53.6)
    # brief 10.56 item 1 (click force 2.5 to 4 N, est.): the stiff centre shrinks to r 0-3.9 (was 0-6.0; still covers the switch's
    # 5.1 x 5.1 body, corners r 3.61); the membrane is 0.6 (was 0.8: 0.8 cannot clear part Q2 when pressed 0.5) and free from r 3.9 to
    # the skirt r 10.8 (6.9 wide, was 4.8): under the face (r 3.9-6.0) its top is the face 54.1, underside 53.5; it steps up 0.35 at the
    # face's edge r 6.0 (underside 45 deg from r 6.3 to 6.65, 0.6 thick through the step) to top 54.45, underside 53.85. The face dia 12 at
    # 54.1, the pad 0.15 over the switch, the skirt, the bead and the visible disc are unchanged. Was: (0, 53.55), (6.0, 53.55),
    # (6.0, 53.65), (10.8, 53.65), (10.8, 53.0), ... (11.2, 54.45), (6.0, 54.45), (6.0, 54.1), (0, 54.1)
    btn_section=((0, 53.55), (3.9, 53.55), (3.9, 53.5), (6.3, 53.5), (6.65, 53.85), (10.8, 53.85), (10.8, 53.0), (12.0, 53.0), (12.0, 53.2),
                 (11.6, 53.6), (12.4, 54.6), (11.2, 54.6), (11.2, 54.45), (6.0, 54.45), (6.0, 54.1), (0, 54.1)),
    btn_centre_r=3.9, btn_membrane=(0.6, 10.8),         # stiff centre radius; membrane thickness, its clamped (skirt) radius: rows HEAD-S5, HEAD-S9
    btn_relief=((20.0, 62.5), (226.0, 258.5), 53.3),   # over Q7, Q5 and Q4: skirt ends at z 53.3 and NO bead there (a 0.3 bead would be under the 0.6 rule). Brief 10.58 item 2: each arc is 12.5 deg longer at
                                                       # its upper end (were 20-50 and 226-246): the button turns with the cap, so 12 deg before home its skirt stood over Q4 and Q5 with 0.10; the bead holds on 285 deg
    btn_E=85.0, btn_nu=0.45, btn_travel=0.25,          # TPU 88A tensile modulus (MPa, BASF Ultrasint TPU01 data sheet, typical); Poisson (est.); switch travel (mm, est., UNCONFIRMED)
    # USB cover M-G07 (TPU 88A)
    cover_body_gap=0.05,                    # stopper body 0.05 a side inside the 13.2 x 7.3 opening (was 0.03)
    counterbore=(0.7, 0.7, 39.2),           # cap: the opening is widened 0.7 a side at both ends and 0.7 at the bottom (not at the top) from the bore r 38.5 out to r 39.2: the outer lip stays 0.8
    cover_bead_gap=0.05,                    # the stopper's bead fills the counterbore less 0.05 a side; 0.64 deep (r 38.53-39.17)
    anchor_depth=0.7,                       # anchor recess 0.7 deep (was 0.5): wall 0.8 behind it
    cover_flange_t=0.64,                    # anchor flange 0.64 (was 0.45): 0.8 cannot fit in a 0.7 recess with 0.8 of wall behind
    cover_strap_t=0.8,                      # strap 0.8 (was 0.6)
    cover_nail_depth=0.55,                  # fingernail scallop in the stopper's top edge 0.55 deep (was 0.8: it left 0.57 of TPU behind it)
)


def light():
    """The light definition's block with the lead's 10.35 changes applied (what the model builds)."""
    L = dict(R4["light_port"])
    r = R4["r35"]
    L["white_led_deg"] = r["white_led_deg"]
    L["baffle_half_len"] = r["baffle_half_len"]
    L["seg_dip_deg"] = ()
    return L
