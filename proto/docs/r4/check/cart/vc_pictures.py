"""V-cart independent check: pictures of the r4 cartridge package as the founder will look at the STEP.

    cd proto/docs/r4/check/cart && python3 vc_pictures.py      -> png/vc_*.png (this folder)

Whole lower lid from above, the side, low angles and below; the lid upside down with the basket off; sections through a spoke,
a tab, the lip and the cup; the cartridge alone; the basket's band; the chimney's lead-in; the cap's inside with the cartridge
out; the tools in use. Colours: part_style.py, with the package's grey frame / cream pack / grey potting where the shared
style file has no row yet (the integration engineer's), as in r4_checks_cart.
"""
import copy
import os
import sys

from vc_common import OUT, V, box, build_retry, rot

PNGD = os.path.join(OUT, "png")
os.makedirs(PNGD, exist_ok=True)
parts, D = build_retry(["lid_glass", "lid_hub_nut", "lid_cartridge", "lid_basket", "lid_tools"])
from params import P  # noqa: E402
from review.r4_tools import picture  # noqa: E402
import renders_simple as RS  # noqa: E402

COL = {"M-C10": (0.60, 0.60, 0.58, 1.0), "M-C11": (0.60, 0.60, 0.58, 1.0), "G11": (0.86, 0.84, 0.78, 1.0),
       "BP-05": (0.93, 0.90, 0.80, 1.0), "BP-06": (0.12, 0.12, 0.12, 1.0)}
rd = P["nut_rot"]
only = sys.argv[1:]


def col(p):
    if p.name == "carbon-cloth-discs":
        return (0.55, 0.56, 0.58, 1.0)
    return COL.get(p.pn, RS.colour(p))


def its(ps, drop=(), a=0.0):
    return [(rot(p.shape, a) if a else p.shape, col(p)) for p in ps if p.shape is not None and p.pn not in drop and not p.pn.startswith("KO-")]


def sec(ps, a=0.0, drop=(), cut_y=0.0):
    half = box(-400, 400, cut_y, 400, -200, 200)
    out = []
    for p in ps:
        if p.shape is None or p.pn in drop or p.pn.startswith("KO-"):
            continue
        s = rot(p.shape, a) if a else p.shape
        x = s.intersect(half)
        if x.Solids():
            out.append((x, col(p)))
    return out


def shot(name, it, elev, azim, title, **k):
    if only and name not in only:
        return
    fn = os.path.join(PNGD, "vc_%s.png" % name)
    picture(it, fn, elev, azim, title, **k)
    print("picture", fn, flush=True)


lid = [p for p in parts if p.shape is not None]
glassless = [p for p in lid if p.pn not in ("M-D01",)]
# the whole lower lid as the founder opens the STEP
shot("01_lid_above", its(lid), 55, -60, "lower lid from above (glass see-through): what of the cartridge package shows")
shot("02_lid_side_low", its(lid), 4, -90, "lower lid from the cook's side, eye at the rim")
shot("03_lid_below", its(lid), -50, -60, "lower lid from below (pan side): basket, mesh", below=True)
shot("04_lid_below_steep", its(lid), -85, -90, "lower lid straight from below", below=True)
# upside down, basket off: the change
shot("05_basket_off_below", its(glassless, drop=("M-K01", "BP-28")), -62, -60, "upturned lid, basket off: the cartridge as the cook sees it",
     centre=(0, 0, -25), half_w=95, below=True)
shot("06_basket_off_tab_close", its(glassless, drop=("M-K01", "BP-28")), -55, -120, "close-up: a finger tab and its hook lip, basket off",
     centre=(0, -66, -33), half_w=14, below=True, tol=0.01, ang=0.05)
shot("07_cartridge_out_cap_inside", its([p for p in glassless if p.pn not in ("M-C10", "M-C11", "G11", "BP-05", "BP-06", "M-K01", "BP-28")]), -62, -60,
     "cartridge and basket out: the cap's inside and the chimney (to be wiped)", centre=(0, 0, -20), half_w=95, below=True)
# sections (cap frame: the 0 deg spoke on +x; section plane y = 0, back half kept, seen from azim -90)
cf = -rd
shot("08_section_spoke", sec(glassless, a=cf), 0, -90, "section through a spoke (0 deg): cap, frame, pack, cup, carbon, basket",
     centre=(48, 0, -14), half_w=34, aspect=0.6, size=(15, 9))
