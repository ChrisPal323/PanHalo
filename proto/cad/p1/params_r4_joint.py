"""PanHalo P1, round r4 (brief 10.15 to 10.22): the twist-lock, inlet and drum columns's parameters. Owner: the twist-lock, inlet and drum columns model engineer ONLY.
Definition(s): proto/docs/r4/R4_joint.md revision B, closed (hub features in lid_hub_nut.py, drum features in puck_drum.py and puck_top.py);
brief 10.28 and 10.32; the collar's M3 inserts from proto/docs/r4/R4_head.md section 7 with brief 10.31 item 6 (lobes to z 30.8).

params.py merges this file into P after its own table:
  P["r4_joint"] = R4          the new values of round r4 (every value with a comment naming its reason)
  P.update(OVERRIDE)         r3 keys of P whose value changes in r4 (key -> new value)
  SUPERSEDED.update(...)     labels of params.check_sources() that r4 changes on purpose (label -> reason), so that the
                             comparison with the r2/r3 definitions' numbers skips them

R4 below is an exact copy of the definition's block (R4_joint.md section 11 = docs/r4/joint/r4_joint_params.py, revision B),
followed by the values the model adds (MODEL, merged into R4 at the end) and the collar inserts of the head definition.
The r3 keys (lug_r, hooks, seat_ribs, cols, sleeve_*, seal_r ...) are NOT overridden: other modules and the r3 check rows
still read them; the r4 modules of this package read P["r4_joint"] only. R3_CHANGED says which r3 keys r4 replaces.
"""
KEY = "r4_joint"

