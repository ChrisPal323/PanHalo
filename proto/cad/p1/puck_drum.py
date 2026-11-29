"""PanHalo P1 - puck: the lower drum M-FW01 with what is fitted to it: inlet guard M-F01, inlet sleeve M-F02, the
fresh-air sponge ring, the guard's silicone ring, the four column sleeves M-S01 (turned SUS304, made part) and screws (BP-16).

Source: architecture r2 3.2 (outside and air path = CAD V4 deck_profile, drum construction, hooks, seat ribs, guard,
sleeve, seal), brief 10.8 item 2 (the joint), 10.10 item 7 (the column screws clamp through the steel sleeves), 10.11
item 1 (sleeves are made parts), 10.12 (removed: the Hall-board pocket and its thickened deck, the intake-probe rails, the
plug hole and the service channel; the deck is plain there).

Readings made here (INTERFACES "Conflicts found", P-x rows):
  P-2  column clamp through steel [brief 10.10 item 7]: the sleeve (9.0 long) stands 0.2 proud of the deck underside
       (z 10.0 to 19.0) and 0.2 into the drum top's nut slot, whose floor is lowered to z 18.8: the printed span between
       the head and the nut is 8.6, so even at +0.3 print the screw clamps steel only.
  P-3  guard ring: the 0.5 silicone ring lies between the sleeve flange and the guard (FIT-34); the flange top under
       the guard is stepped down to z 9.0 (r 35.8 to 37.0); against the land it stays z 9.5.
  P-4  pips: six at r 35.5 at 0, 60 ... 300 deg.
"""
import os
import sys
from math import cos, degrees, radians, sin, sqrt, tan

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402

from fits import M3  # noqa: E402
from lib import Part, Profile, box, compound, cut_all, cylinder, fuse_all, polar_xy, ring, rot, sector  # noqa: E402
from params import P  # noqa: E402

O, Z = V(0, 0, 0), V(0, 0, 1)
K30 = tan(radians(P["seam_deg"]))
LTV = P["seam_lip_t"] / cos(radians(P["seam_deg"]))       # 1.5 normal = 1.732 vertical

# ---- column clamp (P-2)
SLEEVE = (5.0, 3.2, 9.0)          # M-S01 OD, ID, length (turned SUS304, length +-0.05)
SLEEVE_Z = (10.0, 19.0)           # 0.2 proud of the deck underside (10.2) at the bottom, 0.2 into the nut slot at the top
NUT_SLOT_FLOOR = 18.8             # drum top (P-2: 19.2 in arch 3.2, lowered 0.4)


def t_local(shape, deg):
    """Build at 0 deg (x radial, y along the rim, +y counter-clockwise), then turn to deg."""
    return shape.rotate(O, Z, deg)


def rim_box(r0, r1, t0, t1, z0, z1, deg):
    """Box r0..r1 radial, t0..t1 tangential (mm), at angle deg."""
    return t_local(box(r0, r1, t0, t1, z0, z1), deg)


def drum_profile():
    bt, bz, bR, bw = P["bm"]
    cx, cz = bt + bR, bz
    a = radians(225.0)
    R = P["drum_r"]
    rf = P["seam_floor_r"]
    zlo = lambda r: P["seam_face_z"][0] - (R - r) * K30      # noqa: E731  seam floor (passage surface)
    rw = P["skirt_r_in"]
    pr = Profile("lower drum")
    pr.pt(bt, bz)
    pr.arc((cx + bR * cos(a), cz + bR * sin(a)), (cx, cz - bR))                 # bellmouth, air side R5
    pr.pt(P["deck_recess"][1], P["deck_recess"][2])                             # recess ceiling z 11.0 to r 37.0
    pr.pt(P["deck_land"][0], P["deck_land"][2])                                 # land z 9.5 r 37.0-38.6
    pr.pt(P["deck_land"][1], P["deck_land"][2])
    pr.pt(P["deck_land"][1], P["deck_z0_outer"])                                # deck underside z 10.2
    pr.pt(rw, P["deck_z0_outer"])
    rc, zc = P["skirt_chamfer"]
    pr.pt(rw, zc)                                                               # skirt inner chamfer (60.0, 2.3) -> (61.0, 0.3)
    pr.pt(rc, P["drum_z0"])
    pr.pt(R, P["drum_z0"], 0.25)
    pr.pt(R, P["seam_face_z"][0], P["up14"]["seam_lip_R"])                      # lower seam lip, R0.3 [audit L-10] (was a sharp 60 deg edge)
    pr.pt(rf, zlo(rf))
    pr.pt(rf, zlo(rf) - LTV)
    pr.pt(rw, zlo(rw) - LTV)
    pr.pt(rw, P["deck_top"][1][2])                                              # wall inner face r 60.0 down to the deck top
    pr.pt(P["deck_top"][1][0], P["deck_top"][1][2])
    pr.pt(P["deck_top"][0][1], P["deck_top"][0][2])
    pr.pt(cx, cz - bR + bw)
    pr.arc((cx + (bR - bw) * cos(a), cz + (bR - bw) * sin(a)), (bt + bw, bz))   # bellmouth, chamber side R4
    return pr


