"""R4 joint (twist-lock, inlet, drum columns): the proposed parameter block, one place for the definition's numbers.

Read by r4_joint_mock.py (geometry check), r4_joint_calc.py (strength, torque) and r4_joint_figs.py (sketches); quoted in
R4_joint.md closing section 2. Lid frame: r from the axis, z up, mm; z = 0 is the glass's outer surface at r 46;
angles in degrees counter-clockwise from +x seen from above. "Locked" positions unless a comment says otherwise.
The model engineer copies R4 into proto/cad/p1/params_r4_joint.py (R4 = ...), not this file.
"""

R4 = dict(
    # ---------------------------------------------------------------- hub M-H01 (machined 6061-T6, black anodise Type II)
    lug_angles=(90.0, 205.0, 330.0),   # kept from r3 (brief 10.8): three lug blocks, spans 115 / 125 / 120 deg
    lug_w_deg=(22.0, 16.0, 16.0),      # post and lug widths: the block at 90 deg is the KEY, 22 deg wide; the other two 16 deg (15.8 mm at r 56.5)
    lug_r=(54.0, 58.5),                # the lug proper: it overhangs the block's post (face r 54.0) by 4.5; a turned relief under it
    lug_z=(5.3, 8.3),                  # lug 3.0 thick; underside z 5.3 = the hard seat of the drum's feet (+-0.05 to the hub top)
    lug_root_R=1.0,                    # fillet under the lug at r 54.0 (the turning tool's corner radius) [brief 10.17: >= 1.0]
    lug_edge_chamfer=0.6,              # 0.6 x 45 deg on the lug's lower outer edge (clears the foot's R1 root) and upper outer edge
    stem_r=(51.6, 54.0),               # the block's post under the lug: from the flange top up to z 8.3, 2.4 radial, as wide as the block
    tongue_w_deg=20.0,                 # every tongue is 20 deg wide (the posts and lugs are 16 or 22 deg): the ramp ends at the tongue's edge
    tongue_r=(46.0, 51.6),             # the hub top plane (z 3.7) carried outward to the post over the block's width: the ball track
    track_r=48.3,                      # radius of the plunger ball's track on the tongue
    ramp_deg=(3.0, 10.0),              # ramp on the tongue's counter-clockwise side: from +3 deg (z 3.7) to the tongue's edge at +10 deg
    ramp_drop=0.80,                    # the ramp's edge is 0.80 below the track (z 2.90): slope 7.8 deg at r 48.3
    dimple=(3.0, 0.10, -0.12),         # detent pocket: sphere radius (dia 6 ball-nose cutter), depth, centre angle from the block's centre (0.10 mm past the ball's stop place)
    base_ring_r=(54.3, 55.9),          # continuous base ring at the flange's edge: lip inner face, outer face
    base_ring_bevel=((54.0, 0.27), (55.9, -2.17)),   # the flange top stays as r3 to (54.0, 0.27); from there a bevel falls to the ring's outer face
    lip_gap=0.60,                      # lip underside parallel to the glass, this far above it; its edge (z -2.47) is lower than the gasket's foot (z -2.43)
    # ---------------------------------------------------------------- lower drum M-FW01 (MJF PA12)
    beam=((56.6, 60.0), 8.7),          # ring beam under the deck, all round: r, underside z (0.4 over the lug tops = the down stop)
    beam_chamfer=0.5,                  # 45 deg on the beam's lower inner edge
    wall_r=59.0,                       # skirt inner face in the three travel zones, z 5.3 to 8.7 (wall 2.5 thick; 0.5 from the lug ends)
    wall_lead=1.0,                     # 45 deg lead-in at the thick wall's lower edge: (60.0, 4.3) to (59.0, 5.3)
    foot_r=(54.6, 60.0),               # foot: inward ledge tied into the skirt wall; inner end 0.6 from the post. Only under the locked lug
    foot_margin=1.0,                   # the foot starts this many degrees before the locked lug's clockwise flank
    shelf_r=56.6,                      # lead shelf between the opening and the foot: same z as the foot, but only from this radius to the wall
    foot_z=(2.3, 5.3),                 # 3.0 thick; underside at the top of the skirt's inner chamfer: the inlet section passes under it
    open_slack=2.0,                    # an opening is the lug's width + 2 x this (deg): 20 deg for the 16 deg lugs, 26 deg for the key lug
    # per lug of half width h (deg), from the block's centre, drum locked: opening -30-h-2 .. -30+h+2; lead shelf -30+h+2 .. -h-1;
    # foot -h-1 .. +h (stop face); stop block +h .. +h+8 (from the foot's top level up); closed arc (rail) from the block's end to the next opening
    foot_chamfer=0.6,                  # 0.6 x 45 deg on the foot's inner top edge (clears the lug's R1 root)
    foot_lead=(0.8, 8.0),              # lead-in on the shelf's top at its leading end: 0.8 down over 8 deg (the sponge can hold the drum 0.4 to 0.6 high at entry)
    foot_root_R=1.0,                   # fillet where the foot's top meets the thick wall [brief 10.17]
    web_w_deg=8.0,                     # stop block: from the foot's top level (z 5.3) up into the deck, 8 deg = 7.9 mm thick at r 56.5; nothing below z 5.3
    rail_z=5.7,                        # in the three closed arcs the ring beam hangs down to this z: a lug cannot enter there
    turn=30.0,                         # degrees, clockwise seen from above to lock [brief 10.8, 10.17]
    boss=(48.3, 5.6, 4.15, 14.3),      # plunger boss: axis radius, diameter, lower face z (0.45 over the track), top z (bump on the deck)
    boss_hole=(3.4, 13.75, 2.0),       # hole for the M4 plunger: diameter (it cuts its own thread), blind end z, vent through the top
    # ---------------------------------------------------------------- bought: ball-nose spring plunger (3 per lid)
    plunger=dict(pn="85015A46", thread="M4 x 0.7", length=9.0, ball_d=2.5, travel=0.8, f_ext=4.0, f_comp=10.2,
                 note="McMaster-Carr, 18-8 stainless, slotted. Ball, travel and forces are READ FROM A SEARCH SNIPPET: UNCONFIRMED"),
    plunger_set=0.0,                   # the plunger body's end is set flush with the boss face (0.0); + = proud
    # ---------------------------------------------------------------- fresh-air seal on the well rim
    sleeve_foot_z=7.25,                # inlet sleeve M-F02: tube r 35.8-37.0 now ends here (r3: 5.9): 2.55 left for the 3.2 sponge (20 %)
    seal_r=(35.9, 37.0),               # sponge ring (3.2 sheet squeezed to 2.55) and slip ring
    slip_ring=(35.9, 37.0, 1.0),       # M-F03 slip ring (MJF PA12): r, r, thickness; bonded under the sponge; rides on the rim z 3.7
    # ---------------------------------------------------------------- drum columns (4, at r 51.2, angles kept)
    col=dict(r=51.2, angles=(40.0, 125.0, 225.0, 310.0), split_z=17.0,
             insert=dict(pn="94459A130", thread="M3 x 0.5", length=4.3, od=4.7, hole_d=4.0, hole_depth=5.0,
                         note="McMaster-Carr brass heat-set insert, straight. OD 4.7 is an estimate; hole 4.0 from a reseller: UNCONFIRMED (R13)"),
             head_d=8.4,                 # drum top: one plain round column dia 8.4 from the skin down to z 17.0 (no head block, no slot)
             sleeve=dict(d=5.0, bore=3.2, flange_d=6.6, flange_t=0.6, length=3.70),   # M-S01 r4: flanged, SUS304, length +-0.03
             pocket=(7.0, 14.3),         # lower drum: pocket for head and flange from the deck underside: diameter, floor z
             hole_d=5.3,                 # lower drum: hole for the sleeve's barrel above the pocket
             stub_d=(9.4, 15.3, 8.4),    # lower drum stub: diameter up to z 15.3, then a cone to dia 8.4 at z 17.0
             screw=dict(pn="91290A113", size="M3 x 8", head=(5.5, 3.0), key=2.5,
                        note="McMaster-Carr black-oxide alloy steel socket head cap screw; alternate 18-8: 91292A112")),
)

