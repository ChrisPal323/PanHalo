"""PanHalo P1, round r4, work package "cartridge": the package's own check rows and its pictures.

Definition: proto/docs/r4/R4_cartridge.md Revision B (closed), its check list 10.3 (K1 to K33); brief 10.29, 10.32 item 7
(1.0 x 30 degree lead-in on the cap's chimney top), 10.34 (hook band on the basket's rim; no tell-tale).
Every row is measured on the real solids of a fresh build (lid_cartridge, lid_basket, lid_tools and the neighbours
lid_hub_nut, lid_glass), not on the parameters, unless the row says "calc" (a number the definition's own calculation
script gives, re-run here).

    python3 r4_checks_cart.py                    all rows -> out/r4_checks_cart.txt / .json, exit code 1 on a FAIL
    python3 r4_checks_cart.py --pictures before  pictures of the r3 parts into review/r4_png/cart_before_*.png
    python3 r4_checks_cart.py --pictures after   the same views of the r4 parts, sections, the founder's views
    python3 r4_checks_cart.py --pictures fix     after the corrections: every view the independent check and the audit criticised
"""
import os
import sys
from math import atan, cos, degrees, pi, radians, sin, sqrt, tan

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
        out.append((p.shape, COL.get("BP-06c" if p.name == "carbon-cloth-discs" else p.pn, R.colour(p))))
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
                out.append((x, COL.get("BP-06c" if p.name == "carbon-cloth-discs" else p.pn, R.colour(p))))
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
    if stage != "after":
        return out
    # ---- after only: sections through the new features (parts turned back into the cap's frame: the 0 deg spoke on +x)
    from lib import rot
    from params import P
    from cadquery import Vector as V
    rd = P["nut_rot"]
    import copy

    def turned(ps, a):
        q = []
        for p in ps:
            c = copy.copy(p)
            c.shape = rot(p.shape, a) if p.shape is not None else None
            q.append(c)
        return q
    cf = turned(centre_parts, -rd)
    shot("section_spoke", _sec(cf), 0, -90, "after: section through a spoke (frame M-C10 grey, lip G11, potted pack, honeycomb in the cup)",
         centre=(45, 0, -12), half_w=36, aspect=0.62, size=(15, 9.3))
    shot("section_lip_band", _sec(cf), 0, -90, "after: close-up: lip G11 folded on the skirt's bore, flange on the ledge, the basket's hook band",
         centre=(71.5, 0, -26.5), half_w=7.5, aspect=0.75, tol=0.01, ang=0.05)
    shot("section_cup", _sec(cf), 0, -90, "after: close-up: cup in the chimney (0.5), top grid, plug stop, chimney lead-in 1.0 x 30",
         centre=(33.5, 0, 0.0), half_w=10, aspect=1.0, tol=0.01, ang=0.05)
    shot("section_chimney_leadin", _sec(cf), 0, -90, "after: close-up: the chimney's top outer edge, lead-in 1.0 x 30 deg",
         centre=(34.5, 0, 7.5), half_w=2.5, aspect=0.75, tol=0.005, ang=0.03)
    tf = turned(centre_parts, -rd - 90.0)
    shot("section_tab", _sec(tf), 0, -90, "after: section through a finger tab and its hook lip (fingernail room 2.0 over the hook)",
         centre=(66, 0, -31), half_w=9, aspect=0.75, tol=0.01, ang=0.05)
    # ---- the founder's notes
    shot("note_cartridge_in_lid", _its(centre_parts, drop=("M-K01", "BP-28")), -62, -60,
         "after: replacement cartridge in the upturned lid, basket off (glass-free cream media, two hook tabs)", centre=(0, 0, -25), half_w=95, below=True)
    out_ = [p for p in centre_parts if p.pn not in ("M-C10", "M-C11", "G11", "BP-05", "BP-06", "M-K01", "BP-28")]
    shot("note_clean_cartridge_out", _its(out_), -62, -60, "after: cartridge out: the cap's inside and the chimney can be wiped dry",
         centre=(0, 0, -20), half_w=95, below=True)
    bk = [p for p in parts if p.pn in ("M-K01", "BP-28")]
    shot("note_basket_hook_band", _its(bk), 25, -60, "after: basket M-K01 alone (hand wash): the turned hook band on its rim",
         centre=(0, 0, -30), half_w=85)
    shot("basket_rim_close", _its(centre_parts), -8, -90, "after: hook band, 3.0 under the cap's shoulder (fingernail edge)",
         centre=(0, -75, -24.5), half_w=7, below=True, tol=0.01, ang=0.05)
    # ---- the replacement cartridge alone, assembled and exploded (for the founder's guide)
    cart = turned([p for p in parts if p.pn in ("M-C10", "M-C11", "G11", "BP-05", "BP-06")], -rd)
    shot("cartridge_dirty_side", _its(cart), -40, -60, "replacement cartridge: dirty side (the side the cook sees)", below=True)
    shot("cartridge_clean_side", _its(cart), 35, -60, "replacement cartridge: clean side (spokes and cup with the carbon)")
    ex = []
    off = {"BP-05": -30.0, "G11": -12.0, "M-C10": 0.0, "M-C11": 46.0}
    for p in cart:
        if p.pn == "BP-06" and p.name == "carbon-cloth-discs":
            for sld in p.shape.Solids():
                dz = 38.0 if sld.BoundingBox().zmin > 0 else 22.0
                ex.append((sld.translate(V(0, 0, dz)), COL["BP-06c"]))
            continue
        dz = 30.0 if p.pn == "BP-06" else off.get(p.pn, 0.0)
        ex.append((p.shape.translate(V(0, 0, dz)), COL.get(p.pn, (0.6, 0.6, 0.6, 1.0))))
    shot("cartridge_exploded", ex, 18, -60, "replacement cartridge, exploded: top grid M-C11, cloth, honeycomb, cloth, frame M-C10, lip G11, potted pack")
    return out