R4 = dict(
    rev="B",
    # ---------------------------------------------------------------- hub M-H01 (machined 6061-T6, black anodise Type II)
    lug_angles=(90.0, 205.0, 330.0),   # kept from r3 (brief 10.8): three blocks, spans 115 / 125 / 120 deg
    lug_w_deg=(22.0, 16.0, 16.0),      # post and lug widths: the block at 90 deg is the KEY, 22 deg wide; the other two 16 deg
    lug_r=(54.0, 58.5),                # the lug: it overhangs the post's face (r 54.0) by 4.5; a turned relief under it. OD dia 117.0 0 / -0.1
    lug_z=(5.3, 8.3),                  # lug 3.00 +-0.05 thick; underside z 5.3 = the hard seat of the drum's feet (1.60 +-0.05 above the hub top)
    lug_root_R=1.0,                    # fillet under the lug at r 54.0 [brief 10.17: >= 1.0]
    lug_edge_chamfer=0.6,              # 0.6 x 45 deg on the lug's lower outer edge (clears the foot's R1 root)
    lug_top_R=1.5,                     # radius on the lug's outer upper edge (rev A: 0.6 chamfer) [hands 4]
    lug_corner_R=1.0,                  # radius in plan on the lug's two outer upright corners [hands 4]; stop face left 3.5 x 3.0
    block_foot_R=3.0,                  # radius where every flank of a block (post and tongue) meets the flange top: left by the dia 6 ball-nose [hands 4]
    stem_r=(51.6, 54.0),               # the post under the lug: from the flange top up to z 8.3, 2.4 radial; its outer face is FLUSH with the base ring's face
    hub_flat_r=44.2,                   # the hub top plane z 3.70 ends here between the blocks (r3: 47.0)
    flange_relief=((44.2, 3.70), (44.9, 3.00), (51.0, 1.23), (54.0, 0.27)),   # flange top between the blocks (milled); r3: (47.0, 3.70), (51.0, 1.23), (54.0, 0.27)
    tongue_r=(44.2, 51.6),             # at each block the hub top plane z 3.70 is carried out to the post: ball track and down-stop land
    tongue_deg=(-10.0, 14.0),          # tongue from 10 deg clockwise of the block's centre (11 at the key block) to 14 deg counter-clockwise
    track_r=47.6,                      # radius of the plunger's axis (rev A: 48.3) [physics 3]
    ramp_deg=(3.0, 14.0),              # ramp on the tongue's counter-clockwise side: z 3.70 at +3 deg, falling to ramp_low_z at +14 deg (the tongue's edge)
    ramp_low_z=2.20,                   # 1.50 below the track: slope 9.4 deg at r 47.6; radially level; across the whole tongue r 44.2 to 51.6
    detent=dict(flank_deg=15.0, flank_len=1.5, rest=0.62, back_deg=45.0, r=(46.6, 48.6)),
    #   straight flank falling 15 deg in the locking direction (clockwise), 1.5 long (0.39 deep), then a 45 deg back face; the ball's
    #   centre rests 0.62 past the flank's top edge when the stop block meets the lug (window 0.17 to 1.08)
    base_ring=dict(r=54.0, chamfer=0.8, face_z=(-0.93, -0.274)),   # flange edge as r3 at r 54.0 with a 0.8 x 45 deg chamfer; NO lip, NO slit (rev A: ring to r 55.9 with a lip)
    g1=dict(r=(50.0, 53.7), t=1.6, colour="black"),   # gasket G1: cut from BLACK silicone sheet, its edge 0.3 inside the ring's face (lid definition's part)
    rim_reg=dict(d=72.50, tol="0 / -0.05", z=(0.9, 3.70), chamfer=0.4),   # well rim: outside turned to dia 72.50 (r 36.25, wall 0.80) = the pilot's register
    rib_top_z=0.9,                     # the six ribs r 36.6 to 42 end at z 0.9 (r3: 3.2): room for the pilot skirt
    # ---------------------------------------------------------------- lower drum M-FW01 (MJF PA12)
    beam=((56.6, 60.0), 8.7),          # ring beam under the deck, all round: r, underside z (0.4 over the lug tops: landing face while turning)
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
    foot_lead=(0.8, 8.0),              # lead-in on the shelf's top at its leading end: 0.8 down over 8 deg
    foot_root_R=1.0,                   # fillet where the foot's top meets the thick wall [brief 10.17]
    web_w_deg=8.0,                     # stop block: from the foot's top level (z 5.3) up into the deck, 8 deg = 7.9 mm thick at r 56.5; nothing below z 5.3
    web_root_R=1.0,                    # R1.0 where the stop block meets the thick wall and the ring beam, and at the shelf's root [review F16.2]
    rail_z=5.7,                        # in the three closed arcs the ring beam hangs down to this z: a lug cannot enter there
    turn=30.0,                         # degrees, clockwise seen from above to lock [brief 10.8, 10.17]
    boss=(47.6, 6.4, 4.50, 14.3),      # plunger boss: axis radius, diameter (1.2 of nylon outside the thread), lower face z (0.80 over the track), top z
    boss_hole=(3.5, "through"),        # THROUGH hole dia 3.5 as printed: the M4 plunger cuts its own thread; driven and set from above
    boss_chamfer=0.3,                  # 0.3 x 45 deg on the boss's lower edge and on the column pocket mouths [hands 9]
    pad=(11.0, 9.4),                   # deck doubled round each boss: pad dia 11 about the plunger's axis, underside z 9.4 (deck 2.1 thick there) [physics 2]
    catches=dict(angles=(60.0, 180.0, 300.0), catch_r=38.3, leg_r=(39.3, 40.4), z=(7.85, 8.45), w=4.0),   # three RIGID catches for the pilot sleeve's flange (r3: snap hooks)
    # ---------------------------------------------------------------- bought: ball-nose spring plunger BP-72 (3 per lid)
    plunger=dict(bp="BP-72", pn="85015A46", thread="M4 x 0.7", length=9.0, ball_d=2.5, travel=0.8, f_ext=4.0, f_comp=10.2,
                 note="McMaster-Carr, 18-8 stainless, slotted. Ball, travel, forces and the slot's end are READ FROM A SEARCH SNIPPET: UNCONFIRMED"),
    stop_play=0.0875,                  # the plunger body's end stands this far over the track when locked: one eighth of a turn of M4 x 0.7 back from touching
    plug=dict(pn="M-F04", pin=(3.5, 1.0), head=(5.2, 0.6)),   # printed black plug in the top of each plunger hole (hides the plunger's end from the exhaust seam)
    # ---------------------------------------------------------------- pilot sleeve M-F02 (turned 6061, black anodise): centres the drum, seals the fresh air
    pilot=dict(flange_r=(35.8, 39.1), flange_z=(8.5, 9.5), rim=((38.7, 39.1), 10.1), tube_r=(35.8, 37.0), foot_z=1.9,
               bore_d=72.60, bore_tol="+0.05 / 0", bore_z=(1.9, 4.6), bore_chamfer=0.5, top_step=(36.6, 9.0),
               flats_r=38.0, flats_at=(0.0, 120.0, 240.0)),
    #   radial clearance on the hub's register 0.05 to 0.10; skirt wall 0.70; three flats pass the catches, then the sleeve is turned 60 deg
    # ---------------------------------------------------------------- drum columns (4, at r 51.2, angles kept)
    col=dict(r=51.2, angles=(40.0, 125.0, 225.0, 310.0), split_z=17.0, split_chamfer=0.3,
             insert=dict(bp="BP-70", pn="94459A130", thread="M3 x 0.5", length=4.3, od=4.7, hole_d=4.0, hole_depth=5.0,
                         note="McMaster-Carr brass heat-set insert, straight. OD 4.7 is an estimate; hole 4.0 from a reseller: UNCONFIRMED (R13)"),
             head_d=8.4,                 # drum top: one plain round column dia 8.4 from the skin down to z 17.0 (no head block, no slot)
             sleeve=dict(d=5.0, bore=3.2, flange_d=6.6, flange_t=0.6, length=3.70),   # M-S01 r4: flanged, SUS304, length +-0.03
             pocket=(7.0, 14.3),         # lower drum: pocket for head and flange from the deck underside: diameter, floor z (floor to joint face 2.70 +0 / -0.2)
             hole_d=5.3,                 # lower drum: hole for the sleeve's barrel above the pocket
             stub_d=(9.4, 13.4, 8.4, 15.1),   # lower drum stub: dia 9.4 up to z 13.4, cone to dia 8.4 at z 15.1, dia 8.4 to z 17.0 [physics 8]
             screw=dict(bp="BP-16", pn="91292A112", size="M3 x 8", head=(5.5, 3.0), key=2.5,
                        note="McMaster-Carr 18-8 stainless socket head cap screw [brief 10.28 item 4]")),
    # ---------------------------------------------------------------- for the drum top M-T01 (owned by the head / drum-top engineer)
    index_mark=dict(angle=60.0, size=3.0, r=57.0),   # engraved triangle on the drum top's face: over the wide key block at the entry position [hands 6]
    neck_foot=dict(relief_from_r=33.0, foot_R=3.5, skin_t=1.8, skin_r=(28.0, 36.0)),  # brief 10.28 item 5 and 10.32 item 3: skin 1.8 thick from r 28 to r 36
    test_block=dict(pn="M-X10", size=(20.0, 15.0, 10.0), holes=((4.0, 5.0), (4.0, 5.0), (3.3, 4.7), (3.5, "through"))),   # practice piece [hands 11]
)

