"""PanHalo P1 - lower lid: the tools of the JLC order (they are not in the lid, so build() returns them as variants:
export.py writes their STEP files, lid_drawings.py their DXF and PDF, lid_checks.py places each one at its fastener).

Source: lid definition 2.1 (M-X01 to M-X06), 4.9, 11 (tools and steps); first architecture 2.2 for M-X02 and M-X04 ("as the
architecture"); R1 6.1 (MJF) and 6.4 (laser-cut sheet: holes >= 1 and >= t/2, bends inside R >= t, flange >= 4 t); R2 BP-23.

  M-X01   filter-disc cutting guide dia 138, 5052 1.5, laser cut
  M-X02   pleating press, MJF PA12: female comb (51 ridges), male comb (50 teeth) with two guide pins, holding comb for potting
  M-X03   templates A (S1), B (S2), C (G1), D (G2), E (mesh sleeve, the cone's development), 5052 1.5, two pin holes dia 3.2 each
  M-X04   carbon coring jig, MJF PA12: base with the block pocket and the saw's exit hole, guide plate that steers the 70 mm saw
  M-X06a  hub spanner, 304 2.0 (above the glass, on the hub's three lugs; dia 6 hole at r 130 for the luggage scale)
  M-X06b  nut key, 304 2.0, disc dia 128 on the six posts, tongue bent 50 deg down at r 64 (one bend at JLCCNC, or in a vice)
  (M-X07 dome gauge and plug disc: removed by brief 10.12 item 4)
Every tool is modelled flat on z = 0 (sheet parts) or standing on z = 0 (printed parts) in its own frame.
CAD choices where the definition gives only the function are marked [CAD] and listed in PARTS_LID.md.
"""
import os
import sys
from math import atan2, cos, degrees, pi, radians, sin, sqrt, tan

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402

from lib import Part, box, compound, cut_all, cylinder, fuse_all, polar_xy, rot  # noqa: E402
from params import GL_CZ, P, glass_top  # noqa: E402


def _ring2d(r0, r1, pins=None, pin_d=3.2):
    w = cq.Workplane("XY").circle(r1).circle(r0)
    if pins:
        w = w.pushPoints(pins).circle(pin_d / 2)
    return w


def _sheet(pn, name, title, wp2d, t, material, notes="", dxf=True):
    s = wp2d.extrude(t).val()
    return Part(pn, name, title, "lid", "SHEET", material, shape=s, density=P["rho"]["SS" if "304" in material else "AL"],
                level="real", owner="lid", order=0, rules=dict(wall=t, hole=1.0), notes=notes), (wp2d if dxf else None)


def _polyface(pts):
    return cq.Workplane("XY").polyline(pts).close()


# ============================================================================================ M-X01, M-X03
def templates():
    T = P["templates"]
    t = T["t"]
    out = {}
    for k, label in (("A", "S1 pan silicone"), ("B", "S2 seat gasket"), ("C", "G1 hub gasket"), ("D", "G2 nut gasket")):
        r0, r1 = T[k]
        rm = 0.5 * (r0 + r1)
        # a pin hole needs a web of at least the sheet's thickness on each side [R1 6.4; audit G-20]: template C (ring 4.0 wide) has none
        pins = [(rm, 0.0), (-rm, 0.0)] if (r1 - r0 - T["pin"]) / 2 >= t - 1e-9 else None
        out["M-X03" + k] = _sheet("M-X03" + k, "template-" + k, "Template %s for %s: ring r %.1f to %.1f, %s" % (
            k, label, r0, r1, "two pin holes dia %.1f" % T["pin"] if pins else "no pin holes (the ring is only %.1f wide): hold it flat by hand" % (r1 - r0)),
                                  _ring2d(r0, r1, pins, T["pin"]), t, "aluminium 5052, 1.5 mm, laser cut, deburred")
    out["M-X03E"] = _sheet("M-X03E", "template-E", "Template E: the mesh sleeve's development (from the basket's cone), with a %.0f mm overlap" % P["mesh_overlap"],
                           mesh_development(), t, "aluminium 5052, 1.5 mm, laser cut, deburred",
                           notes="Cut two layers of 40-mesh with it. Development radii rho %.2f to %.2f, angle %.1f deg." % mesh_dev_numbers()[:3])
    d, td = P["disc_guide"]
    out["M-X01"] = _sheet("M-X01", "disc-guide", "Filter-disc cutting guide: disc dia %.0f (knife round it on the folded pack)" % d,
                          cq.Workplane("XY").circle(d / 2), td, "aluminium 5052, 1.5 mm, laser cut, deburred")
    return out


