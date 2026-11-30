"""PanHalo P1, round r4 (brief 10.15 to 10.22): the rim's parameters (lower lid: seat ring, top ring, rim screws, gaskets). Owner: the rim model engineer ONLY.
Definition: proto/docs/r4/R4_rim.md.

params.py merges this file into P after its own table:
  P["r4_rim"] = R4          the new values of round r4 (every value with a comment naming its reason)
  P.update(OVERRIDE)         r3 keys of P whose value changes in r4 (key -> new value)
  SUPERSEDED.update(...)     labels of params.check_sources() that r4 changes on purpose (label -> reason), so that the
                             comparison with the r2/r3 definitions' numbers skips them
"""
KEY = "r4_rim"

R4 = dict(
    revision="B",                    # [R4_rim, revision B, closed 30 Nov 2026]
    screw_r=148.15,                  # [R4_rim 1] screw circle dia 296.30: the mid circle of the channel between the gland wall (r 145.5) and the outer wall (r 150.8), so the boss has 0.25 on both sides
    screw_pn="92125A128",            # [R13 2.3; brief 10.23] McMaster-Carr part number (page not opened from this machine: UNCONFIRMED); pack of 100, buy 1. The solid is bought.fasteners.solid(screw_pn, x, y, z_head_top, up=True): do not draw a screw here
    screw=("M3", 8.0),               # [R4_rim 3.3] 12 x 18-8 flat head hex drive, 8 long overall, from below. Not 10: its tip would end inside the 2.0 top ring
    head=(6.0, 1.7, 2.0),            # [R13 2.3, McMaster table] head dia, head height, hex key: must equal fasteners.get(screw_pn) (assert it)
    csk=(6.8, 0.1, 90.0, 1.0),       # [R4_rim 4.1] countersink in the seat ring's underside: dia at the face, its + tolerance, angle, angle +- tolerance. WRITTEN AS A NUMBER: fasteners.csk_seat() returns 6.40 for 0.2 under flush (it leaves out the head's 0.2 band). Head 0.20 under nominal, 0.07 to 0.26 with every tolerance
    hole_d=3.4,                      # [fits.py class X] through hole for M3 in machined aluminium, +0.1 / 0
    pad_h=1.25,                      # [R4_rim 4.2] channel floor raised by this at each screw: 1.2 web + 1.25 = 2.45 of metal = 1.70 cone + 0.75 plain hole
    pad_tol=(-0.10, 0.0),            # [R4_rim 4.3] one-sided: the boss must never land on the pad
    bay_len=4.0,                     # [R4_rim 2] pad and bay reach this far past the screw's axis (counter-clockwise), where the pocket's round end begins (its centre is at bay_len + 2.65): 1.44 of metal between countersink and pocket
    bay_cw_end=-1.10,                # [R4_rim 2; rev B] centre of the bay's clockwise round end (R2.65), mm along the screw circle from the screw's axis (minus = clockwise = smaller angle; -0.4254 deg). It equals the centre of the boss's clockwise round end: the boss stops 0.25 past its place
    bay_break=0.5,                   # [R4_rim 3.1; rev B] 0.5 x 45 (+0.1 / 0) on the top edges of each bay's outline (both walls and the stop web's bay face): the boss's root radius clears them by 0.20. All other channel edges keep rim_pocket_break 0.2
    stop_break=(0.7, 80.0),          # [rim_check F4; F-rim correction] the stop web's bay face (the bay's clockwise round end) is broken 0.7 x 45 +0.1/0 at its middle, running out into the bay's 0.5 at 80 deg either side (a 45 deg cone on an axis moved 0.23 towards the stop web). With the root at its largest (R0.6) the boss FACE meets the stop web first (root to break 0.07). The walls keep 0.5 (lands of RIM-27 unchanged)
    stop_web=2.5,                    # [R4_rim 4.4] full-height web at mid-channel on the clockwise side of each bay: from 3.75 to 6.25 mm before the screw's axis. Replaces rim_web_min 6.5
    pocket_ends=(6.65, 8.90),        # [R4_rim 2; rev B] centres of each lightening pocket's two round ends: mm after one screw's axis (bay_len + 2.65), mm before the next (1.10 + 2 x 2.65 + stop_web). 2.572 deg and 3.442 deg
    boss=(4.8, 7.0, 7.0, 0.3, 0.5),  # [R4_rim 3.2; rev B] STADIUM boss on the top ring's underside: width across the channel, length along the screw circle (round ends R2.4 centred 1.10 either side of the screw's axis), height, end chamfer, root radius ALL ROUND (brief 10.15)
    boss_w_tol=(-0.05, 0.0),         # [R4_rim 5; rev B] width 4.80 0 / -0.05: least wall round the thread 0.80
    boss_h_tol=(-0.10, 0.0),         # [R4_rim 4.3] height one-sided
    boss_R_tol=(0.0, 0.1),           # [R4_rim 5; rev B] root radius R0.5 +0.1 / 0
    boss_pad_gap=0.23,               # [R4_rim 4.3] 8.48 - 7.00 - 1.25; 0.18 to 0.48 with the tolerances: the ring always closes on the walls (brief 10.18 item 2: metal on metal)
    thread=("M3-6H", 6.5, 7.3, 2.5, 0.4),   # [R4_rim 3.2] blind thread at the middle of the boss: full thread from the boss end (at least), depth of the 118 deg tap drill's full diameter (at most; = 0.30 inside the plate), tap drill dia (the hole is MODELLED at this size and depth, with its point), lead-in chamfer
    thread_flat_bottom=7.9,          # [R4_rim 4.3; rev B] drawing only: a flat-bottomed hole dia 2.5 is allowed to this depth from the boss end (0.90 inside the plate). Not modelled
    floor_min=0.85,                  # [R4_rim 3.2; rev B] solid metal that must stay between the hole's deepest point and the top ring's seen face (0.95 as modelled; 0.90 with a 1.95 plate)
    engage=(4.62, 4.02),             # [R4_rim 4.3] thread engaged, nominal / least: for the check, not a model input
    tol=dict(circle_d=0.05,          # [R4_rim 5; rev B] drawings: both circles dia 296.30 +-0.05 (holes and countersinks; bosses and threads)
             place_d=0.05,           # each hole, boss and bay end within dia 0.05 of its true place
             csk_on_hole=0.05,       # each countersink concentric with its hole
             channel_face_d=0.05,    # channel faces dia 291.00 and dia 301.60, each +-0.05
             thread_in_boss_d=0.05), # thread concentric with its boss
    torque_Nm=(0.5, 0.4, 0.6),       # [R4_rim 6] target, least, most: "long arm of the key in the screw, turn by the short arm" (est.). Largest screw tension 1,059 N
    s1=dict(opaque=True, sheets=2, sheet_min=(350.0, 350.0), t=2.0, rated_C=200.0),   # [R4_rim 3.4; rev B] pan silicone: opaque (red as modelled, or black), food grade; two sheets, the second is the spare ring
    s1_beads=(129.0, 158.0),         # [R4_rim 6.2 step 7c; rev B] radii of the two RTV108 beads (the middle bead of revision A is gone)
    s1_head_ring=(20.0, 12),         # [R4_rim 6.2 step 7c; rev B] a closed ring of RTV108 of this diameter round each of the 12 paper squares (not modelled)
    head_mask=("baking paper", 12.0),   # [R4_rim 6.2] a 12 mm square over each head before S1 is bonded, so the hex sockets stay clean (not modelled)
)

OVERRIDE = dict(
    boss_r=148.15,                   # [R4_rim 1] was 148.0. Screw and boss circle
    top_hole_pcd=296.30,             # [R4_rim 1] was 296.0 (= 2 x boss_r)
    rim_screw=("M3", 8.0),           # [R4_rim 3.3] was ("M3", 10.0)
    rim_web_min=2.5,                 # [R4_rim 4.4] was 6.5 (the web carried the thread); now the stop web. NOTE: lid_rim.pocket_half_angle() must not be used any more: the pocket's two ends differ (R4["pocket_ends"])
)

SUPERSEDED = {
    "boss_r (lid boss_r)": "screw circle r 148.15, the middle of the channel, so that the top ring's bosses have equal room to both walls [R4_rim 1; brief 10.18 item 2]",
    "csk": "no countersink in the top ring any more; the countersink (dia 6.8) is in the seat ring's underside [R4_rim 4.1; brief 10.18 item 2]. P['top_csk_d'] and P['top_hole_d'] are unused in r4",
}