shot("09_section_lip", sec(glassless, a=cf), 0, -90, "close-up section at the spoke: lip on the skirt bore, ring, flange on the ledge, band",
     centre=(71.0, 0, -26.5), half_w=6.5, aspect=0.8, tol=0.005, ang=0.03)
shot("10_section_tab", sec(glassless, a=cf - 90.0), 0, -90, "section through a tab (90 deg): hook lip, fingernail slot, ledge",
     centre=(68, 0, -32), half_w=7, aspect=0.8, tol=0.005, ang=0.03)
shot("11_section_cup", sec(glassless, a=cf - 45.0), 0, -90, "section at 45 deg: cup in the chimney, top grid, plug stops, floor grid",
     centre=(28, 0, -4), half_w=14, aspect=1.0, tol=0.01, ang=0.05)
shot("12_section_spoke_foot", sec(glassless, a=cf), 0, -90, "close-up section at the spoke: foot under the cup, chimney mouth",
     centre=(33, 0, -16), half_w=6, aspect=0.8, tol=0.005, ang=0.03)
shot("13_section_leadin", sec([p for p in parts if p.pn == "M-C01"], a=cf - 15.0), 0, -90, "close-up section: the chimney's top outer edge (lead-in)",
     centre=(34.5, 0, 7.4), half_w=2.2, aspect=0.8, tol=0.005, ang=0.03)
# the cartridge alone
cart = [p for p in parts if p.pn in ("M-C10", "M-C11", "G11", "BP-05", "BP-06")]
shot("14_cartridge_dirty", its(cart, a=cf), -35, -60, "replacement cartridge, dirty side", below=True)
shot("15_cartridge_clean", its(cart, a=cf), 40, -60, "replacement cartridge, clean side")
shot("16_cartridge_low_side", its(cart, a=cf), 3, -75, "replacement cartridge from the side, low")
fr = [p for p in parts if p.pn == "M-C10"]
shot("17_frame_above", its(fr, a=cf), 50, -40, "frame M-C10 alone from above (as printed)")
shot("18_frame_below", its(fr, a=cf), -50, -40, "frame M-C10 alone from below", below=True)
shot("19_frame_hub_close", its(fr, a=cf), 35, -150, "frame: spoke roots at the cup and the notches", centre=(25, 0, -6), half_w=20)
# basket band and cap
shot("20_band_side_low", its(glassless), -10, -90, "basket rim and hook band from the side, low (lid upright)", centre=(0, -75, -25), half_w=12, below=True)
shot("21_basket_alone", its([p for p in parts if p.pn in ("M-K01", "BP-28")]), 30, -60, "basket M-K01 alone (hand wash): band, ledge, beads")
shot("22_cap_chimney", its([p for p in parts if p.pn == "M-C01"]), 35, -30, "cap M-C01: chimney top with its lead-in", centre=(0, 0, 4), half_w=45)
# tools in use
tl = D["lid_tools"]["variants"]
cart_frame = D["lid_cartridge"]["cart"]["c10"]
tit = [(tl["M-X02c"].shape, (0.85, 0.3, 0.2, 1.0)), (cart_frame, COL["M-C10"])]
shot("23_tool_comb_on_frame", tit, -45, -60, "holding comb M-X02c on the frame's flange (frame alone)", below=True)
X9 = P["r4_lid"]["x09"]
frs = cart_frame.rotate(V(0, 0, 0), V(1, 0, 0), 180.0).translate(V(0, 0, X9["base_t"] + X9["h"] - (-P["r4_lid"]["c10_ring_z"][1])))
shot("24_tool_stand", [(tl["M-X09"].shape, (0.85, 0.3, 0.2, 1.0)), (frs, COL["M-C10"])], 20, -60, "frame upside down on the potting stand M-X09")
shot("25_tools_x01_x08", [(tl["M-X01"].shape, (0.85, 0.3, 0.2, 1.0)), (tl["M-X08"].shape.translate(V(170, 0, 0)), (0.2, 0.5, 0.85, 1.0))], 40, -60,
     "disc guide M-X01 (left) and lip template M-X08 (right)")
print("done")
