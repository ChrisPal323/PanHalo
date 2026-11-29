"""PanHalo P1 - puck: the drum top with the neck M-T01 (one MJF part) and what is fitted to it: the column nuts, the
collar nuts, the four sponge pads on the pilasters.

Source: architecture r2 3.2 (top skin, cap band, seam roof, column heads), 3.5 (neck, collar, nut bosses, pilasters, key,
crush ribs). Brief 10.12 removes the service channel (upper half and lip), the skin hole, the cable groove with its ridges,
the neck's cable hole and the exhaust-probe rails: the top skin is clean and the neck wall is closed.
Reading P-2 (puck_drum): the column nut slot floor is z 18.8 (arch 19.2) so that the steel sleeve carries the clamp.
"""
import os
import sys
from math import atan2, cos, degrees, radians, sin, sqrt, tan

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402

from fits import M3  # noqa: E402
from lib import Part, Profile, box, compound, cut_all, cylinder, fuse_all, polar_xy, rot, sector  # noqa: E402
from params import P, skin_under  # noqa: E402
from puck_drum import NUT_SLOT_FLOOR, SLEEVE_Z, rim_box  # noqa: E402

O, Z = V(0, 0, 0), V(0, 0, 1)
K30 = tan(radians(P["seam_deg"]))
RC = 57.5 ** 2 / (2 * P["crown"])


SKIN_RELIEF = (26.2, 40.8, 25.56)   # [REVIEW R-3] r from, r to, flat underside z of the relief over the wheel


def top_z(r):
    """Top surface of the crowned skin (z 27.0 at the axis' extension, 26.5 at r 57.5) [arch 3.2; V4 crown]."""
    return P["drum_top_z"] - r * r / (2 * RC)


def top_profile():
    R, Re = P["drum_r"], P["edge_R"]
    zu = P["seam_face_z"][1]
    zup = lambda r: zu - (R - r) * K30                       # noqa: E731  seam roof (passage surface)
    rs = 57.5
    czr = top_z(rs) - Re
    x0 = rs + sqrt(Re * Re - (zu - czr) ** 2)
    a0 = atan2(zu - czr, x0 - rs)
    am = 0.5 * (a0 + radians(90))
    rn, rb = P["neck"][0], P["neck"][1]
    fr = P["neck_fillet"]
    zf = top_z(rn + fr)
    ro, zco, zct, (zc0, zc1) = P["collar"]
    r_open = P["hat_skin_hole"][0] / 2
    pr = Profile("drum top")
    pr.pt(x0, zup(x0))
    pr.arc((rs + Re * cos(am), czr + Re * sin(am)), (rs, top_z(rs)))           # R4 top edge
    pr.arc((45.0, top_z(45.0)), (rn + fr, zf))                                 # crown
    a = radians(225.0)
    pr.arc((rn + fr + fr * cos(a), zf + fr + fr * sin(a)), (rn, zf + fr))      # R5 fillet at the neck's foot
    pr.pt(rn, zc0)                                                             # neck outside to the collar's cone
    pr.pt(zco, zc1)                                                            # collar underside cone (r 28, z 33) -> (35, 35)
    pr.pt(zco, zct - 0.4)
    pr.arc((zco - 0.4 + 0.4 * cos(radians(45)), zct - 0.4 + 0.4 * sin(radians(45))), (zco - 0.4, zct))   # R0.4 on the collar's top edge
    pr.pt(rb, zct)                                                             # collar top z 37.0 to the bore
    pr.pt(rb, P["hat_flange"][1][1])                                           # bore dia 52.0 down to z 27.0
    pr.pt(r_open, P["hat_flange"][1][1])                                       # opening dia 52.4 for the hat flange
    pr.pt(r_open, skin_under(r_open))
    pr.arc((40.0, skin_under(40.0)), (P["cap_band"][0], skin_under(P["cap_band"][0])))   # skin underside 1.5 under the crown
    pr.pt(P["cap_band"][0], zup(P["cap_band"][0]) + P["seam_lip_t"] / cos(radians(P["seam_deg"])))
    rf = P["seam_floor_r"]
    pr.pt(rf, zup(rf) + P["seam_lip_t"] / cos(radians(P["seam_deg"])))
    pr.pt(rf, zup(rf))
    return pr