# r3 keys of params.P that r4 changes or deletes (for reference; NOT applied as OVERRIDE, see the docstring)
R3_CHANGED = dict(
    lug_r="(47.5, 55.5) -> R4['lug_r'] (54.0, 58.5), on a post and tongue",
    lug_z="(3.0, 4.2) -> R4['lug_z'] (5.3, 8.3)",
    lug_w_deg="20.0 -> (22.0, 16.0, 16.0): the block at 90 deg is the key",
    hub_flange_top="((54.0, 0.27), (51.0, 1.23), (47.0, 3.7)) -> R4['flange_relief'] between the blocks; tongues at the blocks",
    hub_flange_r="54.0 kept (rev A's 55.9 ring with lip is withdrawn)",
    hub_rim_t="1.2 -> the flange edge with a 0.8 x 45 deg chamfer (R4['base_ring'])",
    hub_rib="top z 3.2 -> R4['rib_top_z'] 0.9",
    well_r="(35.45, 36.6): outside turned to r 36.25 from z 0.9 to 3.70 (R4['rim_reg'])",
    hooks="deleted (feet, stop blocks, ring beam instead)",
    seat_ribs="deleted",
    drum_press="0.5 -> not used (no pressing down to turn)",
    seal_r="deleted: no sponge ring (BP-42 deleted), no slip ring",
    sleeve_flange="((35.8, 38.5), (8.5, 9.5)) -> R4['pilot'] flange r 35.8 to 39.1 with a rim",
    sleeve_tube="((35.8, 37.0), (5.9, 8.5)) -> tube to z 1.9 with the pilot bore (R4['pilot']); the part is turned aluminium",
    up14_snap="snap hooks -> R4['catches'] (rigid)",
    cols="head block and nut slot deleted; sleeve 5 x 9 -> flanged 5 x 3.70; screw M3 x 12 button -> M3 x 8 socket head 91292A112; nut -> insert",
    spanner="notches: 26 deg wide from r 44 to 51.8 (from 11 deg clockwise to 15 deg counter-clockwise of each block's centre), "
            "then 17 deg (23 at the key) from r 51.8 to 59.3; opening dia 96 kept [review F13]",
    g1="colour: black sheet; outer r 54.0 -> 53.7",
)

