"""PanHalo P1 - puck: the grip head. Shell M-G01, top ring M-G02 (polycarbonate light ring), button cap M-G03, spreader
plate M-G05, the aerogel disc and silicone ring, the pack, the floor screws with their spacers and washers, the top-ring
screws and M2 nuts. The head board M-E01 is placed by boards.py (released STEP).

Source: architecture r2 3.1 (stack), 3.6 (shell, layers, packs, top), 3.8 (wires); brief 10.10 item 5 (nothing is added
to the head's stack).
Readings: P-9 the spreader plate's two end-stop slots run the whole stop (y -18.6..+18.6) so that the plate has six rib
slots as the definition counts them. P-10 the button cap's tab legs are 1.0 thick (r 22.7-23.7, above the board) and only
the feet (r 23.2-25.9) hang into the board's slots: MJF walls 1.0.
"""
import os
import sys
from math import sqrt

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402

from bought import battery  # noqa: E402
from fits import M2, M3  # noqa: E402
from lib import Part, Profile, box, compound, cut_all, cylinder, fuse_all, polar_xy, ring, rot  # noqa: E402
from params import P  # noqa: E402

O, Z = V(0, 0, 0), V(0, 0, 1)
H = P["head"]
Z_FLOOR_TOP = H["z0"] + H["floor"]                    # 38.5
Z_PLATE = (39.0, 39.5)
Z_PACK = 39.5 + 0.06                                  # polyimide tape on the plate
SPACER_H = 2.95                                       # M-S02 turned to 2.95 +-0.05: 0.05 under the 3.0 boss [arch 3.6: 2.5 + shims; brief 10.11]
RIB_YC = 0.5 * sum(P["pocket_ribs"]["y"])            # pocket ribs' centre line (18.25 for the Jauch pack)
SIL_WASHER = 0.8                                      # two 0.5 layers squeezed (est.)


def kidney(expand=0.0, z0=36.0, z1=40.0):
    """The two kidney slots inside the neck's bore: |y| from 21.25 (|x| < 6) / 21.75 out to r 26, |x| <= 14 [arch 3.6]."""
    k = P["kidney"]
    rb = P["neck"][1] + expand
    out = []
    for s in (1, -1):
        b = box(-k["x_cut"] - expand, k["x_cut"] + expand, 0, 30, z0, z1)
        inner = fuse_all(box(-k["x_mid"], k["x_mid"], k["y_in"] - expand, 30, z0, z1),
                         [box(-k["x_cut"] - expand, k["x_cut"] + expand, k["y_in_out"] - expand, 30, z0, z1)])
        sl = b.intersect(inner).intersect(cylinder(rb, z0, z1))
        out.append(sl if s > 0 else sl.mirror("XZ"))
    return out


