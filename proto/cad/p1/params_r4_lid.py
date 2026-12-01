"""PanHalo P1, round r4 (brief 10.15 to 10.22): the filter cartridge's parameters (lower lid: cartridge, basket, their tools). Owner: the cartridge model engineer ONLY.
Definition: proto/docs/r4/R4_cartridge.md Revision B (closed), its parameter block 10.2 (copied below as it stands), and the
lead's rulings 10.29, 10.32 item 7 and 10.34 item 3 (added at the end of R4, each marked with its ruling).

params.py merges this file into P after its own table:
  P["r4_lid"] = R4          the new values of round r4 (every value with a comment naming its reason)
  P.update(OVERRIDE)         r3 keys of P whose value changes in r4 (key -> new value)
  SUPERSEDED.update(...)     labels of params.check_sources() that r4 changes on purpose (label -> reason), so that the
                             comparison with the r2/r3 definitions' numbers skips them
"""
KEY = "r4_lid"

R4 = {
    "revision": "B",                       # [R4_cartridge.md, Revision B, closed 30 Nov 2026; brief 10.34]
    # ---- frame M-C10 (MJF PA12, natural grey). r from the axis, z in the lid frame, cap locked, mm. Revision B (closed)
    "c10_ring_r": (67.2, 68.4),            # ring wall, inner and outer radius (wall 1.2)
    "c10_ring_z": (-31.0, -21.4),          # ring wall bottom and top; the top is the up stop, 0.40 under the cap's roof z -21.0
    "c10_flange_r": 72.5,                  # flange outer radius (basket bore 73.65: 1.15 cold, 0.16 worst hot)
    "c10_flange_z": (-31.0, -29.5),        # flange 1.5 thick; its underside lies on the basket's ledge (top z -31.05); NO rim on it
    "c10_rib_up": (69.0, -22.8, -21.8),    # upper lip rib: outer radius, z bottom, z top (top 0.4 under the ring top: hot it must not be the up stop)
    "c10_rib_lo": (69.0, -24.7, -23.7),    # lower lip rib: outer radius, z bottom, z top; outer top edge R0.4 (the lip's hinge, z -23.7)
    "c10_groove": (68.4, -23.7, -22.8),    # lip groove: bottom radius, z range (0.9 wide)
    "c10_pot_bead": ((-29.6, -28.4), (-24.2, -23.0), 0.6),  # two beads on the ring's bore: z ranges, height 0.6; 45 degree flanks
    "c10_web_r": (64.5, 67.25),            # the spokes' roots inside the potting ring
    "c10_web_w": 8.0,                      # web width (tangential)
    "c10_web_top_z": (-21.0, -21.4),       # web top inside r 66.6, and outside it (level with the ring top)
    "c10_spoke_ang": (0.0, 120.0, 240.0),  # three spokes; the pack's folds run parallel to the 0 degree spoke
    "c10_spoke_w": (2.0, 8.0),             # spoke width from the cup to r 50, and at r 64.5 to 66.6 (linear between r 50 and 64.5)
    "c10_spoke_gap_cap": 1.0,              # spoke top below the cap's underside, everywhere outside the chimney
    "c10_spoke_r_out": 66.6,               # outer end of the raised part (cap wall at r 67.6)
    "c10_spoke_under": ((66.6, -21.0), (45.0, -21.0), (45.0, -20.25), (33.25, -20.25)),  # underside: on the fold tips, step R0.5 at r 45, 0.75 above the tips to the cup
    "c10_spoke_foot": ((33.25, -18.75), (29.5, -13.75)),  # foot under the cup's floor: underside line; top z -13.75 (as Rev A)
    "c10_cup_r": (32.25, 33.25),           # cup wall (1.0); chimney bore 33.75: 0.50 cold, 0.26 hot
    "c10_cup_z": (-13.75, 4.95),           # cup bottom at the chimney's mouth; top 0.80 under the plug stops z 5.75
    "c10_cup_chamfer": 0.6,                # 45 degree chamfer on the cup's outer top edge (lead-in 1.1 a side with the gap)
    "c10_floor_t": 1.0,                    # floor grid thickness (z -13.75 to -12.75)
    "c10_floor_rings": ((10.0, 11.2), (21.0, 22.2)),  # floor grid rings
    "c10_floor_hub_d": 8.0,                # floor grid hub
    "c10_floor_bars": ((2.0, (0.0, 120.0, 240.0)), (1.2, (60.0, 180.0, 300.0))),  # bar width, angles
    "c10_top_notch": (5.6, 1.2, (60.0, 180.0, 300.0)),  # notches in the cup's top edge for M-C11's tabs: width, depth, angles
    "c10_tab_r": (67.0, 69.4),             # finger tabs: a revolved arc r 67.0 to 69.4 (2.4 thick). r4 corrections (cart_check F1, audit CG-4,
                                           # brief 10.39 item 2): was a flat plate r 67.0 to 69.5 whose ends reached r 69.85 with a sharp outer root
    "c10_tab_len": 20.0,                   # arc length at the tab's outer face (was 14.0): pull x 3 9.4 MPa (was 12.7), pinch x 3 6.7 MPa (cart_check F1 calc)
    "c10_tab_edge": (0.3, 0.2),            # edge breaks: free edges of tab and hook R0.3; the hook's top inner edge (the fingernail pulls on it) R0.2 (cart_check F7)
    "c10_tab_z": -35.3,                    # lower end (4.3 proud of the flange face); basket 1.0 or more below
    "c10_tab_ang": (90.0, 270.0),          # two tabs
    "c10_hook": (65.5, -35.3, -33.3),      # hook lip at each tab's free end: inner radius, z range (2.0 thick, 1.5 proud inward); fingernail room 2.3 above it
    "c10_root_R": 0.5,                     # radius at the roots of webs, spokes (both ends and the step), tabs and hooks
    # ---- top grid M-C11
    "c11_z": (3.75, 4.95),                 # 1.2 thick, flush with the cup's top
    "c11_ring_r": (30.4, 32.0),            # outer ring; outside dia 64.0 is the cutting template for the cloth discs
    "c11_ring2_r": (15.0, 16.2),           # inner ring
    "c11_hub_d": 8.0,                      # hub
    "c11_bar_w": 1.5,                      # three bars at 0, 120, 240
    "c11_tab": (5.0, 33.0, (60.0, 180.0, 300.0)),  # tabs: width, outer radius, angles
    # ---- lip washer G11 (0.8 silicone sheet, purchase line 10)
    "g11_cut_d": (134.0, 140.5),           # as cut: inside dia, outside dia (template M-X08)
    "g11_r_fitted": (68.4, 71.6),          # as fitted, stretched 2.1 % on the groove bottom: inner and outer radius (flat, before the bore folds it)
    "g11_t": 0.8,                          # sheet thickness (0.70 to 0.90 measured in r2; 0.98 at most)
    "g11_z": (-23.7, -22.9),               # lies on the lower rib's top, in the groove
    # ---- pack BP-05 and carbon BP-06
    "pack_r": 67.0,                        # pack dia 134.0 (r3: 69.0)
    "pack_z": (-31.0, -21.0),              # 10 deep; fold tips touch the spokes at z -21.0
    "pleat": (45, 3.0, 0.45),              # pleats, pitch, media thickness (product media 0.6); folds parallel to the 0 degree spoke
    "pack_pot_w": 2.55,                    # potting ring reaches this far into the pack (r 64.45). r4 corrections: 0.05 past the webs' arc face r 64.5
                                           # (definition 2.5), so that the potting's edge and the web's face are not one surface (OCC booleans of the
                                           # lid-placed pack and frame failed on it); the use file's "2.5 mm in from the wall" stays (hand-made, +-0.5)
    "pack_web_notch": (9.0, 3.0),          # three notches in the pack's edge for the webs: width, depth (r4 corrections: the notch's bottom is an arc
                                           # r 64.0, cut along M-X01's arc, so it stands 0.5 off the web's arc face everywhere)
    "pack_notch_pot": (63.5, 11.0),        # potting fills each notch: from r 63.5, 11 wide, full depth, round the web (cart_check F3: the open
                                           # strip r 64.0 to 64.5 at each web let dirty air past the media; 0.33 cm2 of open face, 0.25 %)
    "pack_beads_dirty": (30.0, 2.5, 1.0),  # two beads across the folds at x = +-30 on the dirty face: x, width, height
    "pack_beads_clean": (13.0, 2.0, 1.0),  # two beads across the folds at x = +-13 on the clean face: x, width, height at most
    "carbon_r": 32.0,                      # honeycomb dia 64.0 (cloth discs dia 64.0)
    "carbon_z": (-12.25, 3.25),            # 15.5 high between two 0.5 cloth discs (clear height 16.5: z -12.75 to 3.75)
    "carbon_disc_t": 0.5,                  # 40-mesh stainless cloth disc on each face
    # ---- deleted in r4: frame_r, frame_z, frame_flange, frame_band_groove, comb, comb_slot (M-C04); g7; g8, g8_t; honey as a plug;
    #      Rev A's rim and notch keys (flange rim, basket notch): the basket M-K01 stays r3 but for the hook band of brief 10.34 item 3

    # ---- added by the lead's rulings (not in the definition's block)
    # cap M-C01: the one change (brief 10.32 item 7; R4_joint.md rev B, risk R9): a lead-in on the chimney's top OUTER edge, so that
    # the drum's pilot sleeve (mouth r 36.3, 0.5 chamfer) cannot catch on it while the drum is lowered off centre (1.5 of play there).
    # Read as a drawing chamfer "1.0 x 30 deg": 1.0 along the axis, 30 deg to the axis, so 0.577 in radius (top land r 33.75 to 34.67)
    "cap_chim_lead": (1.0, 30.0),          # axial length, angle to the axis (deg)
    # cap M-C01, r4 corrections (audit CG-1, brief 10.39 item 1): the skirt hung on the body through a neck 0.56 thick (rule 0.8).
    # Metal added on the outside only: the body's outer face between the flat (z -20.4) and the pad ledge (z -21.4) moves from
    # r 71.2 to r 71.5 (root R0.5 kept): neck 0.82. The pads S4 move 0.3 outward with it (OVERRIDE s4_pads). The roof (0.60 between the
    # flat z -20.4, the nozzle ring's down stop, and the frame's up-stop roof z -21.0) cannot grow on the outside: r3 shape kept,
    # drawing and order remark "ring section 0.60 between the roof and the flat: confirm" (10.39 item 1, last sentence)
    "cap_neck_r": 71.5,                    # outer face of the cap's body under the flat (r3 71.2)
    # basket M-K01: a turned hook band on the outside of the rim (brief 10.34 item 3; R4_cart_closing.md 2 item 3 option b;
    # hands review F5): a fingernail pulls against its upper edge instead of by friction. 2 wide, 0.65 proud, its top 3.0 under
    # the cap's shoulder (z -22.2): z -25.2 to -27.2, r 74.65 to 75.30 (inside the cap flange's r 75.5 seen from below)
    "bk_hook_band": (0.65, 2.0, 3.0, 0.2), # proud, width (axial), its top below the cap's shoulder z -22.2, edge break of its lower edges
    # ---- tools of the cartridge (R4_cartridge.md 10.1; use file 3.1, 3.5, 3.6, 3.8)
    "x01": dict(d=134.0, t=3.0, notch=(9.0, 3.0), notch_ang=(0.0, 120.0, 240.0), sight=(13.0, 0.6, 0.6)),   # disc guide, home FDM: dia, thickness, the three 9 x 3 notches that give the pack its notches (the use file's "tongues"), sight lines x = +-13 (width, depth, grooves on the top face, parallel to the folds' cross direction)
    "x02c": dict(ring=(67.6, 72.5), z_on=-29.5, h=3.0, bar_w=3.0, slots=(30.0, 2.5), tab_clear=1.0),   # holding comb: a ring on the frame's flange (r, sits on the flange's face z -29.5, 3 high), two bars into the folds' dirty side, two stencil slots 2.5 wide at x = +-30, cut-outs round the two tabs with 1.0 of room
    "x08": dict(d=(134.0, 140.5), t=3.0),  # lip template, home FDM: one ring, inside and outside dia of the lip
    "x09": dict(r=(67.3, 68.3), h=32.0, base_d=160.0, base_t=3.0),   # potting stand, home FDM: tube (carries the ring's top face), height, base plate
}