# ---------------------------------------------------------------- added by the model engineer (not in the definition's block)
MODEL = dict(
    # head collar: M3 inserts for the head's base [R4_head.md section 7; brief 10.31 item 6]. Checked again by F-joint (1 Dec):
    # R4_head.md is revision B, closed, and R4_head_closing.md changes nothing at the collar: as modelled
    collar_inserts=dict(xy=(16.0, 26.5), pn="94459A130", hole=(4.0, 5.0), z_top=37.0, lobe_bottom_z=30.8),
    # hub spanner M-X06a (laser-cut 304, 2.0) stepped notches [R4_joint 8.3; review F13]: inner step from 11 deg clockwise to
    # 15 deg counter-clockwise of each block's centre between r 44 and r 51.8; outer step 17 deg wide (23 at the key) to r 59.3
    spanner=dict(inner=(-11.0, 15.0), inner_r=(44.0, 51.8), outer_w=(23.0, 17.0, 17.0), outer_r=(51.8, 59.3), t=2.0),
    # flanged column sleeve M-S01 sits with its flange's lower face on the RTV layer, top on the insert's face at z 17.0
    sleeve_top_z=17.0,
)
R4.update(MODEL)

# ---------------------------------------------------------------- r4 corrections after the independent check (joint_check.md F1-F12) and the
# geometry audit (joint_geometry_audit.md JP-1 to JP-11), brief 10.37. Each value names the finding it answers.
CORR = dict(
    # JP-3, JP-9: the tongue's clockwise flank is the post's own flank (16 deg blocks: -8 deg, as the key block's -11). The 2 deg of tongue
    # beyond the post carried nothing (detent -1.5 to +0.8 deg, plunger body +-2.4 deg) and its junction with the post's round left slits
    # 0.005 to 0.04 and sharp upright corners. One R3.0 round now runs along the whole flank.
    tongue_deg=(-8.0, 14.0),
    # F3: the stop block's face reaches in to r 54.2 (definition 54.6, the foot's inner end), so that it bears on the lug from r 54.2 to the
    # lug's plan corner (r 57.5) over z 5.3 to 8.0: 3.3 x 2.7 = 8.9 mm2 (rule 7.5). Not further in: at 205 deg the column pocket's mouth is near.
    web_r0=54.2,
    # F1 (BLOCKER): the four holes for the column sleeves' barrels are printed dia 5.60 with three crush ribs to dia 4.60 (class R of
    # fits.py: 1.0 wide, here 0.5 proud; 0.5 x 45 lead-in at the bottom). Interference on the barrel dia 5.00 0/-0.05, per side:
    # 0.175 to 0.20 nominal; 0.025 to 0.05 with the ribs printed 0.3 large on the diameter (MJF +-0.3); 0.325 to 0.35 printed 0.3 small
    # (the rib's tip crushes: a 1.0 x 0.5 rib against 1.4 of stub wall gives way first).
    col_ribs=dict(hole_d=5.60, tip_d=4.60, n=3, base_w=1.0, tip_w=1.0, lead=0.5),
    # F4: plug pin with three crush ribs pressed into the plunger hole's threaded top (crests dia 3.5, M4 roots dia 4.0): core dia 3.4,
    # ribs to dia 4.2 (0.35 per side into the crests, 0.10 into the roots), 1.2 long; head dia 5.2 x 1.0; RTV108 under the head
    plug_pin=dict(core_d=3.4, rib_d=4.2, n=3, rib_w=1.0, length=1.2),
)
R4.update(CORR)
# F5a / JP-5: the drum's three catches 1.0 thick (were 0.60); JP-1: the pilot's rim needs room, so the catch legs move out 0.5
R4["catches"] = dict(R4["catches"], z=(7.45, 8.45), leg_r=(39.8, 40.9))
# F5b / JP-1, JP-4: pilot sleeve rim 0.8 thick (r 38.7 to 39.5; was 0.40) on a flange to r 39.5; the three flats become notches
# 6.6 wide to r 38.0 with R1.0 inside corners and straight sides (no feather edge: the rim ends square). F5c: skirt 0.80 (tube to
# r 37.1): annulus entry pi (42^2 - 37.1^2) = 12.18 cm2, -1.9 % of 12.41 (within 2 %)
R4["pilot"] = dict(R4["pilot"], flange_r=(35.8, 39.5), rim=((38.7, 39.5), 10.1), tube_r=(35.8, 37.1), notch=dict(half_w=3.3, R=1.0))
# F5d / JP-6: column sleeve flange 0.80 (was 0.60), overall 3.70 kept (barrel 2.90); the pocket floor rises to z 14.5 so the 0.40 of
# RTV under the flange stays; the stub's dia 9.4 runs up to z 14.2 (cone to dia 8.4 at z 15.1) so that the nylon round the pocket floor
# stays 1.0 or more (hidden under the seam's lower lip, z 15.2)
R4["col"] = dict(R4["col"], sleeve=dict(R4["col"]["sleeve"], flange_t=0.8), pocket=(7.0, 14.5), stub_d=(9.4, 14.2, 8.4, 15.1))