def build_top():
    pr = top_profile()
    body = pr.revolve()
    adds, cuts = [], []
    c = P["cols"]
    hr, ht, hz0, hz1 = c["head"]
    for ang in c["angles"]:                                                    # columns: dia 8 from the skin, head 8.4 x 8.65 z 17.0-22.7
        x, y = polar_xy(c["r"], ang)
        adds.append(cylinder(c["stub_d"] / 2, hz1 - 0.05, skin_under(c["r"] + 4.0) + 0.3, x, y))
        adds.append(rim_box(c["r"] - hr / 2, c["r"] + hr / 2, -ht / 2, ht / 2, hz0, hz1, ang))
    # collar nut bosses dia 9 at (+-16, +-26.5), down to z 32.5, trimmed at the collar edge
    xy, bd, bz0, af, depth, roof, hole = P["collar_nuts"]
    ro = P["collar"][1]
    for x, y in xy:
        adds.append(cylinder(bd / 2, bz0, P["collar"][3][0] + 1.5, x, y).intersect(cylinder(ro, bz0 - 1, 40.0)))
    # pilasters r 24.2-26.0, z 27.0-28.6, 16 deg long
    angs, dl, (pr0, pr1), (pz0, pz1), _ = P["pilasters"]
    for a in angs:
        adds.append(sector(pr0, pr1 + 0.05, pz0, pz1, a, dl))
    # key for the hat at 180 deg and three crush ribs in the opening (class R, 0.4 proud x 1.0)
    kw, kp, ka = P["hat_key"]
    r_open = P["hat_skin_hole"][0] / 2
    adds.append(rim_box(r_open - kp, r_open + 0.05, -kw / 2, kw / 2, P["hat_flange"][1][0], P["hat_flange"][1][1], ka))
    _, nrib, prd, rw = P["hat_skin_hole"]
    for a in (0.0, 120.0, 240.0):
        adds.append(rim_box(r_open - prd, r_open + 0.05, -rw / 2, rw / 2, max(skin_under(r_open) + 0.05, SKIN_RELIEF[2]), P["hat_flange"][1][1], a))   # [REVIEW R-3] ribs start at the relief
    body = fuse_all(body, adds)
    for ang in c["angles"]:
        x, y = polar_xy(c["r"], ang)
        cuts.append(cylinder(c["hole_d"] / 2, c["split_z"] - 0.5, NUT_SLOT_FLOOR, x, y))
        cuts.append(cylinder(c["screw_hole"][0] / 2, NUT_SLOT_FLOOR, c["screw_hole"][1], x, y))
        nut_af = M3.nut_pocket_af("MJF")
        slot = cq.Workplane("XY").workplane(offset=NUT_SLOT_FLOOR).polygon(6, nut_af / 0.8660254).extrude(2.7).val()
        slot = slot.fuse(box(-nut_af / 2, nut_af / 2, 0.0, 6.0, NUT_SLOT_FLOOR, NUT_SLOT_FLOOR + 2.7))   # open along +t (counter-clockwise side)
        slot = slot.rotate(O, Z, 90.0)                                       # local: hex across flats along t -> radial wall 1.3
        cuts.append(slot.rotate(O, Z, 0.0).translate(V(0, 0, 0)).rotate(O, Z, -90.0).rotate(O, Z, 0.0) if False else
                    box(-nut_af / 2, nut_af / 2, -nut_af * 0.577, 6.0, NUT_SLOT_FLOOR, NUT_SLOT_FLOOR + 2.7).translate(V(c["r"], 0, 0)).rotate(O, Z, ang))
    for x, y in xy:                                                            # collar nut pockets (AF 5.8, 2.9 deep) and dia 3.5 holes
        cuts.append(cq.Workplane("XY").workplane(offset=bz0 - 0.01).center(x, y).polygon(6, af / 0.8660254).extrude(depth + 0.01).val())   # AF 5.8 x 2.9 [arch 3.5]
        cuts.append(cylinder(hole / 2, bz0 - 1.0, P["collar"][2] + 1.0, x, y))
    # [REVIEW R-3] relief 0.30 deep in the skin's underside over the wheel's back plate (r 26.2 to 40.8, flat at z 25.56):
    # the back plate to the skin was 1.16 nominal, 0.06 at the definition's worst stack (1.10); the founder's rule is
    # 0.3 or more at the worst. With the relief: 1.46 nominal, 0.36 at the worst. Skin left 1.20 at r 40 (MJF wall >= 1.0).
    cuts.append(cylinder(SKIN_RELIEF[1], SKIN_RELIEF[2] - 1.0, SKIN_RELIEF[2]).cut(cylinder(SKIN_RELIEF[0], SKIN_RELIEF[2] - 2.0, SKIN_RELIEF[2] + 1.0)))
    body = cut_all(body, cuts)
    # LOCK arrow, raised 0.3, on the skin at 255 deg (the cook's side, clockwise arrow)
    arrow = _lock_arrow()
    if arrow is not None:
        body = fuse_all(body, [arrow])
    return body, pr