OVERRIDE = dict(
    pack_r=67.0,                           # [R4_cartridge 6.1; brief 10.29 item 1] was 69.0 (dia 138)
    pleat=(45, 3.0, 0.45),                 # [R4_cartridge 6.1; closing G F7] was (46, 3.0, 0.45)
    honey=(32.0, -12.25, 3.25),            # [R4_cartridge 6.2; brief 10.34 item 5 b] the carbon is the honeycomb disc dia 64.0 x 15.5 in the cup (was the plug dia 66, z -13.75 to 5.75)
    cap_ledge=(-21.4, (71.5, 75.5)),       # [audit CG-1; brief 10.39 item 1] the pad ledge starts at the cap's thicker neck (r3 71.2)
    cap_flat=(-20.4, (68.8, 71.5)),        # [audit CG-1; brief 10.39 item 1] the flat (nozzle ring's down stop) ends at r 71.5 (r3 71.2)
    s4_pads=(6, 8.0, 73.6, 0.0, 1.0),      # [audit CG-1] pads 0.3 further out on the ledge (r3 73.3): clear of the neck's R0.5 root (tangent at r 72.0)
)

SUPERSEDED = {
    "pack_r (lid pack_r)": "pleat pack dia 134 (r3 138): printed nylon ring grows 0.5 more in radius than the aluminium skirt [R4_cartridge 6.1; brief 10.29 item 1]",
    "pleats": "45 pleats at 3.0 (r3 46) for the dia 134 pack [R4_cartridge 6.1; closing note G F7]",
    "carbon": "honeycomb disc dia 64.0 x 15.5 in the frame's cup between two cloth discs (r3 plug dia 66 x 19.5 in a wrap) [R4_cartridge 6.2; brief 10.29 item 4, 10.34 item 5]",
    "ledge": "pad ledge from r 71.5 (r3 71.2): the cap's neck under the shoulder thickened on the outside to 0.82 [audit CG-1; brief 10.39 item 1]",
    "pads": "pads S4 on r 73.6 (r3 73.3), clear of the thicker neck's root [audit CG-1; brief 10.39 item 1]",
}

# ---- brief 10.48 item 3 (final check F6, 1 December 2026): the frame's lower lip rib is 1.1 thick (was 1.0): under its R0.4 hinge
# round the wall read 0.96 at r 68.8 (MJF rule 1.0). Its top (the lip's hinge, z -23.7), the groove and the upper rib stay; the rib's
# underside moves 0.1 down (z -24.8)
R4["c10_rib_lo"] = (69.0, -24.8, -23.7)