OVERRIDE = dict(
)

SUPERSEDED = {
}
# F2 / brief 10.36: the drum top's inside stays r3 over the fan wheel (the r3 0.30 relief, r 26.2-40.8, flat z 25.56); the extra 0.3 of
# skin goes on the OUTSIDE: the top is raised 0.3 from the neck's foot round (r 31.5) to r 36, running out to nothing by r 38
R4["neck_foot"] = dict(R4["neck_foot"], raise_=0.3, raise_out_r=38.0, skin_t=None)
R4["neck_foot"]["raise"] = R4["neck_foot"].pop("raise_")
# J24 after the corrections: the hub spanner's inner notch step starts clear of the R3.0 rounds beside each block's clockwise flank (they
# reach 3 mm = 3.6 to 3.9 deg from the flank), so that the plate lies on the relieved flange at three equal seats (definition 8.3)
R4["spanner"] = dict(R4["spanner"], inner_cw=(-15.5, -12.5, -12.5))
# J5 after the corrections: the R1.0 under the ring beam at each stop block met the lug's top corner once the lug's flank edges became R0.3
# (F3): with the beam 0.40 over the lug tops the round there is R0.40 (it then ends level with the lug's top)
R4["web_beam_R"] = 0.4

# ---- brief 10.42 (1 December 2026), after the corrections:
# (1) the drum top's skin is 1.8 again: the OUTSIDE is raised 0.55 (not 0.3) from the neck's foot (r 31.5) to r 36, out to nothing by
#     r 38; the inside stays r3 over the fan wheel (10.36). (2) joint_check F12: the column screws become the low-head 92855A309
#     (head 5.5 x 2.0, 2.0 mm key), which leaves 1.1 mm in each pocket's mouth for a black cap M-F05, flush with the deck's underside
R4["neck_foot"]["raise"] = 0.55
R4["col"] = dict(R4["col"],
                 screw=dict(bp="BP-16", pn="92855A309", size="M3 x 8 low head", head=(5.5, 2.0), key=2.0,
                            note="McMaster-Carr 18-8 stainless low-profile socket head screw [brief 10.42 item 2]"),
                 cap=dict(pn="M-F05", core_d=6.6, t=1.0, rib_d=7.4, rib_w=1.0, n=3, rib_z0=0.35, gap_to_head=0.1))