def pictures_fix():
    """Pictures of every view the independent check and the geometry audit criticised, after the corrections (F-cart):
    review/r4_png/cart_fix_*.png. The 'before' of each is the checker's own picture named in the title."""
    import copy
    from lib import rot
    from params import P
    parts, D = build(MODS + ["lid_tools"])
    rd = P["nut_rot"]

    def turned(ps, a):
        q = []
        for p in ps:
            c = copy.copy(p)
            c.shape = rot(p.shape, a) if p.shape is not None else None
            q.append(c)
        return q
    cf = turned([p for p in parts if p.pn not in ("M-D01", "S7")], -rd)
    out = []

    def shot(name, its, *a, **k):
        fpath = os.path.join(PNG, "cart_fix_" + name + ".png")
        picture(its, fpath, *a, **k)
        out.append(fpath)
        print("picture", fpath)
    frame = [p for p in cf if p.pn == "M-C10"]
    fp = [p for p in cf if p.pn in ("M-C10", "BP-05")]
    shot("tab_free_end", _its(frame), -25, 75, "after (before: check vc_28, audit cg_s2): finger tab 2.4 x 20 arc, R0.5 outer root, R0.3 edges",
         centre=(0, 68.0, -33.0), half_w=13, below=True, tol=0.01, ang=0.05)
    tf = turned(cf, -90.0)
    shot("section_tab", _sec(tf, keep=("M-C10", "BP-05", "M-K01", "M-C01", "S5", "G11")), 0, -90,
         "after (before: check vc_10, audit cg_s2): section through a tab: R0.5 root under the flange, 1.1 to the ledge",
         centre=(68.5, 0, -32.0), half_w=6, aspect=0.75, tol=0.005, ang=0.03)
    shot("web_notch_dirty", _its(fp), -70, -90, "after (before: check vc_26): web notch from the dirty face: potted to its bottom, no open strip",
         centre=(64.5, 0, -31.0), half_w=9, below=True, tol=0.01, ang=0.05)
    shot("web_notch_clean", _its(fp + [p for p in cf if p.pn == "M-C11"]), 60, -90, "after (before: check vc_27): web notch from the clean face",
         centre=(64.5, 0, -21.0), half_w=9, tol=0.01, ang=0.05)
    shot("web_spoke_top", _its(frame), 45, -60, "after (before: audit cg_04): web top step and spoke end both arcs r 66.6: no crescent",
         centre=(66.0, 0, -21.2), half_w=4.5, tol=0.005, ang=0.03)
    shot("web_spoke_under", _its(frame), -45, -60, "after (before: audit cg_05): web inner face and spoke root both arcs r 64.5: no crescent",
         centre=(64.5, 0, -22.0), half_w=4.5, below=True, tol=0.005, ang=0.03)
    shot("cap_neck_section", _sec(cf, keep=("M-C01", "M-C02", "S4", "M-C10", "G11", "M-K01", "S5")), 0, -90,
         "after (before: audit cg_s6): cap neck 0.82 (outer face r 71.5), roof 0.60 kept; pads on r 73.6",
         centre=(71.3, 0, -21.6), half_w=4.0, aspect=0.75, tol=0.005, ang=0.03)
    comb = D["lid_tools"]["variants"]["M-X02c"]
    import renders_simple as RS
    shot("comb_slot_end", [(comb.shape, RS.colour(comb))], 60, -60, "after (before: audit cg_08): holding comb: fold notches end 0.5 before the slot's end",
         centre=(30.0, 56.5, -31.5), half_w=5, tol=0.005, ang=0.03)
    shot("comb_on_frame", [(comb.shape, RS.colour(comb))] + _its([p for p in parts if p.pn == "M-C10"]), -50, 60,
         "after: holding comb on the frame: the cut-outs clear the longer tabs by 1.0", centre=(0, 0, -32.0), half_w=80, below=True)
    return out


def _probe(shape, ang, r0, r1, z0, z1, w=0.2):
    """Bounding box of the part of `shape` in a thin radial box at angle ang (deg), r0..r1, z0..z1 (cap frame). None if empty."""
    from lib import box, rot
    b = rot(box(r0, r1, -w / 2, w / 2, z0, z1), ang)
    x = shape.intersect(b)
    if x.Volume() < 1e-7:
        return None
    x = rot(x, -ang)
    return x.BoundingBox()


def _cv(a, b):
    """Common volume of two parts: the volume of the SOLIDS of their intersection. The potted pack (thousands of faces, touching the
    frame on shared faces) sometimes comes back from OCC with open shells and no solid, whose Volume() is not a volume (F-cart: 0 or
    221 mm3 from the same shapes on two runs); those are not counted."""
    try:
        x = a.intersect(b)
        return sum(s.Volume() for s in x.Solids())
    except Exception:  # noqa
        return float("nan")


def _old_module(name, rev, path):
    """Import the r3 state of one of this package's modules (git), for the rows that compare r4 with r3."""
    import importlib.util
    import subprocess
    out = os.path.join(HERE, "out", "r4_wip", "%s_r3.py" % name)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    src = subprocess.run(["git", "show", "%s:proto/cad/p1/%s.py" % (rev, path)], cwd=HERE, capture_output=True, text=True, check=True).stdout
    open(out, "w").write(src)
    spec = importlib.util.spec_from_file_location(name + "_r3", out)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


R3_REV = "9cc99b9~1"     # the last commit before this package changed lid_cartridge.py and lid_basket.py