def mesh_dev_numbers():
    import lid_basket
    D = lid_basket.derive()
    c = D["cone"]
    lid_basket.basket_profile(D)                          # fills s_corner_sloped
    s0, s1 = c["s_floor"] + 0.5, D["s_corner_sloped"] - 0.4
    ra = c["Ai"][0] + s0 * c["d"][0]
    rb = c["Ai"][0] + s1 * c["d"][0]
    k = cos(c["ang"])                                     # sin of the generator's angle to the axis
    rho_a, rho_b = ra / k, rb / k
    ang = 360.0 * k + degrees(P["mesh_overlap"] / (0.5 * (rho_a + rho_b)))
    return rho_a, rho_b, ang, ra, rb


def mesh_development():
    rho_a, rho_b, ang, _, _ = mesh_dev_numbers()
    n = 72
    outer = [polar_xy(rho_b, -ang / 2 + ang * i / n) for i in range(n + 1)]
    inner = [polar_xy(rho_a, ang / 2 - ang * i / n) for i in range(n + 1)]
    rm = 0.5 * (rho_a + rho_b)
    pins = [polar_xy(rm, -ang / 4), polar_xy(rm, ang / 4)]
    return _polyface(outer + inner).pushPoints(pins).circle(P["templates"]["pin"] / 2)


# ============================================================================================ M-X06a hub spanner
def spanner():
    S = P["spanner"]
    t = S["t"]
    r_in = S["open_d"] / 2
    n0, n1 = S["notch_r"]
    body_r = 64.0                                         # [CAD] body ring r 48 to 64
    hw, hl = S["handle"][0] / 2, S["handle"][1]
    ha = 267.5                                            # [CAD] handle in the widest gap between lugs (205 to 330 deg)
    disc = cq.Workplane("XY").circle(body_r).extrude(t).val()
    handle = box(0.0, hl - hw, -hw, hw, 0.0, t).fuse(cylinder(hw, 0.0, t, hl - hw, 0.0))
    body = disc.fuse(rot(handle, ha))
    cuts = [cylinder(r_in, -1.0, t + 1.0)]
    for a in P["lug_angles"]:
        w = cq.Workplane("XY").workplane(offset=-1.0)
        pts = [polar_xy(n1, a - S["notch_deg"] / 2 + S["notch_deg"] * i / 12) for i in range(13)] + [polar_xy(r_in - 1.0, a + S["notch_deg"] / 2), polar_xy(r_in - 1.0, a - S["notch_deg"] / 2)]
        cuts.append(w.polyline(pts).close().extrude(t + 2.0).val())
    cuts.append(cylinder(S["hole"][0] / 2, -1.0, t + 1.0, *polar_xy(S["hole"][1], ha)))
    body = cut_all(body, cuts)
    prt = Part("M-X06a", "hub-spanner", "Hub spanner: plate 2.0, opening dia 96 with 3 notches r 48-56.5, 21 deg wide, for the hub's lugs; "
               "handle 25 wide to r 150 with a dia 6 hole at r 130 (luggage scale: 3.1 kg there is 4 N m)", "lid", "SHEET",
               "stainless 304, 2.0 mm, laser cut, deburred", shape=body, density=P["rho"]["SS"], level="real", owner="lid", order=0,
               rules=dict(wall=2.0, hole=6.0), notes="Handle at %.1f deg in the spanner's frame (notches at the lug angles)." % ha)
    return prt, body


