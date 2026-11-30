"""PanHalo P1, round r4, work package "cartridge": the package's own check rows and its pictures.

Definition: proto/docs/r4/R4_cartridge.md Revision B (closed), its check list 10.3 (K1 to K33); brief 10.29, 10.32 item 7
(1.0 x 30 degree lead-in on the cap's chimney top), 10.34 (hook band on the basket's rim; no tell-tale).
Every row is measured on the real solids of a fresh build (lid_cartridge, lid_basket, lid_tools and the neighbours
lid_hub_nut, lid_glass), not on the parameters, unless the row says "calc" (a number the definition's own calculation
script gives, re-run here).

    python3 r4_checks_cart.py                    all rows -> out/r4_checks_cart.txt / .json, exit code 1 on a FAIL
    python3 r4_checks_cart.py --pictures before  pictures of the r3 parts into review/r4_png/cart_before_*.png
    python3 r4_checks_cart.py --pictures after   the same views of the r4 parts, sections, the founder's views
"""
import os
import sys
from math import cos, pi, radians, sin, sqrt

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "review"))

from review.r4_tools import PNG, Rows, build, items, picture, section_items  # noqa: E402

MODS = ["lid_glass", "lid_hub_nut", "lid_cartridge", "lid_basket"]

# true colours of the package's parts in the pictures (part_style.py rows for them are the integration engineer's)
COL = {
    "M-C10": (0.60, 0.60, 0.58, 1.0),     # MJF PA12 natural (undyed) grey
    "M-C11": (0.60, 0.60, 0.58, 1.0),
    "G11": (0.86, 0.84, 0.78, 1.0),       # 0.8 silicone sheet, translucent, shown opaque
    "BP-05": (0.93, 0.90, 0.80, 1.0),     # cream polypropylene media
    "BP-06": (0.12, 0.12, 0.12, 1.0),     # honeycomb carbon
    "BP-06c": (0.55, 0.56, 0.58, 1.0),    # 40-mesh stainless cloth discs
    "BP-05p": (0.80, 0.80, 0.78, 1.0),    # DOWSIL 748 potting and beads (grey-white)
}


def _its(parts, keep=None, drop=()):
    import renders_simple as R
    out = []
    for p in parts:
        if p.shape is None or p.pn.startswith("KO-") or p.pn in drop or (keep and p.pn not in keep):
            continue
        out.append((p.shape, COL.get(p.pn, R.colour(p))))
    return out


def _sec(parts, keep=None, drop=(), cut_y=0.0):
    import renders_simple as R
    from lib import box
    half = box(-400, 400, cut_y, 400, -200, 200)
    out = []
    for p in parts:
        if p.shape is None or p.pn.startswith("KO-") or p.pn in drop or (keep and p.pn not in keep):
            continue
        try:
            x = p.shape.intersect(half)
            if x.Volume() > 1e-6:
                out.append((x, COL.get(p.pn, R.colour(p))))
        except Exception as e:  # noqa
            print("  section: %s skipped (%s)" % (p.pn, e))
    return out


def pictures(stage):
    """The same views before (r3) and after (r4). stage: 'before' or 'after'."""
    parts, D = build(MODS)
    tag = "cart_%s_" % stage
    lid = [p for p in parts if p.pn not in ("M-D01",)]
    centre_parts = [p for p in lid if p.pn not in ("S7",)]
    out = []

    def shot(name, its, *a, **k):
        f = os.path.join(PNG, tag + name + ".png")
        picture(its, f, *a, **k)
        out.append(f)
        print("picture", f)
    # 1. section through the lid's axis (y = 0), the cook's side cut away: cap, cartridge, basket, nut, hub
    shot("section_axis", _sec(centre_parts), 0, -90, "%s: section through the axis (cartridge in the cap and basket)" % stage,
         centre=(42, 0, -12), half_w=42, aspect=0.62, size=(15, 9.3))
    # 2. the founder's view: lid upside down, basket off (from below), cartridge in the cap
    shot("basket_off_below", _its(centre_parts, drop=("M-K01", "BP-28")), -62, -60,
         "%s: lid upside down, basket off: what the cook sees" % stage, centre=(0, 0, -25), half_w=95, below=True)
    # 3. the basket's rim from the side, low (the hook band)
    shot("basket_rim_side", _its(centre_parts), -12, -90, "%s: basket on the cap, seen from the side (rim and cap shoulder)" % stage,
         centre=(0, -74, -25), half_w=22, below=True)
    # 4. the chimney's top (the cap alone), from above
    shot("chimney_top", _its([p for p in parts if p.pn == "M-C01"]), 30, -60, "%s: cap M-C01, the chimney's top edge" % stage,
         centre=(0, 0, 4), half_w=48)
    return out


def run(parts=None, D=None):
    raise NotImplementedError("rows are added in step 4")


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--pictures" in a:
        pictures(a[a.index("--pictures") + 1])
        sys.exit(0)
    sys.exit(run().report())