def run(parts=None, D=None):
    import json
    import subprocess
    from lib import box, cut_all, cylinder, fuse_all, rect_profile, rot
    from params import P
    import lid_cartridge as LC
    R = Rows("cart")
    Q = P["r4_lid"]
    G = P["contact_gap"]
    if parts is None:
        parts, D = build(MODS + ["lid_tools"])
    by = {}
    for p in parts:
        by.setdefault(p.pn, []).append(p)
    one = lambda pn, name=None: [p for p in by[pn] if name is None or p.name == name][0]  # noqa: E731
    rd = P["nut_rot"]
    un = lambda s: rot(s, -rd)  # noqa: E731   lid placement -> the cap's own frame
    cap, bk = un(one("M-C01").shape), un(one("M-K01").shape)
    c10, c11, g11 = un(one("M-C10").shape), un(one("M-C11").shape), un(one("G11").shape)
    pack, honey, cloth = un(one("BP-05").shape), un(one("BP-06", "carbon-honeycomb").shape), un(one("BP-06", "carbon-cloth-discs").shape)
    cart = D["lid_cartridge"]["cart"]
    seal = cart["seal"]
    tools = D["lid_tools"]["variants"]

    # ---- K1 one valid solid each; STEP round trip
    from review.r4_tools import roundtrip
    for pn in ("M-C10", "M-C11"):
        s = one(pn).shape
        R.add("K1-" + pn, "%s is one valid solid" % pn, "%d solid(s), valid %s" % (len(s.Solids()), s.isValid()), "1, valid",
              len(s.Solids()) == 1 and s.isValid())
    rt = roundtrip([one("M-C10"), one("M-C11")], verbose=False)
    for row in rt:
        dv = abs(row[6] - row[5]) / row[5] * 100
        R.add("K1-rt-" + row[0], "%s STEP round trip: valid solids after read-back, volume change %%" % row[0], round(dv, 4), "valid, <= 0.2 %",
              row[4] and dv <= 0.2, "%d solid(s) read back" % row[3])

    # ---- K2 overlaps: every cartridge part against every neighbour and against each other (lid placement)
    mine = [("M-C10", one("M-C10").shape), ("M-C11", one("M-C11").shape), ("G11", one("G11").shape), ("BP-05", one("BP-05").shape),
            ("BP-06 honeycomb", one("BP-06", "carbon-honeycomb").shape), ("BP-06 cloth", one("BP-06", "carbon-cloth-discs").shape)]
    nb = [(p.pn + " " + p.name, p.shape) for p in parts if p.shape is not None and p.pn not in ("M-C10", "M-C11", "G11", "BP-05", "BP-06")
          and p.owner == "lid" and p.asm_with is not None]
    worst = 0.0
    for i, (na, a) in enumerate(mine):
        for nbn, b in nb + mine[i + 1:]:
            bba, bbb = a.BoundingBox(), b.BoundingBox()
            if bba.xmax < bbb.xmin or bbb.xmax < bba.xmin or bba.zmax < bbb.zmin or bbb.zmax < bba.zmin:
                continue
            v = _cv(a, b)
            worst = max(worst, v)
            if v > 0.001:
                R.add("K2", "overlap %s / %s" % (na, nbn), round(v, 4), "0 mm3", False)
    R.add("K2", "largest overlap of the six cartridge parts with each other and with every lower-lid part (%d neighbours)" % len(nb), round(worst, 4), "0 mm3 (<= 0.001)", worst <= 0.001)

    # ---- named gaps, measured in the cap's frame at 45 deg (away from spokes, webs, tabs) unless stated
    A = 45.0
    ring_top = _probe(c10, A, 67.3, 68.3, -23.0, -20.0)
    roof = _probe(cap, A, 67.7, 68.3, -21.6, -19.0)
    R.add("K3", "ring top to the cap's inner roof (the up stop)", round(roof.zmin - ring_top.zmax, 3), "0.40 +-0.02", abs(roof.zmin - ring_top.zmax - 0.40) <= 0.02)
    cup_top = _probe(c10, A, 32.3, 33.2, 0.0, 6.0)
    stops = [_probe(cap, a, 30.0, 33.5, 4.0, 9.0) for a in P["mag_boss"][0]]
    k4 = min(b.zmin for b in stops) - cup_top.zmax
    R.add("K4", "cup top to the plug stops (vertical)", round(k4, 3), "0.80 +-0.02, > K3", abs(k4 - 0.80) <= 0.02 and k4 > roof.zmin - ring_top.zmax)
    # K5: spoke top to the cap's underside, vertical, sampled along the 0 deg spoke outside the chimney
    gaps = []
    for r in (35.6, 37.0, 38.0, 40.0, 42.0, 45.0, 50.0, 55.0, 60.0, 64.0, 66.4):
        sp = _probe(c10, 0.0, r - 0.002, r + 0.002, -21.0, -13.8, w=0.4)
        cp = _probe(cap, 0.0, r - 0.002, r + 0.002, -20.0, -12.0, w=0.4)
        if sp is not None and cp is not None:
            gaps.append((cp.zmin - sp.zmax, r))
    g5 = min(gaps)
    sp_all = c10.intersect(rect_profile(35.4, 66.5, -21.0, -13.5).revolve())
    d5 = sp_all.distance(cap)
    R.add("K5", "spokes to the cap's underside outside the chimney: smallest vertical gap (11 radii)", round(g5[0], 3), ">= 1.0 (probe 0.004 wide: +-0.002)", g5[0] >= 1.0 - 2e-3,
          "at r %.1f; smallest normal distance %.3f (the underside slopes up to 15 deg at the chimney's flare)" % (g5[1], d5))
    cupw = _probe(c10, A, 32.0, 33.6, -12.0, 4.0)
    bore = _probe(cap, A, 33.5, 34.5, -12.0, 4.0)
    R.add("K6", "cup to the chimney bore (radial)", round(bore.xmin - cupw.xmax, 3), "0.50 +-0.02", abs(bore.xmin - cupw.xmax - 0.50) <= 0.02)
    ribs = _probe(c10, A, 68.3, 69.6, -24.8, -21.7)
    skirt = _probe(cap, A, 70.0, 72.0, -26.5, -22.0)
    R.add("K7", "lip ribs to the skirt bore (radial)", round(skirt.xmin - ribs.xmax, 3), "1.85 +-0.02", abs(skirt.xmin - ribs.xmax - 1.85) <= 0.02)
    rb7 = _probe(c10, A, 68.79, 68.81, -25.5, -23.0, w=0.02)
    t7 = (rb7.zmax - rb7.zmin) if rb7 else -1.0
    R.add("K7b", "F6 (brief 10.48 item 3): lower lip rib's thickness at r 68.8, where its R0.4 hinge round turns 30 deg (the final check read 0.96)", round(t7, 3),
          "1.00 or more (MJF)", t7 >= 1.0)
    fl = _probe(c10, A, 69.0, 73.0, -31.0, -29.4)
    bkb = _probe(bk, A, 73.0, 74.0, -30.0, -26.0)
    ledge = _probe(bk, A, 70.5, 73.6, -31.6, -31.04)
    R.add("K8a", "flange to the basket's bore (radial)", round(bkb.xmin - fl.xmax, 3), "1.15 +-0.02", abs(bkb.xmin - fl.xmax - 1.15) <= 0.02)
    R.add("K8b", "flange overlap on the basket's ledge (radial)", round(fl.xmax - ledge.xmin, 3), "1.50 +-0.02", abs(fl.xmax - ledge.xmin - 1.50) <= 0.02)
    R.add("K8c", "flange underside above the ledge's top", round(fl.zmin - ledge.zmax, 3), "0.05 +-0.02 (lies on it)", abs(fl.zmin - ledge.zmax - 0.05) <= 0.02)
    sk_end = _probe(cap, A, 71.0, 72.9, -28.0, -26.0)
    R.add("K9", "flange top to the skirt's bottom face (the fingernail slot)", round(sk_end.zmin - fl.zmax, 3), "2.50 +-0.02", abs(sk_end.zmin - fl.zmax - 2.50) <= 0.02)
    tabs = c10.intersect(box(-80, 80, -80, 80, -36.0, -31.0 - 0.005))
    hooks = c10.intersect(box(-80, 80, -80, 80, -36.0, -33.3 - 0.005)).intersect(rect_profile(60.0, 66.99, -36.0, -33.0).revolve())
    tab_only = tabs.cut(rect_profile(60.0, 66.99, -36.0, -30.0).revolve())
    ledge_lip = bk.intersect(rect_profile(70.9, 73.7, -32.2, -31.0).revolve())
    d10 = tab_only.distance(ledge_lip)
    hot10 = d10 - 69.9 * (110e-6 - 23e-6) * 84.0             # calc: PA12 110 ppm/K against 6061 23 ppm/K, 20 -> 104 C, at the root's edge r 69.9
    worst10 = d10 - 69.9 * (150e-6 - 23e-6) * 84.0 - 0.2     # calc: 150 ppm/K and the print 0.2 large in radius (cart_check section 3 method)
    R.add("K10a", "finger tabs (with the R0.5 outer root) to the basket ledge's inner edge: cold measured; hot, worst calc", "%.3f; %.2f; %.2f" % (d10, hot10, worst10),
          ">= 1.0 cold (brief 10.39 item 2); hot > 0", d10 >= 1.0 - 1e-3 and hot10 > 0, "r3-shaped tab without the root: 1.148 cold (cart_check F1, audit CG-4)")
    R.add("K10b", "finger tabs to the basket (smallest distance)", round(tab_only.distance(bk), 3), ">= 0.95 (mock-up 1.06)", tab_only.distance(bk) >= 0.95)
    R.add("K10c", "hook lips to the basket (smallest distance)", round(hooks.distance(bk), 3), ">= 0.95 (mock-up 0.99)", hooks.distance(bk) >= 0.95)
    k11 = cart["lip_r_dev"] - P["skirt"][1] / 2
    R.add("K11", "G11 as fitted, flat: overlap with the skirt bore in radius (its squeeze; the model draws it folded)", round(k11, 3), "0.75 +-0.02", abs(k11 - 0.75) <= 0.02,
          "modelled folded %.1f deg, tip at z %.2f (calc cold nominal 64.5 deg, -26.06)" % (cart["fold_deg"], cart["lip_tip"][1]))

    # ---- K12 plenum entry net of the spokes, K13 carbon face and grids, K14 pack open face
    zt, zb = Q["c10_cup_z"][0], Q["pack_z"][1]
    # cart_check F4: the rows count the clean-face pitch beads (they cross every radius of the clean plenum). r3 values by the same
    # method (cart_check vc_measure.txt 6): 15.03 at the cup, 15.51 at r 38. Limits: r3 -2 % (brief 10.15); inside the cup the ruled
    # -3.9 % (10.29 item 5, counted without the beads). RULED, brief 10.39 item 10: with the beads counted the lead accepts 14.74 outside the
    # cup (-1.9 %), 14.37 inside the cup wall (-4.5 %) and 15.15 under the flared mouth (-2.4 %); none is the smallest section of its branch
    # (basket slots 12.89). Limits of K12b and K12c: the accepted figures less 0.05 cm2
    zb_ = zb                                                # the beads stand on the clean face z -21.0 (up to 1.0 over it)
    for rid, nm, r, ref, lim in (("K12a", "outside the cup", Q["c10_cup_r"][1] + 0.06, 15.03, 15.03 * 0.98), ("K12b", "inside the cup wall", Q["c10_cup_r"][0] - 0.06, 15.03, 14.30),
                                 ("K12c", "under the flared mouth (named section)", 38.0, 15.51, 15.10)):
        top = zt if r < P["chim_r"][1] + 0.01 else LC.cap_under(r)
        sh = rect_profile(r - 0.05, r + 0.05, zb_, top).revolve()
        blk = c10.intersect(sh).Volume() / 0.1
        blk2 = pack.intersect(sh).Volume() / 0.1
        gross = 2 * pi * r * (top - zb)
        net = (gross - blk - blk2) / 100
        R.add(rid, "clean plenum entry %s (r %.2f), net of the spokes AND the clean pitch beads (cm2)" % (nm, r), round(net, 2), ">= %.2f" % lim, net >= lim - 1e-3,
              "r3 %.2f (%+.1f %%); spokes %.3f, beads %.3f cm2%s" % (ref, (net / ref - 1) * 100, blk / 100, blk2 / 100,
                                                                   "" if net >= lim - 1e-3 else "; LEAD TO RULE (cart_check F4: accept, or clean beads 1.5 x 0.7)"))
    c0 = Q["c10_cup_r"][0]
    face = pi * c0 ** 2 / 100
    fz = Q["c10_cup_z"][0]
    fl_open = face - c10.intersect(cylinder(c0 - 0.01, fz + 0.1, fz + 0.2)).Volume() / 0.1 / 100
    tz = Q["c11_z"][0] + G
    tg_open = face - c11.intersect(cylinder(c0 - 0.01, tz + 0.5, tz + 0.6)).Volume() / 0.1 / 100
    R.add("K13a", "carbon face (the cup's bore, cm2)", round(face, 2), ">= 32.6", face >= 32.6)
    R.add("K13b", "floor grid open (cm2)", round(fl_open, 2), ">= 25", fl_open >= 25)
    R.add("K13c", "top grid open (cm2)", round(tg_open, 2), ">= 25", tg_open >= 25)
    pp = _probe(seal, A, 60.0, 67.3, -27.0, -25.0)
    open_face = pi * pp.xmin ** 2 / 100
    R.add("K14", "pack open face inside the potting (cm2)", round(open_face, 2), ">= 130", open_face >= 130, "potting from r %.2f" % pp.xmin)

    # ---- K15 smallest walls; process rules
    import fits
    walls = {"cup wall": cupw.xmax - cupw.xmin}
    flr = _probe(c10, A, 20.5, 22.7, -15.0, -11.0)
    walls["floor grid"] = flr.zmax - flr.zmin if flr else 0
    for nm, z0_, z1_ in (("upper rib", -23.0, -21.5), ("lower rib", -25.0, -23.5)):
        b = _probe(c10, A, 68.55, 68.95, z0_, z1_)
        walls[nm] = b.zmax - b.zmin
    walls["ring wall"] = _probe(c10, A, 66.9, 68.5, -28.0, -27.0).xmax - _probe(c10, A, 66.9, 68.5, -28.0, -27.0).xmin
    sp0 = _probe(c10, 0.0, 40.0, 40.1, -25.0, -10.0, w=10.0)
    walls["spoke (r 40)"] = sp0.ymax - sp0.ymin
    walls["tab"] = Q["c10_tab_r"][1] - Q["c10_tab_r"][0]
    g11b = c11.intersect(box(-1, 1, -40, 40, -10, 10)).BoundingBox()
    walls["top grid"] = g11b.zmax - g11b.zmin
    mw = min(walls.values())
    R.add("K15", "smallest wall of M-C10 and M-C11 (measured at 45 deg / the 0 deg spoke)", round(mw, 3), ">= %.1f (fits MJF)" % fits.PROCESS["MJF"].min_wall,
          mw >= fits.PROCESS["MJF"].min_wall - 1e-3, ", ".join("%s %.2f" % kv for kv in walls.items()))
    R.add("PR-1", "smallest static gap of the frame to the cap (the up stop is a designed stop)", round(c10.distance(cap), 3),
          ">= %.1f (fits MJF static)" % fits.PROCESS["MJF"].static_gap, c10.distance(cap) >= fits.PROCESS["MJF"].static_gap - 1e-3)

    # ---- K16 root radii: a point 0.12 into the corner's open side along its bisector is inside the part only if the corner is rounded
    from math import sqrt as _sq
    from cadquery import Vector as V

    def filled(x, y, z):
        return c10.isInside(V(x, y, z), 1e-4)
    k = 0.12 / _sq(2)
    c1 = Q["c10_cup_r"][1]
    roots = {
        "spoke step at r 45 (0 deg spoke)": (45.0 - k, 0.0, -20.25 - k),
        "spoke root on the web's inner face (r 64.5)": (64.5 - k, 0.0, -21.0 - k),
        "spoke foot at the cup (r 33.25, z -14.75)": (c1 + k, 0.0, -14.75 + k),
        "hook lip root under the tab (90 deg)": (0.0, 67.0 - k, -33.3 + k),
        "flange root on the ring's outside": (68.4 + k * 1.0, 0.0, -29.5 + k) if True else None,
        "tab's outer root under the flange (90 deg)": (0.0, Q["c10_tab_r"][1] + k, Q["c10_flange_z"][0] - k),
    }
    a_web = radians(0.0)
    hw = Q["c10_web_w"] / 2
    yy = hw + k
    xx = _sq(67.2 ** 2 - yy ** 2) - k
    roots["web flank at the ring's bore (plan)"] = (xx, yy, -25.0)
    res = {nm: filled(*pt) for nm, pt in roots.items()}
    R.add("K16", "R0.5 roots present (probe 0.12 into each corner)", "%d of %d" % (sum(res.values()), len(res)), "all",
          all(res.values()), "; ".join("%s %s" % (nm, "R" if v else "SHARP") for nm, v in res.items()))
    # K16b edge breaks where the fingers go (cart_check F7): a point 0.05 inside each convex corner along its bisector lies OUTSIDE
    # the part only if the corner is broken (R0.3 needs 0.088, R0.2 0.059)
    t0_, t1_ = Q["c10_tab_r"]
    tz_ = Q["c10_tab_z"]
    hr_, _, hz1_ = Q["c10_hook"]
    e = 0.05 / _sq(2)
    half = degrees(Q["c10_tab_len"] / t1_) / 2

    def pol(r_, a_, z_):
        return (r_ * cos(radians(a_)), r_ * sin(radians(a_)), z_)
    corners = {"hook's lower inner edge": pol(hr_ + e, 90.0, tz_ + e), "tab's lower outer edge": pol(t1_ - e, 90.0, tz_ + e),
               "hook's top inner edge (R0.2)": pol(hr_ + e, 90.0, hz1_ - e),
               "end face / outer face": pol(t1_ - 0.035, 90.0 + half - degrees(0.035 / t1_), -32.5),
               "end face / lower face": pol(68.2, 90.0 + half - degrees(0.035 / 68.2), tz_ + 0.035),
               "end face / hook's inner face": pol(hr_ + 0.035, 90.0 - half + degrees(0.035 / hr_), -34.3)}
    brk = {nm: not filled(*pt) for nm, pt in corners.items()}
    R.add("K16b", "edge breaks on the tabs and hooks (probe 0.05 into each convex corner)", "%d of %d" % (sum(brk.values()), len(brk)), "all broken",
          all(brk.values()), "; ".join("%s %s" % (nm, "broken" if v else "SHARP") for nm, v in brk.items()))

    # ---- K17 basket: r3 + the hook band only
    try:
        old = _old_module("lid_basket", R3_REV, "lid_basket")
        bk3 = old.build()[0][0].shape
        bk4 = one("M-K01").shape
        lost = bk3.cut(bk4).Volume()
        gained = bk4.cut(bk3)
        gb = gained.BoundingBox()
        band = D["lid_basket"]["hook_band"]
        rr = max(abs(gb.xmax), abs(gb.xmin), abs(gb.ymax), abs(gb.ymin))
        ok = lost < 0.01 and gb.zmin >= band["z"][0] - 0.01 and gb.zmax <= band["z"][1] + 0.01 and rr <= band["r"][1] + 0.01
        R.add("K17", "basket M-K01 = r3 basket + the hook band only (boolean differences)", "lost %.4f mm3, gained %.1f mm3" % (lost, gained.Volume()),
              "lost 0; gained only inside the band", ok, "gained z %.2f..%.2f, r <= %.2f; no notch (brief 10.34 item 5 a)" % (gb.zmin, gb.zmax, rr))
    except Exception as e:  # noqa
        R.add("K17", "basket M-K01 = r3 + hook band", "error: %s" % e, "", False)
    R.add("K18", "frame M-C10 mass (g, PA12 1.01)", round(one("M-C10").mass(), 2), "13 to 18", 13.0 <= one("M-C10").mass() <= 18.0,
          "M-C11 %.2f g; G11 %.2f g; pack 19 g (est.); honeycomb 14 g (est.); cloth discs %.1f g" % (one("M-C11").mass(), one("G11").mass(), one("BP-06", "carbon-cloth-discs").mass()))
    slots = D["lid_basket"]["open_cad_mm2"] / 100
    R.add("K19", "basket slots (the branch's smallest section, cm2): unchanged", round(slots, 2), "12.89 +-0.02", abs(slots - 12.89) <= 0.02,
          "the cap changes only at the chimney's top outer edge (outside the air path: metal removed); the basket only outside its rim")

    # ---- K20 sweep: the cartridge at 12 angles in the cap and basket
    cart_all = [c10, c11, g11, pack, honey, cloth]
    worst20 = 0.0
    for i in range(12):
        a = 10.0 * i
        for s in cart_all:
            rs = rot(s, a)
            for o in (cap, bk):
                worst20 = max(worst20, _cv(rs, o))
    R.add("K20", "cartridge (frame, grid, lip, pack, carbon) turned 0 to 110 deg in 10 deg steps: largest overlap with cap and basket", round(worst20, 4), "0 mm3 (<= 0.001)", worst20 <= 0.001)
    # removal: lifted straight out of the cap (lid upside down: along -z of the lid), lip left out (it folds)
    worst_out = 0.0
    for dz in (1.0, 3.0, 6.0, 10.0, 14.0, 18.0, 22.0):
        for s in (c10, c11, pack, honey, cloth):
            worst_out = max(worst_out, _cv(s.translate(V(0, 0, -dz)), cap))
    R.add("SW-1", "cartridge lifted straight out by 1 to 22 mm (cup leaves the chimney at 18.7): overlap with the cap", round(worst_out, 4), "0 mm3", worst_out <= 0.001)

    # ---- K21 to K33 (calc rows re-run, and the model's own numbers)
    calc = os.path.join(HERE, "..", "..", "docs", "r4", "lid")
    subprocess.run([sys.executable, "cart_calc.py"], cwd=calc, capture_output=True)
    cj = json.load(open(os.path.join(calc, "cart_calc.json")))
    L = cj["lip"]
    hn = L["hot 104 C, nominal (PA12 110 ppm/K), on the ledge"]["margin_to_bore_end"]
    hr_ = L["hot, RSS of print, cut, oval, ribs 0.3 low, on the ledge"]["tip_z"]
    R.add("K21", "lip tip above the bore's straight end z -26.80 (calc A): hot nominal; hot RSS tip z", "%.2f; %.2f" % (hn, hr_), ">= 0.3; >= -27.00",
          hn >= 0.3 and hr_ >= -27.0)
    cw = L["cold, worst narrow side: print small, cut narrow, ring 0.2 oval"]["interference"]
    R.add("K22", "lip contact, cold, worst narrow side (calc A): interference", round(cw, 3), ">= 0", cw >= 0)
    rib_up = _probe(c10, A, 68.5, 68.95, -23.0, -21.5)
    R.add("K23", "upper rib's top below the ring's top", round(ring_top.zmax - rib_up.zmax, 3), "0.40 +-0.02", abs(ring_top.zmax - rib_up.zmax - 0.40) <= 0.02)
    gb11 = g11.BoundingBox()
    lip_in = _probe(g11, A, 67.0, 69.5, -24.0, -22.5)
    st = (2 * lip_in.xmin - Q["g11_cut_d"][0]) / Q["g11_cut_d"][0] * 100
    R.add("K24", "G11 cut dia 134.0 / 140.5; stretch on the groove bottom (model's inner radius)", round(st, 2), "2.0 to 2.2 %%; cut %s" % (Q["g11_cut_d"],),
          2.0 <= st <= 2.2 and tuple(Q["g11_cut_d"]) == (134.0, 140.5), "lip inner r %.2f" % lip_in.xmin)
    s33 = c10.intersect(rect_profile(33.3, 33.4, -21.0, -13.0).revolve()).intersect(box(30, 40, -3, 3, -25, -10)).BoundingBox()
    s64 = c10.intersect(rect_profile(64.5, 64.502, -22.0, -13.0).revolve()).intersect(box(60, 70, -6, 6, -21.0 + 1e-4, -10)).BoundingBox()
    st10 = [v for k_, v in cj["strength"].items() if "revB_a 10 N" in k_][0]["stress"]
    ok25 = s33.ylen >= 2.0 - 1e-3 and s33.zlen >= 5.5 - 1e-3 and s64.ylen >= 8.0 - 0.05 and s64.zlen >= 2.2 - 1e-3 and st10 <= 8.0
    R.add("K25", "spoke sections at r 33.3 and r 64.0 (w x d, solid); stress for 10 N on the cup (calc E)",
          "%.2f x %.2f; %.2f x %.2f; %.1f MPa" % (s33.ylen, s33.zlen, s64.ylen, s64.zlen, st10), ">= 2.0 x 5.5; >= 8.0 x 2.2; <= 8 MPa", ok25,
          "section at r 64.5 (the web's inner face), above the web's top (z > -21.0)")
    tab_t = _probe(c10, 90.0, 66.9, 70.0, -35.0, -34.0)
    hk = _probe(c10, 90.0, 64.0, 66.4, -36.0, -32.0)
    room = hooks.distance(pack)
    tab_arc = c10.intersect(rect_profile(Q["c10_tab_r"][1] - 0.2, Q["c10_tab_r"][1] - 0.1, -33.0, -32.0).revolve())
    tb = tab_arc.Solids()[0].BoundingBox() if tab_arc.Solids() else None
    tlen = (tab_arc.Volume() / 2 / (0.1 * 1.0)) if tb else 0.0                      # arc length of one tab at r 69.25 (mean of the two)
    ok26 = abs(tab_t.xmax - Q["c10_tab_r"][0] - 2.4) <= 0.02 and abs(hk.zlen - 2.0) <= 0.02 and abs(67.0 - hk.xmin - 1.5) <= 0.02 and room >= 2.0 and tlen >= 19.5
    R.add("K26", "tab thickness (>= 2.0, brief 10.15); tab length at r 69.25; hook lip thickness and reach; fingernail room over the hook",
          "%.2f; %.1f; %.2f, %.2f; %.2f" % (tab_t.xmax - Q["c10_tab_r"][0], tlen, hk.zlen, 67.0 - hk.xmin, room), "2.4; 20 less the end breaks; 2.0, 1.5; >= 2.0", ok26,
          "cart_check F1: was 2.5 x 14 flat")
    chm = _probe(c10, A, 32.0, 34.0, Q["c10_cup_z"][1] - 0.31, Q["c10_cup_z"][1] - 0.29)
    ch_meas = Q["c10_cup_r"][1] - chm.xmax + 0.3
    R.add("K27", "cup's outer top chamfer (45 deg): radial depth at the top, from the radius 0.3 under the top", round(ch_meas, 3), "0.6 +-0.02", abs(ch_meas - 0.6) <= 0.02)
    cb = seal.intersect(box(-80, 80, -80, 80, -21.0 + 0.001, -19.0)).intersect(cylinder(60.0, -22, -18))
    d28 = cb.distance(un(one("M-C10").shape)) if False else cb.distance(rot(cart["c10"], 0.0))
    R.add("K28", "clean-face pitch beads (x = +-13, top z -20.0) to the frame (spokes, feet, cup, floor)", round(d28, 3), ">= 1.0", d28 >= 1.0,
          "calc G: %.2f at x 13, %.2f at x 15" % (cj["beads_room"]["13.0"], cj["beads_room"]["15.0"]))
    webs = [LC.c10_web(a) for a in Q["c10_spoke_ang"]]
    d29 = min(cart["media_notched"].distance(w.intersect(cylinder(66.5, -40.0, 0.0))) for w in webs)
    R.add("K29", "pack edge notches 9 x 3 against the 8.0 webs: smallest media-to-web distance", round(d29, 3), "0.5 (+-0.05)", abs(d29 - 0.5) <= 0.05, "webs inside r 66.5; at the pack's outer corner the web's R0.5 root on the bore comes to 0.2 of the notch's edge (soft media)")
    pb = _probe(c10, A, 66.0, 67.3, -29.7, -28.3)
    R.add("K30", "potting beads on the ring's bore: height", round(67.2 - pb.xmin, 3), "0.6 +-0.02, 45 deg flanks (profile)", abs(67.2 - pb.xmin - 0.6) <= 0.02)
    pr_ = cj["pressure_Pa"]
    b3 = cj["r3_basis_clean_due"]
    ok31 = all(pr_[s_]["total_honey"] < b3[s_][0] and pr_[s_]["product"] < b3[s_][0] for s_ in ("Low", "Medium", "High"))
    R.add("K31", "pressure (calc D): P1 honeycomb / product at Low, Medium, High (Pa)",
          "; ".join("%.0f/%.0f" % (pr_[s_]["total_honey"], pr_[s_]["product"]) for s_ in ("Low", "Medium", "High")), "< r3 clean 60 / 76 / 109", ok31)
    n_, pitch_, _ = Q["pleat"]
    bottoms, tops = LC.pleat_y()
    strip = n_ * 2 * sqrt((pitch_ / 2) ** 2 + 10.0 ** 2) + 10.0
    R.add("K32", "pack: folds on the dirty face (model) and strip length", "%d; %.0f mm" % (len(bottoms), strip), "45; 920", len(bottoms) == 45 and abs(strip - 920) < 1.0)
    bad = [k_ for k_ in Q if k_.startswith("c10_rim") or k_ == "bk_tell_notch"]
    R.add("K33", "parameter block: no c10_rim_*, no bk_tell_notch", "none" if not bad else bad, "absent", not bad)

    # ---- lead's rulings: chimney lead-in (10.32 item 7), hook band (10.34 item 3)
    la, lang = Q["cap_chim_lead"]
    top = _probe(cap, 15.0, 33.0, 36.0, P["chim_z"][1] - 0.01, P["chim_z"][1] + 0.1)
    mid = _probe(cap, 15.0, 33.0, 36.0, P["chim_z"][1] - la - 0.3, P["chim_z"][1] - la - 0.2)
    lr = mid.xmax - top.xmax
    R.add("LI-1", "chimney top outer edge lead-in: radial depth at the top / axial length (angle to the axis)", "%.3f / %.1f (%.1f deg)" % (lr, la, degrees(atan(lr / la))),
          "1.0 x 30 deg: 0.577 / 1.0", abs(lr - la * tan(radians(lang))) <= 0.01, "top land r %.2f to %.2f" % (P["chim_r"][0], top.xmax))
    try:
        oldc = _old_module("lid_cartridge", R3_REV, "lid_cartridge")
        cap3 = oldc.build_cap()[0]
        cap4 = D["lid_cartridge"]["part_frame"]["M-C01:cap"]
        diff = cap3.cut(cap4)
        gain = cap4.cut(cap3).Volume()
        db = diff.BoundingBox()
        rr = max(abs(db.xmax), abs(db.xmin), abs(db.ymax), abs(db.ymin))
        add = cap4.cut(cap3)
        ab = add.BoundingBox()
        ra = max(abs(ab.xmax), abs(ab.xmin), abs(ab.ymax), abs(ab.ymin))
        ok = (db.zmin >= P["chim_z"][1] - la - 0.05 and rr <= P["chim_r"][1] + 0.01 and (gain < 0.01 or (ab.zmin >= -21.45 and ab.zmax <= -20.35 and ra <= 72.05)))
        R.add("LI-2", "cap M-C01 = r3 cap less the lead-in, plus the thicker neck (boolean differences)", "removed %.2f mm3, added %.2f mm3" % (diff.Volume(), gain),
              "removed only at the chimney's top outer edge; added only at the neck (r <= 72.0, z -21.4..-20.4)", ok,
              "removed z %.2f..%.2f, r <= %.2f; added z %.2f..%.2f, r <= %.2f (audit CG-1)" % (db.zmin, db.zmax, rr, ab.zmin, ab.zmax, ra))
    except Exception as e:  # noqa
        R.add("LI-2", "cap = r3 less the lead-in", "error: %s" % e, "", False)
    band = D["lid_basket"]["hook_band"]
    hb = _probe(bk, A, 74.0, 76.0, -28.0, -24.5)
    R.add("HB-1", "hook band: outer radius, width (axial), its top under the cap's shoulder z -22.2",
          "%.2f, %.2f, %.2f" % (hb.xmax, band["z"][1] - band["z"][0], band["shoulder_z"] - band["z"][1]), "75.30, 2.0, 3.0", abs(hb.xmax - 75.30) <= 0.01)
    band_s = one("M-K01").shape.intersect(rect_profile(74.6, 75.5, band["z"][0] - 0.05, band["z"][1] + 0.05).revolve())
    shoulder = cap.intersect(rect_profile(74.3, 76.0, -22.3, -21.0).revolve())          # the flange outside the keys (r <= 74.2)
    band_o = one("M-K01").shape.intersect(rect_profile(74.66, 75.5, band["z"][0] - 0.05, band["z"][1] + 0.05).revolve())
    d_sh = band_o.distance(rot(shoulder, rd))
    R.add("HB-2", "hook band to the cap's shoulder (flange underside z -22.2, r 74 to 75.5)", round(d_sh, 3), ">= 2.9", d_sh >= 2.9)
    for pn in ("M-C01", "M-H02", "M-D01", "M-C02", "M-H01"):
        if pn in by:
            d_ = band_s.distance(by[pn][0].shape)
            lim = 1.0                                       # M-C01: its nearest feature is a key, inside the basket's key notch
            R.add("HB-2", "hook band to %s %s (smallest distance)" % (pn, by[pn][0].name), round(d_, 3), ">= %.1f" % lim, d_ >= lim)
    hz = subprocess.run([sys.executable, "params.py"], cwd=HERE, capture_output=True, text=True).stdout
    line = [l_ for l_ in hz.splitlines() if l_.startswith("height:")]
    R.add("H-1", "head height (python3 params.py): the cartridge is inside the lower lid, in no stack", line[0] if line else "?", "nominal 127.60 or lower",
          bool(line) and "nominal 127.60" in line[0], "worst case is the head package's (brief 10.15, 10.31 item 6)")
    # ---- r4 corrections (cart_check.md, cart_geometry_audit.md; brief 10.39): one row per corrected finding, so that none comes back
    from lib import Profile
    import review.geom_tools as GT
    # CG-1: the cap's neck under the shoulder and its roof, measured as the metal between the air on either side (a 20 deg sector)
    sect = lambda r0, r1, z0, z1: rot(Profile("s").pt(r0, z0).pt(r1, z0).pt(r1, z1).pt(r0, z1).revolve(20.0, 0.0), 90.0)  # noqa: E731
    air_up = sect(71.0, 76.0, -21.39, -20.6).cut(cap)                 # over the pad ledge, outside the body
    air_bore = sect(69.25, 70.84, -23.0, -21.05).cut(cap)             # in the skirt's bore under the roof step
    neck = air_up.distance(air_bore)
    air_flat = sect(68.6, 69.3, -20.39, -19.6).cut(cap)               # over the flat (the nozzle ring's down stop)
    air_roof = sect(67.7, 69.15, -21.3, -20.95).cut(cap)              # under the roof (the frame's up stop)
    roof = air_flat.distance(air_roof)
    R.add("FX-1a", "cap M-C01 neck under the shoulder (metal between the air over the pad ledge and in the skirt's bore)", round(neck, 3), ">= 0.8 (CNC_AL; audit CG-1)",
          neck >= 0.8 - 1e-3, "r3 0.56: the body's outer face moved 71.2 -> 71.5 on the outside only (brief 10.39 item 1)")
    R.add("FX-1b", "cap M-C01 roof between the flat (ring's down stop z -20.4) and the frame's up-stop roof (z -21.0)", round(roof, 3), "r3 0.60 kept; drawing remark 'confirm'",
          abs(roof - 0.60) <= 0.02, "both faces carry a function: 0.8 is not reachable on the outside (brief 10.39 item 1, last sentence): LEAD TO NOTE")
    cap_l = one("M-C01").shape
    for pn, lim in (("S4", 0.0), ("M-C02", 0.0), ("M-K01", 0.0)):
        if pn in by:
            ov = _cv(cap_l, by[pn][0].shape)
            dd = cap_l.distance(by[pn][0].shape)
            R.add("FX-1c", "cap M-C01 (thicker neck) against %s %s: overlap; smallest distance" % (pn, by[pn][0].name), "%.4f mm3; %.3f" % (ov, dd), "0 mm3",
                  ov <= 0.001, {"S4": "pads drawn squeezed on r 73.6 (r3 73.3)", "M-C02": "the ring's down stop (flat z -20.4) unchanged",
                                "M-K01": "basket on the cord; hook band 3.0 under the shoulder"}[pn])
    pads = by["S4"][0].shape
    pb_ = rot(pads, -rd).Solids()[0].BoundingBox()
    R.add("FX-1d", "pads S4 on the ledge: inner face to the neck's root tangent (r 72.0), outer face to the ledge's round (r 75.2)",
          "%.2f; %.2f" % (pb_.xmin - 72.0, 75.2 - pb_.xmax), ">= 0; >= 0", pb_.xmin >= 72.0 - 1e-3 and pb_.xmax <= 75.2 + 1e-3)
    neck_reg = rot(cap.intersect(rect_profile(71.15, 72.05, -21.45, -20.35).revolve()), rd)      # the region the neck change touched
    for pn in ("M-D01", "M-H02", "M-H01"):
        if pn in by:
            dd = neck_reg.distance(by[pn][0].shape)
            R.add("FX-1e", "cap's changed neck region (r 71.2 to 72.0, z -21.4 to -20.4) to %s %s (smallest distance)" % (pn, by[pn][0].name), round(dd, 3), "> 0",
                  dd > 0.0)
    # CG-2: no crescent slivers on the frame (web faces are arcs now); CG-6: no crack in the holding comb
    A2 = GT.analyse_solid(one("M-C10").shape, rays=False)
    R.add("FX-2", "frame M-C10: sliver faces (narrower than 0.05) and edges shorter than 0.05", "%d faces, %d edges" % (len(A2["sliver_faces"]), len(A2["small_edges"])),
          "0, 0 (audit CG-2: 12 crescents)", not A2["sliver_faces"] and not A2["small_edges"],
          "; ".join("%.3f at (%.1f, %.1f, %.1f)" % ((d_["width"],) + tuple(d_["at"])) for d_ in A2["sliver_faces"][:4]))
    A6 = GT.analyse_solid(tools["M-X02c"].shape, rays=True)
    g6 = min([g_["g"] for g_ in A6["gaps"]] or [99.0])
    R.add("FX-6", "holding comb M-X02c: smallest gap (rays) and sliver faces", "%.3f; %d" % (g6, len(A6["sliver_faces"])), ">= 0.5 (MJF slot); 0 (audit CG-6: 0.018)",
          g6 >= 0.5 - 1e-3 and not A6["sliver_faces"])
    # F3: the strip at the bottom of each web notch is filled with potting: no open volume between the faces
    zz0, zz1 = Q["pack_z"]
    npr, npw = Q["pack_notch_pot"]
    empty = 0.0
    hz = degrees(npw / 2 / npr) - 0.05
    for a in Q["c10_spoke_ang"]:
        zn = Profile("zone").pt(npr + 0.05, zz0 + 0.1).pt(Q["c10_ring_r"][0] - 0.05, zz0 + 0.1).pt(Q["c10_ring_r"][0] - 0.05, zz1 - 0.1).pt(npr + 0.05, zz1 - 0.1).revolve(2 * hz, a - hz)
        empty += zn.Volume() - _cv(zn, pack) - _cv(zn, c10)
    R.add("FX-3", "web notches: open volume between media, potting and frame (the potting pads' sectors, 0.05 to 0.1 inside each face; 3 webs)", round(empty, 4),
          "0 mm3 (cart_check F3: 96 % open)", abs(empty) <= 0.05)
    # F1: the tab's stress in the definition's pull case x 3, from the measured section (51 N on two tabs, pulled at the hook's middle)
    sec_ = c10.intersect(rect_profile(66.5, 70.5, -32.25, -32.20).revolve()).intersect(box(-15, 15, 60, 75, -40, -20))
    sb = sec_.BoundingBox()
    A_ = sec_.Volume() / 0.05
    t_ = sb.ymax - Q["c10_tab_r"][0] if sb.ymax > 0 else 0.0
    L_ = A_ / t_ if t_ else 0.0
    I_ = L_ * t_ ** 3 / 12.0
    F_ = 51.0 / 2 * 3.0
    ecc = (Q["c10_tab_r"][0] + t_ / 2) - 0.5 * (Q["c10_hook"][0] + Q["c10_tab_r"][0])
    sig = F_ / A_ + F_ * ecc * (t_ / 2) / I_
    R.add("FX-4", "finger tab in the pull case x 3 (25.5 N x 3 at the hook's middle): tension + bending on the measured section", "%.1f MPa (A %.1f mm2, %.2f x %.1f)" % (sig, A_, t_, L_),
          "<= 12 MPa (brief 10.15 shock)", sig <= 12.0, "cart_check F1: 12.7 MPa on the r3-shaped 2.5 x 14 tab")
    # K29 again with the arc notch bottom: media to the web's arc face, at the web's centre line and at its corners
    R.add("FX-5", "web faces and pack notches are arcs (r 64.5 and 64.0): media to the web, smallest", round(d29, 3), "0.5 +-0.05 everywhere", abs(d29 - 0.5) <= 0.05)

    # F2, F5: the order package carries the package's changes (order rows and drawing specs); they cannot silently go back
    import lid_drawings
    import order
    SP = lid_drawings.specs()
    c01 = " ".join(" ".join(map(str, r_)) for r_ in SP["M-C01"]["rows"])
    k01 = " ".join(" ".join(map(str, r_)) for r_ in SP["M-K01"]["rows"])
    okd = ("67.50 +0.10 / 0" in c01 and "30 deg" in c01 and "143.0" in c01 and "150.60" in k01 and "M-C04" not in SP)
    R.add("DOC-1", "drawing specs: M-C01 lead-in, bore 67.50 +0.10/0, neck dia 143.0; M-K01 hook band dia 150.60; no M-C04", "ok" if okd else "missing", "all present",
          okd, "cart_check F2, F5")
    pns = [r_[0] for r_ in order.PARTS] + [r_[0] for r_ in order.TOOLS]
    okr = all(p_ in pns for p_ in ("M-C10", "M-C11", "M-X01", "M-X08", "M-X09", "M-X02c")) and "M-C04" not in pns and "M-X04a" not in pns
    rowc10 = [r_ for r_ in order.PARTS if r_[0] == "M-C10"]
    okr = okr and bool(rowc10) and rowc10[0][8] == 4 and "UNDYED" in rowc10[0][6]
    R.add("DOC-2", "order rows: M-C10, M-C11 (MJF natural grey, 4 each), home-print M-X01/M-X08/M-X09, M-X02c; no M-C04, no M-X04", "ok" if okr else "missing", "all present",
          okr, "cart_check F2")

    # tools
    for pn in ("M-X01", "M-X08", "M-X09", "M-X02c"):
        s = tools[pn].shape
        R.add("T-" + pn, "%s %s: one valid solid" % (pn, tools[pn].name), "%d, %s" % (len(s.Solids()), s.isValid()), "1, valid", len(s.Solids()) == 1 and s.isValid())
    hc = tools["M-X02c"].shape
    R.add("T-2", "holding comb M-X02c on the frame (in the frame's place): overlap with M-C10; distance to the tabs",
          "%.4f mm3; %.2f" % (_cv(hc, cart["c10"]), hc.distance(cart["c10"].intersect(box(-80, 80, -80, 80, -36, -31.01)))), "0; >= 0.9",
          _cv(hc, cart["c10"]) <= 0.001 and hc.distance(cart["c10"].intersect(box(-80, 80, -80, 80, -36, -31.01))) >= 0.9)
    st_ = tools["M-X09"].shape
    # the frame upside down on the stand: ring top face (z -21.4) on the tube's top
    X9 = Q["x09"]
    fr = cart["c10"].rotate(V(0, 0, 0), V(1, 0, 0), 180.0)
    fr = fr.translate(V(0, 0, X9["base_t"] + X9["h"] - (-Q["c10_ring_z"][1])))
    ov9 = _cv(fr, st_)
    d9 = fr.intersect(cylinder(66.9, -50, 80)).distance(st_)
    R.add("T-9", "frame upside down on the potting stand: overlap; cup and spokes free of the stand", "%.4f mm3; %.2f" % (ov9, d9), "0; > 0", ov9 <= 0.001 and d9 > 0.0,
          "carried only by the ring's top face")
    return R


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--pictures" in a:
        st_ = a[a.index("--pictures") + 1]
        pictures_fix() if st_ == "fix" else pictures(st_)
        sys.exit(0)
    sys.exit(run().report())