def build_shell():
    r0, r1 = H["wall_r"]
    z0, zt = H["z0"], H["wall_top"]
    ch = H["chamfer"]
    pr = Profile("head shell").pt(0.0, z0).pt(r1 - ch, z0).pt(r1, z0 + ch).pt(r1, zt).pt(r0, zt).pt(r0, Z_FLOOR_TOP).pt(0.0, Z_FLOOR_TOP)
    body = pr.revolve()
    adds = []
    bd, bh, bhole = H["bosses"]
    for x, y in P["collar_nuts"][0]:
        adds.append(cylinder(bd / 2, Z_FLOOR_TOP - 0.05, z0 + bh, x, y))
    pr_ = P["pocket_ribs"]
    X0 = pr_["x0"]                                                         # pocket centre x (brief 10.12: the Jauch pack)
    for sx in (1, -1):
        for sy in (1, -1):
            x0, x1 = sorted((X0 + sx * pr_["x"][0], X0 + sx * pr_["x"][1]))
            y0, y1 = sorted((sy * pr_["y"][0], sy * pr_["y"][1]))
            adds.append(box(x0, x1, y0, y1, Z_FLOOR_TOP - H["recess"][1] - 0.05, P["pocket"][2]))     # from the recess floor: no rib floats
            sx0, sx1 = sorted((X0 + sx * pr_["stop_x"], X0 + sx * (pr_["stop_x"] + pr_["t"])))
            sy0, sy1 = sorted((sy * v for v in (pr_["stop_y"] if sx < 0 else pr_["stop_y_plus"])))
            adds.append(box(sx0, sx1, sy0, sy1, Z_FLOOR_TOP - H["recess"][1] - 0.05, P["pocket"][2]).intersect(cylinder(H["wall_r"][0] + 0.05, Z_FLOOR_TOP - 1, P["pocket"][2] + 1)))
    xy, pd, ptop, phole, pdepth, (naf, nh, nz0, nz1), pwall = P["head_posts"]
    for x, y in xy:
        adds.append(cylinder(pd / 2, Z_FLOOR_TOP - 0.05, ptop, x, y).cut(cylinder(r1 + 5, z0, zt + 1).cut(cylinder(r0 + 0.3, z0, zt + 1))))
    body = fuse_all(body, adds)
    cuts = [cylinder(H["recess"][0] / 2, Z_FLOOR_TOP - H["recess"][1], Z_FLOOR_TOP + 0.01)]
    cuts += kidney(0.0, z0 - 0.1, Z_FLOOR_TOP + 0.1)
    for x, y in P["collar_nuts"][0]:
        cuts.append(cylinder(bhole / 2, z0 - 0.1, z0 + bh + 0.1, x, y))
    for x, y in xy:
        cuts.append(cylinder(phole / 2, ptop - pdepth, ptop + 0.1, x, y))
        sx = -1.0 if x > 0 else 1.0                                           # nut slot open toward the D-space's middle (x = 0)
        slot = cq.Workplane("XY").workplane(offset=nz0).center(x, y).polygon(6, (naf + 0.3) / 0.8660254).extrude(nz1 - nz0).val()
        slot = slot.fuse(box(min(x, x + sx * 6.0), max(x, x + sx * 6.0), y - (naf + 0.3) / 2, y + (naf + 0.3) / 2, nz0, nz1))
        cuts.append(slot)
    uw, uz, ua = P["usb_notch"]
    cuts.append(box(-uw / 2, uw / 2, 30.0, 45.0, uz, zt + 1.0))
    return cut_all(body, cuts), pr


def build_ring():
    (r0, r1), t, (z0, z1), ch, (bd, bh) = P["ring"]
    pr = Profile("top ring").pt(r0, z0).pt(r1, z0).pt(r1, z1 - ch).pt(r1 - ch, z1).pt(r0, z1)
    body = fuse_all(pr.revolve(), [cylinder(bd / 2, z0 - bh, z0 + 0.05, x, y) for x, y in P["head_posts"][0]])
    cuts = []
    for x, y in P["head_posts"][0]:
        cuts.append(cylinder(1.1, z0 - bh - 0.1, z1 + 0.1, x, y))
        cuts.append(cylinder(2.0, z1 - 0.2, z1 + 0.1, x, y))                  # 0.2 band of the M2 head
        cuts.append(cq.Solid.makeCone(2.0, 1.1, 0.9, V(x, y, z1 - 0.2), V(0, 0, -1)))
    return cut_all(body, cuts), pr


def build_cap():
    d, t, (z0, z1), (tw, tang, tr, free), gap = P["cap"]
    body = cylinder(d / 2, z0, z1)
    tabs = []
    zf1 = P["ring"][2][0] - free                                               # foot top 0.5 under the ring
    for a in tang:
        leg = box(d / 2 - 1.0, d / 2, -tw / 2, tw / 2, zf1, z0 + 0.05)
        foot = box(d / 2 - 0.5, tr, -tw / 2, tw / 2, zf1 - 1.0, zf1)
        tabs.append(rot(fuse_all(leg, [foot]), a))
    return fuse_all(body, tabs)