def _under_offset(dz):
    """Solid between the skin's top surface and dz above it (for features that follow the crown)."""
    return Profile("crown band").pt(0.0, top_z(0.0) - 0.05).pt(58.0, top_z(58.0) - 0.05).pt(58.0, top_z(58.0) + dz).pt(0.0, top_z(0.0) + dz).revolve()


def _lock_arrow():
    try:
        h, t = P["lock_text"]
        r = 46.0
        a = 252.0
        zt = top_z(r) - 0.05
        txt = cq.Workplane("XY").workplane(offset=zt).text("LOCK", h, t + 0.05, halign="center", valign="center", kind="bold").val()
        txt = txt.rotate(O, Z, a + 90.0 + 180.0).translate(V(*polar_xy(r, a), 0))
        # arrow: an arc along r 51 from 262 to 242 deg with a head at its clockwise end
        shaft = sector(50.6, 51.4, zt, zt + t + 0.05, 252.0, 16.0)
        x1, y1 = polar_xy(51.0, 244.0)
        head = cq.Workplane("XY").workplane(offset=zt).polyline([(0, -1.6), (0, 1.6), (-2.6, 0)]).close().extrude(t + 0.05).val()
        head = head.rotate(O, Z, 244.0 - 90.0 + 180.0).translate(V(x1, y1, 0))
        return fuse_all(txt, [shaft, head]).intersect(_under_offset(t))
    except Exception as e:  # noqa
        print("LOCK text not made:", e)
        return None


def build(Pp=None):
    parts = []
    top, pr = build_top()
    parts.append(Part("M-T01", "drum-top", "Drum top with the neck: crowned skin 1.5 with the R4 edge, R5 at the neck's foot, cap band, seam roof, "
                      "4 column heads with nut slots, neck dia 56 x 10 (closed wall), collar with 4 nut bosses, 4 pilasters, key, 3 crush ribs, "
                      "clean top skin with the raised LOCK arrow; 0.30 relief in the skin's underside over the wheel (r 26.2-40.8, flat z 25.56, skin 1.20 at r 40) [REVIEW R-3]",
                      "puck", "MJF", "MJF PA12, black, matte", shape=top, density=P["rho"]["PA12"], profiles=[pr], asm_step="D5",
                      asm_dir=(0, 0, -1), asm_with="drum-top", owner="puck", rules=dict(wall=1.2, hole=3.5),
                      notes="Opening dia 52.4 with 3 crush ribs (class R) for the hat flange; key 3.0 in the hat's 3.8 notch; neck bore dia 52.0. Nut slot floor z 18.8 (P-2)."))
    c = P["cols"]
    nuts = []
    for ang in c["angles"]:
        x, y = polar_xy(c["r"], ang)
        nuts.append(M3.nut_solid(x, y, SLEEVE_Z[1]).rotate(V(x, y, 0), V(x, y, 1), ang + 30.0))   # flats radial (1.3 walls)
    parts.append(Part("BP-18", "column-nuts", "4 x M3 hex nuts in the column heads, seated on the sleeve tops (z 19.0-21.4)", "puck", "BOUGHT", "A2",
                      shape=compound(nuts), fixed_mass=4 * 0.25, asm_step="D5", asm_with="drum-top", owner="puck", bought=True, qty=4))
    xy, bd, bz0, af, depth, roof, hole = P["collar_nuts"]
    cn = [M3.nut_solid(x, y, bz0 + depth - M3.nut[1] - 0.15) for x, y in xy]
    parts.append(Part("BP-18", "collar-nuts", "4 x M3 hex nuts in the collar's pockets (under the 1.6 roof)", "puck", "BOUGHT", "A2",
                      shape=compound(cn), fixed_mass=4 * 0.25, asm_step="C1", asm_with="drum-top", owner="puck", bought=True, qty=4))
    angs, dl, (pr0, pr1), (pz0, pz1), sheet = P["pilasters"]
    pads = [sector(pr0 + 0.2, pr1 - 0.2, pz1 + P["contact_gap"], P["fb"]["z"][0] - P["contact_gap"], a, dl - 2.0) for a in angs]
    parts.append(Part("BP-42", "pilaster-pads", "4 pads of 3.2 silicone sponge on the pilasters, squeezed to 2.0 under the fan board's rim",
                      "puck", "CUT", "closed-cell silicone sponge 3.2", shape=compound(pads), density=P["rho"]["SIL_SPONGE"], asm_step="B2",
                      asm_with="drum-top", owner="puck", bought=True, qty=4))
    return parts, {}


if __name__ == "__main__":
    ps, D = build()
    for p in ps:
        bb = p.shape.BoundingBox()
        print("%-7s %-16s valid %s %6.2f g  r<=%.1f z %.2f..%.2f" % (p.pn, p.name, p.shape.isValid(), p.mass(), max(bb.xmax, bb.ymax), bb.zmin, bb.zmax))