# ============================================================================================ M-X06b nut key
def nut_key(bent=True):
    K = P["key_disc"]
    t = K["t"]
    tw, tl, bend, rb = K["tongue"]
    ta = 30.0                                             # [CAD] tongue between two post holes (holes at 0 + 60k)
    disc = cylinder(K["d"] / 2, 0.0, t)
    Ri = t                                                # inside bend radius = t [R1 6.4]
    k_neutral = Ri + 0.44 * t
    th = radians(bend)
    L_bend = k_neutral * th
    L_flat = tl - L_bend
    if bent:
        # section in the tongue's x'-z plane: bend about an axis along y' at x' = rb, downward (centre below the sheet)
        cx, cz = rb, -Ri
        outer = [(cx + (Ri + t) * sin(th * i / 12), cz + (Ri + t) * cos(th * i / 12)) for i in range(13)]
        inner = [(cx + Ri * sin(th * i / 12), cz + Ri * cos(th * i / 12)) for i in range(13)]
        e_o, e_i = outer[-1], inner[-1]
        d = (cos(th), -sin(th))
        tip_o = (e_o[0] + L_flat * d[0], e_o[1] + L_flat * d[1])
        tip_i = (e_i[0] + L_flat * d[0], e_i[1] + L_flat * d[1])
        sec = [(rb - 1.0, t), (rb, t)] + outer[1:] + [tip_o, tip_i] + inner[::-1] + [(rb - 1.0, 0.0)]
        tongue = cq.Workplane("XZ").polyline(sec).close().extrude(-tw).translate((0, -tw / 2, 0)).val()
    else:
        tongue = box(rb - 1.0, rb + tl, -tw / 2, tw / 2, 0.0, t)
    body = disc.fuse(rot(tongue, ta))
    n, hd, hr, h0 = K["holes"]
    cuts = [cylinder(K["open_d"] / 2, -1.0, t + 1.0)] + [cylinder(hd / 2, -1.0, t + 1.0, *polar_xy(hr, h0 + 360.0 * i / n)) for i in range(n)]
    body = cut_all(body, cuts)
    return body, dict(tongue_angle=ta, flat_length=tl, bend_allowance=L_bend)


def build(Pp=None):
    tools = {}
    flats = {}
    for k, (prt, wp) in templates().items():
        tools[k] = prt
        flats[k] = wp
    sp, sp_body = spanner()
    tools["M-X06a"] = sp
    kb, kd = nut_key(True)
    tools["M-X06b"] = Part("M-X06b", "nut-key", "Nut key: disc dia 128, opening dia 78, six holes dia 3.6 on r 58 (over the dia 3.0 posts), tongue "
                           "20 x 60 bent 50 deg down at r 64", "lid", "SHEET", "stainless 304, 2.0 mm, laser cut and one bend (inside R 2.0)",
                           shape=kb, density=P["rho"]["SS"], level="real", owner="lid", order=0, rules=dict(wall=2.0, hole=3.6),
                           notes="Flat pattern: tongue %.1f long from the disc edge (bend allowance %.2f at k 0.44). Tongue at %.0f deg (key frame)." % (
                               kd["flat_length"], kd["bend_allowance"], kd["tongue_angle"]))
    kflat, _ = nut_key(False)
    flats["M-X06b"] = cq.Workplane("XY").add(cq.Workplane(obj=kflat).faces("<Z").val())
    flats["M-X06a"] = cq.Workplane("XY").add(cq.Workplane(obj=sp_body).faces("<Z").val())
    tools.update(press())
    tools.update(corer())
    # the DXF of every sheet part is the bottom face of its flat solid (a workplane's pending wires would lose all but the last shapes)
    for k, prt in tools.items():
        if prt.process != "SHEET":
            continue
        flat = kflat if k == "M-X06b" else prt.shape
        flats[k] = cq.Workplane("XY").add(cq.Workplane(obj=flat).faces("<Z").val())
    return [], dict(variants=tools, flats=flats)