# ---- brief 10.48 item 2 (final check F3, 1 December 2026): the drum's foot edge was 0.36 thick at its bottom (an r3 shape). The
# outside (r 61.5, its R0.25 corner) and the bottom face (z 0.30) stay; the skirt's inner taper now runs from (60.0, 2.3) to (60.5, 0.3)
# (was to r 61.0), so that the wall is 1.0 or more down to the corner round. Rows J15e (wall) and J15f (under-skirt throat on the solids).
OVERRIDE["skirt_chamfer"] = (60.5, 2.3)
SUPERSEDED["skirt_chamfer (arch)"] = "brief 10.48 item 2 (final check F3): the skirt's inner taper ends at r 60.5 (was 61.0): foot wall 1.0"

# ---- brief 10.54 items 3 and 4 (founder's message of 1 December, evening): the drum top's neck becomes ONE clean round neck, and the
# engraved index triangle is deleted. The collar's top face (z 37.0), its radius (35.2), the bore (r 26.0) and the four insert positions
# do not change, so the head does not change. The collar ring with its two lobes and S-blends (collar_solid) is gone.
R4["neck"] = dict(
    r=35.2,             # the visible neck: ONE plain cylinder of the collar's radius from the drum top up to the collar's top, the same all round
    top_z=37.0,         # the collar's top face (the head's base M-G01 rests on it): as before
    top_R=0.4,          # the collar's top outer edge round: as before
    foot_R=3.5,         # ONE foot round where the neck meets the crown: from r 35.2 out to r 38.7, under the head's foot (r 40)
    tube=(26.0, 28.0),  # the inner tube as before: bore r 26.0 (the wires' way), outer face r 28.0
    wall_t=2.2,         # outer wall r 33.0 to 35.2
    floor_z=27.6,       # trench floor: 2.04 of nylon over the inside surface z 25.56 (the r3 relief over the wheel)
    floor_R=1.0,        # the trench floor's two corners
    block_r=4.2,        # a solid block round each collar insert axis: 2.2 of nylon round the dia 4.0 hole
    block_z0=30.8,      # block underside: 1.2 of nylon under the hole's floor (z 32.0); the trench runs on under the block (no section over about 4)
    block_R=0.5,        # rounds where a block meets the walls, and on its lower edge (MJF inside corners R0.5 or more)
)
# brief 10.54 item 3: the raised skin patch of 10.42 item 1 (0.55 from r 31.5 to r 36, out to nothing by r 38) is removed: outside the
# neck the drum top's top is the r3 crown down to the foot round. The inside (the r3 relief over the wheel, z 25.56) does not change.
for _k in ("raise", "raise_out_r", "skin_t", "skin_r", "relief_from_r"):
    R4["neck_foot"].pop(_k, None)
# brief 10.54 item 4: the engraved index triangle (index_mark, 60 deg) is deleted; the engraved LOCK and its arrow stay as they are
R4.pop("index_mark", None)