# r3 keys of params.P that r4 changes or deletes (for the model engineer's OVERRIDE / SUPERSEDED tables)
R3_CHANGED = dict(
    lug_r="(47.5, 55.5) -> R4['lug_r'] (54.0, 58.5), on a post and tongue",
    lug_z="(3.0, 4.2) -> R4['lug_z'] (5.3, 8.3)",
    lug_w_deg="20.0 -> (22.0, 16.0, 16.0): the block at 90 deg is the key",
    hub_flange_r="54.0 -> 55.9 (base ring); the flange top line to (54.0, 0.27) is kept",
    hub_rim_t="1.2 -> replaced by the bevelled base ring and its lip",
    hooks="deleted (feet, webs, ring beam instead)",
    seat_ribs="deleted (the ring beam's underside on the lug tops is the landing face and the down stop)",
    drum_press="0.5 -> not used (no pressing down to turn)",
    seal_r="(35.5, 37.0) -> (35.9, 37.0)",
    sleeve_tube="foot z 5.9 -> 6.9",
    cols="head block and nut slot deleted; sleeve 5 x 9 -> flanged 5 x 3.70; screw M3 x 12 button -> M3 x 8 socket head; nut -> insert",
    spanner="notch_r (48.0, 56.5) -> (48.0, 59.3); notch widths 21 deg -> 23 deg at 90, 17 deg at 205 and 330; opening dia 96 kept",
)
