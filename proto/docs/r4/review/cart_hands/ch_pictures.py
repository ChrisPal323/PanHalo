"""Lens review of the cartridge (founder's eye, user's hands): pictures of what the founder and the cook see.
Builds the cartridge exactly as R4_cartridge.md section 10.2 (the definition's own mock-up functions, imported unchanged),
puts it into the r3 lower lid (glass, rim, hub, nut, cap, nozzle ring, basket with the 8.0 tell-tale notch cut in),
adds the pleat pack (r3 pack cut to dia 134), the potting ring, the two pitch beads of DOWSIL 748 and the carbon,
and renders in the colours the definition names (frame natural grey MJF). Run: python3 ch_pictures.py [names]
"""
import os
import sys
from math import radians, cos, sin

HERE = os.path.dirname(os.path.abspath(__file__))
LID = os.path.abspath(os.path.join(HERE, "..", "..", "lid"))
CAD = os.path.abspath(os.path.join(HERE, "..", "..", "..", "..", "cad", "p1"))
sys.path[:0] = [CAD, os.path.join(CAD, "review"), LID]

import cart_mockup as M  # noqa: E402  (the definition's mock-up, unchanged)
from lib import box, cylinder, rect_profile, rot  # noqa: E402
from params import P  # noqa: E402
import r4_tools as T  # noqa: E402
import renders_simple as R  # noqa: E402

GREY = (0.60, 0.60, 0.58, 1.0)        # MJF PA12 natural (undyed) grey, as the definition orders it
CREAM = (0.92, 0.90, 0.83, 1.0)       # pleat media
POT = (0.78, 0.78, 0.76, 1.0)         # DOWSIL 748, grey/translucent when cured (drawn opaque light grey)
CARB = (0.12, 0.12, 0.12, 1.0)
LIP = (0.85, 0.83, 0.78, 1.0)
rd = P["nut_rot"]


def cartridge():
    C = M.C
    frame, _ = M.build_frame()
    top = M.build_top_grid()
    return frame, top


def build_all():
    import assembly
    parts, D, _ = assembly.build(verbose=False, only=["lid_glass", "lid_hub_nut", "lid_cartridge", "lid_basket", "lid_rim"])
    keep = {}
    for p in parts:
        keep.setdefault(p.pn, p)
    C = M.C
    frame, top = cartridge()
    # pack: the r3 pleat pack (46 pleats at 3.0, folds along y in the cap frame) cut to dia 134 and notched at the three webs
    pk = rot(keep["BP-05"].shape, -rd).intersect(cylinder(C["pack_r"], -40, 0)).cut(frame)
    for a in C["spoke_ang"]:
        pk = pk.cut(rot(box(64.0, 68.0, -3.0, 3.0, -40, 0), a))
    pot = rect_profile(C["pack_r"] - C["pot_w"], C["ring_r"][0], C["pack_z"][0] - 0.3, C["pack_z"][0] + 0.2).revolve().cut(frame)
    # two pitch beads of DOWSIL 748 across the fold tips of the dirty face at y = +-30 (R4_cartridge.md 10.6 item 2), 2.5 wide, 1.2 proud
    beads = []
    for yb in (-30.0, 30.0):
        b = box(-70, 70, yb - 1.25, yb + 1.25, C["pack_z"][0] - 1.2, C["pack_z"][0] + 0.5).intersect(cylinder(C["pack_r"] - 0.5, -40, 0))
        beads.append(b)
    zc0 = C["cup_z"][0] + C["floor_t"] + C["scrim_t"]
    carbon = cylinder(C["carbon_r"], zc0, zc0 + 15.5)
    lip = rect_profile(C["lip"][0] + 0.02, 70.80, C["rib_lo"][2] + 0.05, C["rib_lo"][2] + 0.85).revolve()   # drawn flat to the bore (as folded, in plan)
    cart = [(frame, GREY), (top, GREY), (pk, CREAM), (pot, POT), (carbon, CARB), (lip, LIP)] + [(b, POT) for b in beads]
    # the basket with the tell-tale notch: 8.0 wide through the wall from the rim top z -22.5 to z -31.0, at 0 deg of the cap frame
    bk = rot(keep["M-K01"].shape, -rd)
    notch = box(72.5, 76.5, -4.0, 4.0, -31.0, -20.0)
    bk_n = bk.cut(notch)
    lid = {}
    for pn in ("M-D01", "M-C01", "M-C02", "M-H01", "M-H02", "S5", "M-D02", "M-D05", "S1", "S3", "G2", "G6", "S4", "BP-50(lid)", "G1", "S7", "BP-17", "S2"):
        if pn in keep:
            lid[pn] = (rot(keep[pn].shape, -rd), R.colour(keep[pn]))
    bk_col = R.colour(keep["M-K01"])
    mesh = (rot(keep["BP-28"].shape, -rd), R.colour(keep["BP-28"]))   # the basket's bonded mesh goes with the basket
    return lid, cart, (bk_n, bk_col), mesh


def main(which):
    lid, cart, bkn, mesh = build_all()
    others = list(lid.values())
    out = lambda n: os.path.join(HERE, n)  # noqa
    if "cook" in which:
        # upturned lower lid, basket off: what the cook sees (compare cart_use/r3_lid_below_basket_off.png)
        T.picture(others + cart, out("ch_01_upturned_basket_off.png"), -62, -60,
                  "r4 lower lid upside down, basket off: what the cook sees (cartridge as R4_cartridge.md, frame natural grey)",
                  centre=(0, 0, -25), half_w=95, below=True)
    if "dirty" in which:
        T.picture(cart, out("ch_02_cartridge_dirty_side.png"), -38, -60,
                  "the cartridge in the hand, dirty side (pack, two tabs, two pitch beads, potting ring)", below=True)
    if "clean" in which:
        T.picture(cart, out("ch_03_cartridge_clean_side.png"), 30, -60,
                  "the cartridge in the hand, clean side (spokes, cup with carbon, top grid)")
    if "notch" in which:
        # lid right way up, the founder's look from the side through the glass at the basket's notch (notch at +x)
        T.picture(others + cart + [bkn, mesh], out("ch_04_notch_through_glass.png"), 12, 0,
                  "lid on a pan, seen from the side through the glass: the basket's tell-tale notch (8.0 wide) at the centre",
                  centre=(70, 0, -28), half_w=40)
    if "updown" in which:
        # the cook's look at the notch with the lid upside down (the rim and the glass left out: they would stand in front)
        near = [lid[pn] for pn in ("M-C01", "M-C02", "M-H02", "S5") if pn in lid]
        T.picture(near + cart + [bkn, mesh], out("ch_05_notch_upturned.png"), -55, 0,
                  "lid upside down, basket on: the tell-tale through the notch (grey band = cartridge in)",
                  centre=(74, 0, -28), half_w=22, below=True)
        T.picture(near + [bkn, mesh], out("ch_06_notch_no_cartridge.png"), -55, 0,
                  "the same, no cartridge in: what the tell-tale shows",
                  centre=(74, 0, -28), half_w=22, below=True)


if __name__ == "__main__":
    main(sys.argv[1:] or ["cook", "dirty", "clean", "notch", "updown"])