def build_lower_drum():
    pr = drum_profile()
    body = pr.revolve()
    adds = []
    h = P["hooks"]
    for ang in h["angles"]:                                                    # bayonet hooks (locked: centred on the lugs)
        foot = sector(h["foot_r"][0], h["foot_r"][1], h["foot_z"][0], h["foot_z"][1], ang, h["deg"])
        leg = sector(h["leg_r"][0], h["leg_r"][1], h["foot_z"][0], P["deck_z0_outer"] + 0.05, ang, h["deg"])
        tooth = sector(h["tooth_r"], h["leg_r"][0] + 0.05, h["tooth_z"][0], h["tooth_z"][1], ang, 6.0)
        bump = sector(h["foot_r"][0] + 0.5, h["leg_r"][0], h["foot_z"][1] - 0.05, h["foot_z"][1] + 0.2, ang - h["deg"] / 2 + 0.75, 1.5)   # detent, CW end
        adds += [foot, leg, tooth, bump]
    angs, rt, (rr0, rr1), rz0 = P["seat_ribs"]
    for ang in angs:
        adds.append(rim_box(rr0, rr1, -rt / 2, rt / 2, rz0, P["deck_z0_outer"] + 0.05, ang))
    n, pd, pr_ = P["guard_pips"]
    for i in range(n):
        x, y = polar_xy(pr_, 60.0 * i)
        adds.append(cylinder(pd / 2, P["guard_z"][1] + P["contact_gap"], P["deck_recess"][2] + 0.05, x, y))
    sn = P["up14"]["snap"]                                                     # three snap hooks for the inlet sleeve's flange [audit G-6]:
    (lr0, lr1), (sz0, sz1), sw, sc = sn["leg_r"], sn["z"], sn["w"], sn["chamfer"]   # leg 1.1 thick and 0.6 clear of the land's step, catch 0.6 tall
    for ang in (60.0, 180.0, 300.0):                                           # with a lead-in chamfer; the sleeve's ring gives (0.2 % strain), not the hook
        hook = fuse_all(rim_box(lr0, lr1, -sw / 2, sw / 2, sz0, P["deck_z0_outer"] + 0.05, 0.0),
                        [rim_box(sn["catch_r"], lr0 + 0.05, -sw / 2, sw / 2, sz0, sz1, 0.0)])
        w_ = cq.Wire.makePolygon([V(sn["catch_r"] - 0.2, -sw / 2 - 0.2, sz0 - 0.2), V(sn["catch_r"] + sc, -sw / 2 - 0.2, sz0 - 0.2),
                                  V(sn["catch_r"] - 0.2, -sw / 2 - 0.2, sz0 + sc)], close=True)
        hook = hook.cut(cq.Solid.extrudeLinear(w_, [], V(0, sw + 0.4, 0)))
        adds.append(t_local(hook, ang))
    c = P["cols"]
    for ang in c["angles"]:                                                    # column stubs dia 8 to the joint face z 17.0
        x, y = polar_xy(c["r"], ang)
        adds.append(cylinder(c["stub_d"] / 2, P["deck_top"][1][2] - 0.05, c["split_z"], x, y))
    body = fuse_all(body, adds)
    cuts = []
    for ang in c["angles"]:
        x, y = polar_xy(c["r"], ang)
        cuts.append(cylinder(c["hole_d"] / 2, P["deck_z0_outer"] - 1.5, c["split_z"] + 0.5, x, y))
    body = cut_all(body, cuts)
    return body, pr


