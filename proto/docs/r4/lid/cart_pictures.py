"""Round r4, cartridge definition Revision B: pictures of the FINISHED cartridge in its ordered colours (frame natural
grey MJF PA12, cream pleat pack, light grey cured DOWSIL 748 potting and pitch beads on both faces, black honeycomb,
pale silicone lip), alone from both sides and in the upturned r3 lower lid with the basket off.
Built from the Rev B mock-up (cart_mockup.py, numbers of R4_cartridge.md 10.2). Run: python3 cart_pictures.py [dirty clean cook]
Method after review/cart_hands/ch_pictures.py (the hands review), redone for Rev B.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CAD = os.path.abspath(os.path.join(HERE, "..", "..", "..", "cad", "p1"))
sys.path[:0] = [CAD, os.path.join(CAD, "review"), HERE]

import cart_mockup as M  # noqa: E402
from lib import box, cylinder, rect_profile, rot  # noqa: E402
from params import P  # noqa: E402
import r4_tools as T  # noqa: E402
import renders_simple as R  # noqa: E402

GREY = (0.60, 0.60, 0.58, 1.0)
CREAM = (0.92, 0.90, 0.83, 1.0)
POT = (0.78, 0.78, 0.76, 1.0)
CARB = (0.12, 0.12, 0.12, 1.0)
LIP = (0.85, 0.83, 0.78, 1.0)
rd = P["nut_rot"]


def cartridge(keep):
    C = M.C
    frame, _ = M.build_frame()
    top = M.build_top_grid()
    # the r3 pleat pack model (its folds run along y) turned 90 degrees so that the folds run along x, parallel to the
    # 0-degree spoke as the definition sets them; cut to dia 134 and notched 9 x 3 at the three webs
    pk = rot(keep["BP-05"].shape, -rd + 90.0).intersect(cylinder(C["pack_r"], -40, 0)).cut(frame)
    for a in C["spoke_ang"]:
        pk = pk.cut(rot(box(64.0, 68.0, -4.5, 4.5, -40, 0), a))
    pot = rect_profile(C["pack_r"] - C["pot_w"], C["ring_r"][0], C["pack_z"][0] - 0.3, C["pack_z"][0] + 0.2).revolve().cut(frame)
    beads = []
    for xb in (-30.0, 30.0):            # dirty face, across the folds, laid through the holding comb's slots
        beads.append(box(xb - 1.25, xb + 1.25, -70, 70, C["pack_z"][0] - 1.0, C["pack_z"][0] + 0.3).intersect(cylinder(C["pack_r"] - 0.5, -40, 0)))
    for xb in (-13.0, 13.0):            # clean face, under the cup's footprint, clear of the spokes (cart_calc.py G)
        beads.append(box(xb - 1.0, xb + 1.0, -70, 70, C["pack_z"][1] - 0.3, C["pack_z"][1] + 1.0).intersect(cylinder(C["pack_r"] - 0.5, -40, 0)).cut(frame))
    zc0 = C["cup_z"][0] + C["floor_t"] + C["scrim_t"]
    carbon = cylinder(C["carbon_r"], zc0, zc0 + 15.5)
    lip = rect_profile(C["lip"][0] + 0.02, 70.80, C["rib_lo"][2] + 0.01, C["rib_lo"][2] + 0.81).revolve()
    return [(frame, GREY), (top, GREY), (pk, CREAM), (pot, POT), (carbon, CARB), (lip, LIP)] + [(b, POT) for b in beads]


def main(which):
    import assembly
    parts, D, _ = assembly.build(verbose=False, only=["lid_glass", "lid_hub_nut", "lid_cartridge", "lid_basket", "lid_rim"])
    keep = {}
    for p in parts:
        keep.setdefault(p.pn, p)
    cart = cartridge(keep)
    out = lambda n: os.path.join(HERE, n)  # noqa: E731
    if "dirty" in which:
        T.picture(cart, out("cart_B_dirty_side.png"), -38, -60,
                  "Rev B cartridge in the hand, dirty side: pack, two hook tabs, two pitch beads, potting ring, lip", below=True)
    if "clean" in which:
        T.picture(cart, out("cart_B_clean_side.png"), 30, -60,
                  "Rev B cartridge, clean side: three spokes (8.0 wide at the ring), cup with carbon and top grid, two clean-face beads")
    if "cook" in which:
        lid = []
        for pn in ("M-D01", "M-C01", "M-C02", "M-H01", "M-H02", "S5", "M-D02", "M-D05", "S1", "S3", "G2", "G6", "S4", "G1", "S7", "BP-17", "S2"):
            if pn in keep:
                lid.append((rot(keep[pn].shape, -rd), R.colour(keep[pn])))
        T.picture(lid + cart, out("cart_B_upturned_basket_off.png"), -62, -60,
                  "r4 lower lid upside down, basket off: what the cook sees (Rev B cartridge)", centre=(0, 0, -25), half_w=95, below=True)
    print("pictures written:", which)


if __name__ == "__main__":
    main(sys.argv[1:] or ["dirty", "clean", "cook"])
