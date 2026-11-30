"""PanHalo P1 - lower lid: the tools of the JLC order (they are not in the lid, so build() returns them as variants:
export.py writes their STEP files, lid_drawings.py their DXF and PDF, lid_checks.py places each one at its fastener).

Source: lid definition 2.1 (M-X01 to M-X06), 4.9, 11 (tools and steps); first architecture 2.2 for M-X02 and M-X04 ("as the
architecture"); R1 6.1 (MJF) and 6.4 (laser-cut sheet: holes >= 1 and >= t/2, bends inside R >= t, flange >= 4 t); R2 BP-23.

  M-X01   filter-disc cutting guide dia 134 (r4: home FDM, three notches with arc bottoms r 64.0, two sight grooves)
  M-X02   pleating press, MJF PA12: female comb (51 ridges), male comb (50 teeth) with two guide pins, holding comb for potting
          (r4: the holding comb fits the cartridge frame M-C10: ring on its flange, two bars with stencil slots at x = +-30)
  M-X03   templates A (S1), B (S2), C (G1), D (G2), E (mesh sleeve, the cone's development), 5052 1.5, two pin holes dia 3.2 each
  M-X04   carbon coring jig: DELETED in r4 (the honeycomb comes cut to size)
  M-X08   lip template (r4, home FDM): ring 134.0 / 140.5 for cutting the cartridge lip G11
  M-X09   potting stand (r4, home FDM): tube that carries the cartridge frame by its ring while the pack is potted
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
    # M-X01 (disc guide) is home-printed in r4: cartridge_tools() below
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
    # r4 (R4_joint 8.3, review F13; joint model engineer): stepped notches for the r4 hub's blocks. Inner step from 11 deg clockwise
    # to 15 deg counter-clockwise of each block's centre out to r 51.8 (clears the tongue); outer step 17 deg wide (23 at the key
    # block) from r 51.8 to r 59.3: its flanks bear on the posts' flanks. Fits one way only (the key notch is the wide one).
    # r4 corrections: the inner step starts 15.5 deg (key) / 12.5 deg clockwise of the block's centre, clear of the R3.0 round beside
    # the block's clockwise flank, so that the plate lies on the relieved flange at three equal seats (definition 8.3)
    SP = P["r4_joint"]["spanner"]
    for a, wo, icw in zip(P["r4_joint"]["lug_angles"], SP["outer_w"], SP.get("inner_cw", (SP["inner"][0],) * 3)):
        i0, i1 = icw, SP["inner"][1]
        ri1 = SP["inner_r"][1]
        ro1 = SP["outer_r"][1]
        inner = [polar_xy(r_in - 1.0, a + i0)] + [polar_xy(ri1, a + i0 + (i1 - i0) * k / 12) for k in range(13)] + [polar_xy(r_in - 1.0, a + i1)]
        cuts.append(cq.Workplane("XY").workplane(offset=-1.0).polyline(inner).close().extrude(t + 2.0).val())
        outer = [polar_xy(ri1 - 0.5, a - wo / 2)] + [polar_xy(ro1, a - wo / 2 + wo * k / 12) for k in range(13)] + [polar_xy(ri1 - 0.5, a + wo / 2)]
        cuts.append(cq.Workplane("XY").workplane(offset=-1.0).polyline(outer).close().extrude(t + 2.0).val())
    cuts.append(cylinder(S["hole"][0] / 2, -1.0, t + 1.0, *polar_xy(S["hole"][1], ha)))
    body = cut_all(body, cuts)
    prt = Part("M-X06a", "hub-spanner", "Hub spanner r4: plate 2.0, opening dia 96 with 3 stepped notches (27.5 deg, 30.5 at the key, to r 51.8, then 17 deg / 23 deg at the key to r 59.3) for the hub's blocks, lies on the relieved flange; "
               "handle 25 wide to r 150 with a dia 6 hole at r 130 (luggage scale: 3.1 kg there is 4 N m)", "lid", "SHEET",
               "stainless 304, 2.0 mm, laser cut, deburred", shape=body, density=P["rho"]["SS"], level="real", owner="lid", order=0,
               rules=dict(wall=2.0, hole=6.0), notes="Handle at %.1f deg in the spanner's frame (notches at the r4 block angles 90, 205, 330; R4_joint 8.3)." % ha)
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
    tools.update(cartridge_tools())                       # r4: M-X01 (home FDM), M-X08, M-X09; M-X04 (coring jig) deleted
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
    # holding comb (r4, R4_cartridge 10.1 M-X02c; use file 3.5 step 6, 3.6 step 4): laid on the pack's DIRTY face while the frame
    # stands on the potting stand M-X09; its ring lies on the frame's flange face (z -31.0, lid frame), with cut-outs round the two hook
    # tabs; two bars across the folds at x = +-30, each two rails 2.0 wide round a STENCIL SLOT 2.5 wide for the dirty-face pitch bead;
    # the rails' faces carry a notch 1.0 deep over every dirty fold, so they hold the pitch. Modelled in the frame's place in the lid.
    import lid_cartridge as C
    Q = P["r4_lid"]
    X2 = Q["x02c"]
    G = P["contact_gap"]
    bottoms, _ = C.pleat_y()
    zf = Q["c10_flange_z"][0]                             # -31.0: flange face = the pack's dirty face
    r_i, r_o = X2["ring"]
    h = X2["h"]
    ring = cq.Workplane("XY").workplane(offset=zf - h).circle(r_o).circle(r_i).extrude(h).val()
    xs, sw = X2["slots"]
    rw = 2.0                                              # rail width
    bw = sw + 2 * rw                                      # 6.5
    bars = []
    for x in (-xs, xs):
        bar = box(x - bw / 2, x + bw / 2, -80.0, 80.0, zf - h, zf - G).intersect(cylinder(r_i + 1.2, zf - h - 1.0, zf + 1.0))
        bars.append(bar.cut(box(x - sw / 2, x + sw / 2, -80.0, 80.0, zf - h - 1.0, zf + 1.0).intersect(cylinder(Q["pack_r"] - Q["pack_pot_w"], zf - h - 2.0, zf + 2.0))))
    hold = fuse_all(ring, bars)
    t0, t1 = Q["c10_tab_r"]
    tl = Q["c10_tab_len"]
    tc = X2["tab_clear"]
    # r4 corrections (cart_check F1): the tabs are arcs 20 long with an R0.5 outer root (to r 69.9): the cut-outs are annular sectors
    # from the hook's inner face less 1.0 to the root's edge plus 1.0, 1.0 longer than the tab at each end (about 22 long)
    hr_ = Q["c10_hook"][0]
    half = degrees(tl / t1) / 2 + degrees(tc / (hr_ - tc))
    from lib import Profile
    sec = Profile("tab cut-out").pt(hr_ - tc, zf - h - 1.0).pt(t1 + Q["c10_root_R"] + tc, zf - h - 1.0).pt(t1 + Q["c10_root_R"] + tc, zf + 1.0).pt(hr_ - tc, zf + 1.0)
    hold = cut_all(hold, [sec.revolve(2 * half, a - half) for a in Q["c10_tab_ang"]])
    wt, wb, nd = P["comb_notch_w"], 0.6, 1.0
    cuts = []
    # a fold notch runs right across both rails of a bar or is not cut at all: only folds whose notch stays inside r 63.95 (0.5 inside the
    # stencil slots' ends) over the whole bar width get one, so no notch ends obliquely in a rail (audit CG-6: a 0.018 crack; then 0.14 wedges)
    r_n = Q["pack_r"] - Q["pack_pot_w"] - 0.5
    y_max = sqrt(r_n ** 2 - (xs + bw / 2) ** 2) - wt / 2
    for y in bottoms:
        if abs(y) > y_max:
            continue
        pts = [(y - wb / 2, zf - G - nd), (y + wb / 2, zf - G - nd), (y + wt / 2, zf + 0.01), (y - wt / 2, zf + 0.01)]
        prof = cq.Workplane("YZ").polyline(pts).close().extrude(200.0).translate((-100.0, 0, 0)).val()
        cuts.append(prof)
    hold = hold.cut(compound(cuts).intersect(cylinder(r_n, zf - 5.0, zf + 1.0)))
    hold = hold.clean() if hold.clean().isValid() else hold
    assert hold.isValid() and len(hold.Solids()) == 1, "holding comb: not one body (%d)" % len(hold.Solids())
    holder = Part("M-X02c", "press-holding-comb", "Holding comb (r4): ring on the cartridge frame's flange with cut-outs round the two tabs, two bars across "
                  "the folds at x = +-30 with a stencil slot 2.5 wide each (the dirty-face pitch beads) and a notch over every dirty fold "
                  "(modelled in the frame's place in the lid)", "lid", "MJF", "PA12 (JLC3DP MJF, black)",
                  shape=hold, density=P["rho"]["PA12"], level="real", owner="lid", order=0, rules=dict(wall=1.5, hole=0.0))
    return {"M-X02a": female, "M-X02b": male, "M-X02c": holder}


# ============================================================================================ r4 cartridge tools, home FDM
def cartridge_tools():
    """R4_cartridge.md 10.1 and the use file 3.1: three tools the founder prints at home in any filament (walls 1.2 or more).
      M-X01  disc guide: disc dia 134 x 3.0 with three notches 9 x 3 at 0/120/240 deg (the knife goes round them and leaves the
             pack's three notches for the webs: the use file's "tongues") and two sight grooves 0.6 x 0.6 at x = +-13 over the
             clean-face beads. Drawn flat on z = 0.
      M-X08  lip template: one ring, inside dia 134.0, outside dia 140.5, 3.0 thick (both cuts of G11 concentric). Flat on z = 0.
      M-X09  potting stand: tube r 67.3 to 68.3, 32 tall, on a base plate dia 160 x 3; the frame stands on its ring's top face,
             dirty face up, so that its spokes carry nothing while the pack is potted. Drawn standing on z = 0.
    (M-X04, the carbon coring jig, is deleted: the honeycomb comes cut to size.)"""
    Q = P["r4_lid"]
    X1, X8, X9 = Q["x01"], Q["x08"], Q["x09"]
    d, t = X1["d"], X1["t"]
    nw, nd = X1["notch"]
    g = cylinder(d / 2, 0.0, t)
    # r4 corrections: the notch's bottom is an arc r 64.0 (the knife follows it), so the pack's notch stands 0.5 off the web's arc face
    g = cut_all(g, [rot(box(d / 2 - nd - 1.0, d / 2 + 1.0, -nw / 2, nw / 2, -1.0, t + 1.0).cut(cylinder(d / 2 - nd, -2.0, t + 2.0)), a) for a in X1["notch_ang"]])
    sx, sw, sd = X1["sight"]
    g = cut_all(g, [box(x - sw / 2, x + sw / 2, -d / 2 - 1.0, d / 2 + 1.0, t - sd, t + 1.0) for x in (-sx, sx)])
    out = {"M-X01": Part("M-X01", "disc-guide", "Filter-disc cutting guide (r4, home print): disc dia %.0f x %.0f, three notches %.0f x %.0f at 0/120/240 deg, "
                         "two sight grooves at x = +-%.0f over the clean-face beads" % (d, t, nw, nd, sx), "lid", "FDM", "any filament (home FDM, PLA or PETG)",
                         shape=g, density=1.24, level="real", owner="lid", order=0, rules=dict(wall=1.2, hole=0.0),
                         notes="Lay it on the folded pack, notch at 0 deg on the 0 deg spoke's side; knife round it, blade vertical.")}
    d0, d1 = X8["d"]
    out["M-X08"] = Part("M-X08", "lip-template", "Lip template (home print): ring inside dia %.1f, outside dia %.1f, %.0f thick; knife round both edges "
                        "on the 0.8 silicone sheet to cut the lip G11" % (d0, d1, X8["t"]), "lid", "FDM", "any filament (home FDM, PLA or PETG)",
                        shape=rect_ring(d0 / 2, d1 / 2, 0.0, X8["t"]), density=1.24, level="real", owner="lid", order=0, rules=dict(wall=3.25, hole=0.0))
    (r0, r1), hh, bd, bt = X9["r"], X9["h"], X9["base_d"], X9["base_t"]
    st = fuse_all(cylinder(bd / 2, 0.0, bt), [rect_ring(r0, r1, bt - 0.2, bt + hh)])
    out["M-X09"] = Part("M-X09", "potting-stand", "Potting stand (home print): tube r %.1f to %.1f, %.0f tall, on a base plate dia %.0f x %.0f; the cartridge "
                        "frame stands on its ring's top face, dirty face up, cup and spokes free inside the tube" % (r0, r1, hh, bd, bt), "lid", "FDM",
                        "any filament (home FDM, PLA or PETG)", shape=st, density=1.24, level="real", owner="lid", order=0, rules=dict(wall=1.0, hole=0.0))
    return out


def rect_ring(r0, r1, z0, z1):
    return cylinder(r1, z0, z1).cut(cylinder(r0, z0 - 1.0, z1 + 1.0))


if __name__ == "__main__":
    _, D = build()
    for k, p in D["variants"].items():
        bb = p.shape.BoundingBox()
        print("%-7s %-20s valid %s %7.1f g  %.1f x %.1f x %.1f" % (p.pn, p.name, p.shape.isValid(), p.mass(), bb.xlen, bb.ylen, bb.zlen))
    print("mesh development rho %.2f..%.2f angle %.1f (cone r %.2f..%.2f)" % mesh_dev_numbers())