def build_guard():
    d, t = P["guard_d"], P["guard_t"]
    z0, z1 = P["guard_z"]
    disc = cylinder(d / 2, z0, z1)
    rf0, rf1, hf, pf = P["guard_fine"]
    hc, pc = P["guard_coarse"]
    # P-6: one hole size all over, dia 2.4 on a 2.9 hex pitch (web 0.5 = the sheet), hole edges inside r 35.5, clear of
    # the six pips: 2312 mm2 open inside r 35.5 (the definition's mix of 4 / 4.8 and 2.4 / 3.0 packs to 2172 as drawn,
    # 2364 ideally; V4's 63 % field 2424). Every hole meets the 2.5 rule, so a magnet cannot pass anywhere.
    pitch, redge = 2.9, 35.5
    pips = [polar_xy(P["guard_pips"][2], 60.0 * i) for i in range(P["guard_pips"][0])]
    holes = []
    n = int(d / 2 / pitch) + 2
    for i in range(-n, n + 1):
        for j in range(-n, n + 1):
            x = pitch * (i + 0.5 * (j % 2))
            y = pitch * 0.8660254 * j
            if sqrt(x * x + y * y) > redge - hf / 2:
                continue
            if any(sqrt((x - a) ** 2 + (y - b) ** 2) < P["guard_pips"][1] / 2 + hf / 2 + 0.5 for a, b in pips):
                continue
            holes.append(cylinder(hf / 2, z0 - 0.1, z1 + 0.1, x, y))
    g = disc.cut(compound(holes))
    return g, disc, len(holes)


def build_sleeve():
    (fr0, fr1), (fz0, fz1) = P["sleeve_flange"]
    (tr0, tr1), (tz0, tz1) = P["sleeve_tube"]
    lr = P["deck_land"][0]
    pr = Profile("inlet sleeve").pt(tr0, tz0).pt(tr1, tz0).pt(tr1, fz0).pt(fr1, fz0).pt(fr1, fz1 - P["contact_gap"])
    pr.pt(lr + 0.03, fz1 - P["contact_gap"]).pt(lr + 0.03, fz1 - 0.5).pt(tr0, fz1 - 0.5)                  # P-3: top z 9.0 under the guard
    return pr.revolve(), pr