# ============================================================================================ M-X02 pleating press
def press():
    X = P["press"]
    pitch, depth, width, ng, base = X["pitch"], X["depth"], X["width"], X["grooves"], X["base"]
    tm = P["pleat"][2]
    fin = round((pitch - 2 * tm) / 2, 3)                 # [CAD] ridge and tooth 1.05 wide: 0.45 of media each side
    L = ng * pitch / 2 + 10.0
    span_x = ng * pitch + 20.0                            # 170
    pin_x = span_x / 2 - 4.0
    # female comb: base plate and 51 ridges at x = -75 + 3k
    fem = box(-span_x / 2, span_x / 2, -width / 2, width / 2, 0.0, base)
    ridges = [box(-ng * pitch / 2 + pitch * k - fin / 2, -ng * pitch / 2 + pitch * k + fin / 2, -width / 2, width / 2, base - 0.1, base + depth)
              for k in range(ng + 1)]
    pins = [cylinder(X["pins"][0] / 2, base - 0.1, base + depth + base + 4.0, x, 0.0) for x in (-pin_x, pin_x)]
    fem = fuse_all(fem, ridges + pins)
    female = Part("M-X02a", "press-female", "Pleating press, female comb: %d ridges %.2f wide x %.0f tall at %.1f pitch, %.0f long, two guide pins dia %.0f"
                  % (ng + 1, fin, depth, pitch, width, X["pins"][0]), "lid", "MJF", "PA12 (JLC3DP MJF, black)", shape=fem, density=P["rho"]["PA12"],
                  level="real", owner="lid", order=0, rules=dict(wall=fin, hole=X["pins"][1]))
    # male comb: plate and 50 teeth at x = -73.5 + 3k, teeth hanging down; the plate lies 0.45 over the ridge tips when closed
    z_plate = base + depth + tm                           # in the closed position
    mal = box(-span_x / 2, span_x / 2, -width / 2, width / 2, z_plate, z_plate + base)
    teeth = [box(-ng * pitch / 2 + pitch / 2 + pitch * k - fin / 2, -ng * pitch / 2 + pitch / 2 + pitch * k + fin / 2, -width / 2, width / 2,
                 base + tm, z_plate + 0.1) for k in range(ng)]
    mal = fuse_all(mal, teeth)
    mal = cut_all(mal, [cylinder(X["pins"][1] / 2, z_plate - 1.0, z_plate + base + 1.0, x, 0.0) for x in (-pin_x, pin_x)])
    male = Part("M-X02b", "press-male", "Pleating press, male comb: %d teeth %.2f wide x %.0f tall, two holes dia %.1f on the guide pins (shown closed on the female comb)"
                % (ng, fin, depth, X["pins"][1]), "lid", "MJF", "PA12 (JLC3DP MJF, black)", shape=mal, density=P["rho"]["PA12"], level="real",
                owner="lid", order=0, rules=dict(wall=fin, hole=X["pins"][1]))
    # holding comb: ring on the frame's wall top with two bars over the pack's top folds (notches 1.0 deep, as the frame's comb)
    bw, _, by, _, nd, _ = P["comb"]
    import lid_cartridge as C
    _, tops = C.pleat_x()
    zt = P["frame_z"][1]                                  # -21.4: the frame wall's top (the comb sits on it)
    zpk = P["pack_z"][1]                                  # -21.0: the pack's top folds
    ring = cq.Workplane("XY").workplane(offset=zt).circle(72.5).circle(69.3).extrude(3.0).val()
    skirt = cq.Workplane("XY").workplane(offset=zt - 3.0).circle(72.5).circle(70.4).extrude(3.0 + 0.1).val()
    bars = []
    for y in (-by, by):
        # below the ring (in the frame's bore) the bar ends 0.3 inside the frame's wall; in the ring's height it runs 1.2 into the ring,
        # so that bar and ring are one body over the bar's whole width
        low = box(-80.0, 80.0, y - 1.5, y + 1.5, zpk - nd, zt).intersect(cylinder(P["frame_r"][0] - 0.3, zpk - nd - 1.0, zt + 1.0))
        high = box(-80.0, 80.0, y - 1.5, y + 1.5, zt, zt + 3.0).intersect(cylinder(69.3 + 1.2, zt - 1.0, zt + 4.0))
        bars.append(low.fuse(high))
    hold = fuse_all(ring, [skirt] + bars)
    assert hold.isValid() and len(hold.Solids()) == 1, "holding comb: bars and ring are not one body"
    wt, wb = P["comb_notch_w"], 0.6
    lim = sqrt((P["frame_r"][0] - 0.3) ** 2 - (by + 1.5) ** 2) - wt / 2 - 1.0      # a tooth of 1.0 (MJF wall) after the last notch
    cuts = []
    for x in tops:
        if abs(x) > lim:
            continue
        for y in (-by, by):
            pts = [(x - wb / 2, zpk), (x + wb / 2, zpk), (x + wt / 2, zpk - nd - 0.01), (x - wt / 2, zpk - nd - 0.01)]
            cuts.append(cq.Workplane("XZ").polyline(pts).close().extrude(-4.0).translate((0, y - 2.0, 0)).val())
    hold = cut_all(hold, cuts, sequential=False)
    holder = Part("M-X02c", "press-holding-comb", "Holding comb: ring on the frame's wall top, centred on its outside, with two bars that hold the pack's top folds "
                  "at 3.0 pitch while the edge is potted (modelled in the frame's place in the lid)", "lid", "MJF", "PA12 (JLC3DP MJF, black)",
                  shape=hold, density=P["rho"]["PA12"], level="real", owner="lid", order=0, rules=dict(wall=1.5, hole=0.0))
    return {"M-X02a": female, "M-X02b": male, "M-X02c": holder}