def build_plate():
    d, t, sw = P["plate"]
    body = cylinder(d / 2, *Z_PLATE)
    cuts = kidney(0.5, Z_PLATE[0] - 0.1, Z_PLATE[1] + 0.1)
    for x, y in P["collar_nuts"][0]:
        cuts.append(cylinder(4.5, Z_PLATE[0] - 0.1, Z_PLATE[1] + 0.1, x, y))
    pr_ = P["pocket_ribs"]
    X0 = pr_["x0"]
    for sx in (1, -1):
        for sy in (1, -1):
            x0, x1 = sorted((X0 + sx * (pr_["x"][0] - 0.5), X0 + sx * (pr_["x"][1] + 0.5)))
            yc = sy * 0.5 * (pr_["y"][0] + pr_["y"][1])
            cuts.append(box(x0, x1, yc - sw / 2, yc + sw / 2, Z_PLATE[0] - 0.1, Z_PLATE[1] + 0.1))
        xc = X0 + sx * (pr_["stop_x"] + pr_["t"] / 2)
        if sx < 0:
            cuts.append(box(xc - sw / 2, xc + sw / 2, -pr_["stop_y"][1] - 0.6, pr_["stop_y"][1] + 0.6, Z_PLATE[0] - 0.1, Z_PLATE[1] + 0.1))   # P-9
        else:                                                                # the +x stop is near the edge: an open notch, no sliver
            cuts.append(box(xc - sw / 2, 40.0, -pr_["stop_y_plus"][1] - 0.6, pr_["stop_y_plus"][1] + 0.6, Z_PLATE[0] - 0.1, Z_PLATE[1] + 0.1))
    for x, y in P["head_posts"][0]:
        cuts.append(cylinder(P["head_posts"][1] / 2 + 0.3, Z_PLATE[0] - 0.1, Z_PLATE[1] + 0.1, x, y))
    return cut_all(body, cuts)