def build(Pp=None):
    parts = []
    drum, pr = build_lower_drum()
    parts.append(Part("M-FW01", "lower-drum", "Lower drum: skirt, deck, bellmouth, seam floor with the sharp lip, 3 hooks with teeth and detents, "
                      "3 seat ribs, guard recess with 6 pips, 3 snap hooks (leg 1.1, catch 0.6 with a lead-in), 4 column stubs dia 8 (holes 5.3) for the steel sleeves", "puck", "MJF", "MJF PA12, black, matte as printed",
                      shape=drum, density=P["rho"]["PA12"], profiles=[pr], asm_step="D5", asm_dir=(0, 0, 1), asm_with="drum", owner="puck",
                      rules=dict(wall=1.0, hole=P["cols"]["hole_d"]),
                      notes="Outside and air path = CAD V4. Column faces flat within 0.2. Guard recess r 37.0. Readings P-2 to P-4."))
    g, gdisc, nh = build_guard()
    parts.append(Part("M-F01", "inlet-guard", "Inlet guard dia 73.3 x 0.5, %d holes dia 2.4 on a 2.9 hex pitch inside r 35.5 (P-6)" % nh,
                      "puck", "SHEET", "304 stainless 0.5, laser cut, deburred", shape=g, density=P["rho"]["SS"], envelope=gdisc.cut(cylinder(0.01, 0, 20)) if False else None,
                      asm_step="D1", asm_dir=(0, 0, 1), asm_with="drum", owner="puck", rules=dict(hole=P["guard_fine"][2], wall=0.5)))
    sl, spr = build_sleeve()
    parts.append(Part("M-F02", "inlet-sleeve", "Inlet sleeve: flange r 35.8-38.5 (top z 9.0 under the guard, 9.5 at the land), tube r 35.8-37.0 to its foot z 5.9",
                      "puck", "MJF", "MJF PA12, black", shape=sl, density=P["rho"]["PA12"], profiles=[spr], asm_step="D1", asm_dir=(0, 0, 1),
                      asm_with="drum", owner="puck", rules=dict(wall=1.0)))
    zr = P["well_z"] if "well_z" in P else P["hub_top_z"]
    gap = P["contact_gap"]
    parts.append(Part("BP-42", "seal-ring", "Fresh-air seal: silicone sponge ring r 35.5-37.0 under the sleeve's foot, 3.2 sheet squeezed to 2.2 (31 %)",
                      "puck", "CUT", "closed-cell silicone sponge (2.4 / 3.2 / 4.0 chosen at D1)", shape=ring(P["seal_r"][0], P["seal_r"][1], zr + gap, P["sleeve_tube"][1][0] - gap),
                      density=P["rho"]["SIL_SPONGE"], asm_step="D1", asm_with="drum", owner="puck", bought=True))
    parts.append(Part("BP-57", "guard-ring", "Silicone ring 0.5 under the guard's rim on the sleeve flange (r 35.8-36.6)", "puck", "CUT", "solid silicone 0.5",
                      shape=ring(P["sleeve_tube"][0][0] + 0.05, 36.6, P["sleeve_flange"][1][1] - 0.5 + gap, P["guard_z"][0] - gap),
                      density=P["rho"]["SIL"], asm_step="D1", asm_with="drum", owner="puck", bought=True))
    c = P["cols"]
    sleeves, screws = [], []
    for ang in c["angles"]:
        x, y = polar_xy(c["r"], ang)
        sleeves.append(cylinder(SLEEVE[0] / 2, SLEEVE_Z[0], SLEEVE_Z[1], x, y).cut(cylinder(SLEEVE[1] / 2, SLEEVE_Z[0] - 1, SLEEVE_Z[1] + 1, x, y)))
        screws.append(M3.screw_solid("button", 12.0, x, y, SLEEVE_Z[0], up=True))
    parts.append(Part("M-S01", "column-sleeve", "Column sleeve dia 5.0 x 9.0, bore 3.2 (x4 in the drum's columns, z 10.0-19.0): the clamp runs through steel",
                      "puck", "CNC_STEEL", "stainless steel SUS304, no finish (as machined, deburred)", shape=compound(sleeves), density=P["rho"]["SS"],
                      asm_step="D5", asm_with="drum", owner="puck", qty=4, level="real", rules=dict(wall=0.9, hole=3.2),
                      notes="Length 9.00 +-0.05 (the clamp, P-2); OD 5.0 and bore 3.2 ISO 2768-m; both ends square and deburred. Brief 10.11 item 1."))
    parts.append(Part("BP-16", "column-screws", "4 x M3 x 12 button head ISO 7380 from below, head on the sleeve", "puck", "BOUGHT", "A2 stainless",
                      shape=compound(screws), fixed_mass=4 * M3.mass("button", 12.0), asm_step="D5", asm_with="drum", owner="puck", bought=True, qty=4))
    one = cylinder(SLEEVE[0] / 2, 0.0, SLEEVE[2]).cut(cylinder(SLEEVE[1] / 2, -1.0, SLEEVE[2] + 1.0))   # one sleeve in its own frame (STEP, drawing)
    return parts, dict(guard_holes=nh, part_frame={"M-S01:column-sleeve": one})


if __name__ == "__main__":
    ps, D = build()
    for p in ps:
        bb = p.shape.BoundingBox()
        print("%-7s %-16s valid %s %6.2f g  r<=%.1f z %.2f..%.2f" % (p.pn, p.name, p.shape.isValid(), p.mass(), max(bb.xmax, bb.ymax), bb.zmin, bb.zmax))
    print(D)