# ============================================================================================ M-X04 carbon coring jig
def corer():
    Cc = P["corer"]
    bx, byy, bz = Cc["block"]
    so = Cc["saw_od"]
    S = 124.0
    hb = 8.0
    pocket = 5.0
    base = box(-S / 2, S / 2, -S / 2, S / 2, 0.0, hb)
    base = cut_all(base, [box(-bx / 2 - 0.4, bx / 2 + 0.4, -byy / 2 - 0.4, byy / 2 + 0.4, hb - pocket, hb + 1.0),
                          cylinder(so / 2 + 2.0, -1.0, hb + 1.0)] +
                   [cylinder(4.3, hb - 4.0, hb + 1.0, sx * 56.0, sy * 56.0) for sx in (-1, 1) for sy in (-1, 1)])
    z_top = hb - pocket + bz + 0.5                        # guide plate 0.5 over the block
    guide = box(-S / 2, S / 2, -S / 2, S / 2, z_top, z_top + 6.0)
    legs = [cylinder(4.0, hb - 4.0 + 0.2, z_top + 0.1, sx * 56.0, sy * 56.0) for sx in (-1, 1) for sy in (-1, 1)]
    guide = fuse_all(guide, legs)
    guide = cut_all(guide, [cylinder(so / 2 + 0.5, z_top - 1.0, z_top + 7.0)])
    return {"M-X04a": Part("M-X04a", "coring-base", "Carbon coring jig, base: pocket for the 100 x 100 block (0.4 clear), exit hole dia %.0f for the saw, "
                           "4 sockets for the guide's legs" % (so + 4.0), "lid", "MJF", "PA12 (JLC3DP MJF, black)", shape=base, density=P["rho"]["PA12"],
                           level="real", owner="lid", order=0, rules=dict(wall=3.0, hole=8.6)),
            "M-X04b": Part("M-X04b", "coring-guide", "Carbon coring jig, guide plate on 4 legs: bore dia %.1f steers the %.0f mm hole saw from outside "
                           "(take the pilot drill out: it would leave a 6 mm hole through the plug)" % (so + 1.0, so), "lid", "MJF",
                           "PA12 (JLC3DP MJF, black)", shape=guide, density=P["rho"]["PA12"], level="real", owner="lid", order=0,
                           rules=dict(wall=3.0, hole=so + 1.0))}


if __name__ == "__main__":
    _, D = build()
    for k, p in D["variants"].items():
        bb = p.shape.BoundingBox()
        print("%-7s %-20s valid %s %7.1f g  %.1f x %.1f x %.1f" % (p.pn, p.name, p.shape.isValid(), p.mass(), bb.xlen, bb.ylen, bb.zlen))
    print("mesh development rho %.2f..%.2f angle %.1f (cone r %.2f..%.2f)" % mesh_dev_numbers())