def build(Pp=None):
    parts = []
    shell, spr = build_shell()
    parts.append(Part("M-G01", "head-shell", "Head shell dia 80: floor 1.5 with the dia 54 x 0.5 recess, two kidney slots, 4 floor bosses dia 8 with dia 5.2 holes, "
                      "pocket ribs and end stops to z 44.5, wall r 38.5-40 to z 52.8, 4 posts dia 7.6 with M2 nut slots, USB-C notch 13.7 from z 45.2",
                      "puck", "MJF", "MJF PA12, black, matte", shape=shell, density=P["rho"]["PA12"], profiles=[spr], asm_step="C1", asm_dir=(0, 0, -1),
                      asm_with="head", owner="puck", rules=dict(wall=1.0, hole=P["head_posts"][3]),
                      notes="Pocket 55.0 x 35.5 between ribs and stops, centred x +6.5 (class K to the Jauch pack, brief 10.12). Floor underside to post tops 13.9; recess depth 0.5-0.6."))
    rg, rpr = build_ring()
    parts.append(Part("M-G02", "top-ring", "Top ring / light ring r 24.3-40.0 x 1.5 (z 53.1-54.6), 0.8 chamfer, 4 bosses dia 7 x 1.2 with M2 countersinks",
                      "puck", "CNC_PLASTIC", "clear polycarbonate, bead-blasted all faces (frosted); not acrylic; no alcohol", shape=rg, density=P["rho"]["PC"],
                      profiles=[rpr], asm_step="C5", asm_dir=(0, 0, -1), asm_with="head-board", owner="puck", rules=dict(wall=1.5, hole=2.2)))
    parts.append(Part("M-G03", "button-cap", "Button cap dia 47.4 x 1.0 (z 53.4-54.4) resting on the switch, 3 tabs 2.2 wide reaching r 25.9 under the ring (0.5 free)",
                      "puck", "MJF", "MJF PA12, black, matte", shape=build_cap(), density=P["rho"]["PA12"], asm_step="C5", asm_dir=(0, 0, -1),
                      asm_with="head-board", owner="puck", rules=dict(wall=1.0), notes="Centre pad 1.00-1.05: checked and filed on arrival (arch 3.1, 6.2). P-10."))
    parts.append(Part("M-G05", "spreader-plate", "Spreader plate dia 75 x 0.5 (z 39.0-39.5): kidney windows with the boss holes, 4 rib slots and 2 end-stop slots 2.2 wide, "
                      "4 post notches", "puck", "SHEET", "5052 aluminium 0.5, laser cut, deburred, edges broken, bright; polyimide tape on top",
                      shape=build_plate(), density=P["rho"]["AL"], asm_step="C2", asm_dir=(0, 0, -1), asm_with="head", owner="puck", rules=dict(wall=0.5, hole=2.2)))
    ad, at = P["aerogel"]
    pr_ = P["pocket_ribs"]
    X0 = pr_["x0"]
    rib_cuts = [box(min(X0 + sx * (pr_["x"][0] - 0.5), X0 + sx * (pr_["x"][1] + 0.5)), max(X0 + sx * (pr_["x"][0] - 0.5), X0 + sx * (pr_["x"][1] + 0.5)),
                    sy * RIB_YC - 1.0, sy * RIB_YC + 1.0, 37.0, 40.0) for sx in (1, -1) for sy in (1, -1)]
    rib_cuts += [box(X0 - pr_["stop_x"] - pr_["t"] - 0.5, X0 - pr_["stop_x"] + 0.5, -pr_["stop_y"][1] - 0.5,
                     pr_["stop_y"][1] + 0.5, 37.0, 40.0)]                      # the -x end stop stands in the recess: cut the disc round it
    aer = cut_all(cylinder(ad / 2, Z_FLOOR_TOP - H["recess"][1] + P["contact_gap"], Z_FLOOR_TOP - H["recess"][1] + at - P["contact_gap"]), kidney(0.5, 37.0, 40.0) + rib_cuts)
    parts.append(Part("BP-56", "aerogel-disc", "Aerogel disc dia 53 x 1.0 in the floor's recess, cut open over the kidney slots", "puck", "CUT", "aerogel sheet 1.0",
                      shape=aer, density=0.2, asm_step="C2", asm_with="head", owner="puck", bought=True))
    (sr0, sr1), st = P["head_sil_ring"]
    sil = ring(sr0, sr1, Z_FLOOR_TOP + P["contact_gap"], Z_PLATE[0] - P["contact_gap"])
    scut = [cylinder(4.5, 37, 41, x, y) for x, y in P["collar_nuts"][0]] + [cylinder(P["head_posts"][1] / 2 + 0.3, 37, 41, x, y) for x, y in P["head_posts"][0]]
    pr_ = P["pocket_ribs"]
    for sx in (1, -1):
        for sy in (1, -1):
            x0, x1 = sorted((X0 + sx * (pr_["x"][0] - 0.5), X0 + sx * (pr_["x"][1] + 0.5)))
            scut.append(box(x0, x1, sy * RIB_YC - 1.1, sy * RIB_YC + 1.1, 37, 41))
        xc = X0 + sx * (pr_["stop_x"] + pr_["t"] / 2)
        scut.append(box(xc - 1.1, xc + 1.1 + (5.0 if sx > 0 else 0.0), -19.0, 19.0, 37, 41))
    parts.append(Part("BP-57", "head-silicone-ring", "Silicone ring 0.5, r 27-37.5 on the outer floor, cut out round the ribs, stops, posts and bosses",
                      "puck", "CUT", "solid silicone 0.5", shape=cut_all(sil, scut), density=P["rho"]["SIL"], asm_step="C2", asm_with="head", owner="puck", bought=True))
    pk = battery.pack("BP-52", worst=True, leads=False).rotate(V(0, 0, 0), V(0, 0, 1), 180.0).translate(V(P["pocket_ribs"]["x0"], 0, Z_PACK))   # wire end at -x, nearest E1-J2
    parts.append(Part("BP-52", "pack", "Jauch LP103450JH+PCM+PTC, 1,920 mAh, 60 C, 54 x 34.5 x 10.5 (listed) on the plate, wire end at -x; "
                      "its two 70 mm wires push into E1-J2", "puck", "BOUGHT", "bought",
                      shape=pk, fixed_mass=35.0, asm_step="C3", asm_dir=(0, 0, -1), asm_with="head", level="envelope", owner="puck", bought=True))
    hw = []
    z_sp0 = H["z0"] + P["contact_gap"]
    for x, y in P["collar_nuts"][0]:
        hw.append(cylinder(2.5, z_sp0, z_sp0 + SPACER_H, x, y).cut(cylinder(1.6, z_sp0 - 1, z_sp0 + SPACER_H + 1, x, y)))
    parts.append(Part("M-S02", "floor-spacer", "Head-floor spacer dia 5.0 x 2.95, bore 3.2 (x4 in the floor bosses, on the collar top): the clamp runs through steel",
                      "puck", "CNC_STEEL", "stainless steel SUS304, no finish (as machined, deburred)", shape=compound(hw), density=P["rho"]["SS"],
                      asm_step="C1", asm_with="head", owner="puck", qty=4, level="real", rules=dict(wall=0.9, hole=3.2),
                      notes="Length 2.95 +-0.05 (0.05 under the 3.0 boss at nominal, flush at worst); replaces the 2.5 spacer and its shims of arch 3.6 "
                            "(brief 10.11 item 1: turned part; one length, no shims)."))
    zb = H["z0"] + H["bosses"][1]
    sw_ = []
    for x, y in P["collar_nuts"][0]:
        sw_.append(cylinder(4.0, zb + P["contact_gap"], zb + SIL_WASHER, x, y).cut(cylinder(1.6, zb - 1, zb + 2, x, y)))
    parts.append(Part("BP-57", "floor-washers", "4 silicone washers dia 8 (two 0.5 layers, 0.8 squeezed) on the floor bosses", "puck", "CUT", "silicone",
                      shape=compound(sw_), density=P["rho"]["SIL"], asm_step="C1", asm_with="head", owner="puck", bought=True, qty=4))
    cs = []
    zw = zb + SIL_WASHER + P["contact_gap"]
    for x, y in P["collar_nuts"][0]:
        cs.append(M3.washer_solid(x, y, zw))
        cs.append(M3.screw_solid("shcs", 8.0, x, y, zw + M3.washer[2] + P["contact_gap"], up=False))
    parts.append(Part("BP-16", "collar-screws", "4 x M3 x 8 socket cap ISO 4762 with washers from inside the head into the collar nuts", "puck", "BOUGHT", "A2",
                      shape=compound(cs), fixed_mass=4 * (M3.mass("shcs", 8.0) + 0.1), asm_step="C1", asm_with="head", owner="puck", bought=True, qty=4))
    ts, nuts = [], []
    z_ring = P["ring"][2][1]
    xy, pd, ptop, phole, pdepth, (naf, nh, nz0, nz1), pwall = P["head_posts"]
    for x, y in xy:
        ts.append(M2.screw_solid("csk", 8.0, x, y, z_ring, up=False))
        nuts.append(M2.nut_solid(x, y, nz0 + 0.15))
    parts.append(Part("BP-59", "top-ring-screws", "4 x M2 x 8 countersunk through the ring's bosses and the board into the posts' M2 nuts", "puck", "BOUGHT", "A2",
                      shape=compound(ts), fixed_mass=4 * M2.mass("csk", 8.0), asm_step="C5", asm_with="head-board", owner="puck", bought=True, qty=4))
    parts.append(Part("BP-59", "post-nuts", "4 x M2 hex nuts ISO 4032 in the posts' slots", "puck", "BOUGHT", "A2", shape=compound(nuts), fixed_mass=4 * 0.1,
                      asm_step="C1", asm_with="head", owner="puck", bought=True, qty=4))
    one = cylinder(2.5, 0.0, SPACER_H).cut(cylinder(1.6, -1.0, SPACER_H + 1.0))      # one spacer in its own frame (STEP, drawing)
    return parts, dict(part_frame={"M-S02:floor-spacer": one})


if __name__ == "__main__":
    ps, D = build()
    for p in ps:
        bb = p.shape.BoundingBox()
        print("%-7s %-18s valid %s %6.2f g  x %.1f..%.1f z %.2f..%.2f" % (p.pn, p.name, p.shape.isValid(), p.mass(), bb.xmin, bb.xmax, bb.zmin, bb.zmax))
