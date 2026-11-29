"""Lower lid: close-up pictures of the places the audits of 29 Nov named, after their correction.

    python3 review/lid_views.py            all views -> review/after_png/lid_*.png
    python3 review/lid_views.py T1 N       only the views whose name starts with T1 or N

Builds only the lower lid's modules. Flat shading (no ray tracing); true colours from part_style.py when it exists.
"""
import os
import sys
from math import cos, radians, sin

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.dirname(HERE)
sys.path.insert(0, P1)
sys.path.insert(0, HERE)

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402

import rim_views as RV  # noqa: E402

OUT = os.path.join(HERE, "after_png")
ALU, BLK, POM, SS, SIL, RED, WHT, CARB = ((0.80, 0.81, 0.83, 1), (0.14, 0.14, 0.15, 1), (0.10, 0.10, 0.10, 1), (0.66, 0.67, 0.69, 1),
                                         (0.88, 0.86, 0.82, 1), (0.72, 0.20, 0.16, 1), (0.95, 0.95, 0.92, 1), (0.12, 0.12, 0.12, 1))
FALL = {"M-D01": (0.75, 0.88, 0.95, 0.22), "M-D02": ALU, "M-D05": ALU, "M-C04": ALU, "M-K01": ALU, "M-H01": BLK, "M-H02": BLK, "M-C01": BLK,
        "M-C02": POM, "BP-17": SS, "BP-50(lid)": SS, "BP-28": SS, "S1": RED, "S5": RED, "BP-05": WHT, "BP-06": CARB}


def colour(pn):
    try:
        import part_style
        return part_style.colour_of_pn(pn)
    except Exception:  # noqa
        return FALL.get(pn, SIL)


def load():
    import assembly
    parts, D, _ = assembly.build(verbose=False, only=["lid_glass", "lid_rim", "lid_hub_nut", "lid_cartridge", "lid_basket"])
    frames = {}
    for d in D.values():
        frames.update((d or {}).get("part_frame", {}))
    return parts, frames


def pol(r, a, z):
    return (r * cos(radians(a)), r * sin(radians(a)), z)


def views(P):
    rot_ = P["nut_rot"]
    ta = 0.5 * (P["cart_lock_text"][3] + 208.0) + rot_          # middle of LOCK and its arrow, as placed in the lid
    LOWER = ["M-D01", "M-D02", "M-D05", "BP-17", "M-H01", "M-H02", "M-C01", "M-C02", "G1", "G2", "G6", "S7", "S4", "S2", "S3", "BP-50(lid)"]   # what shows from above
    return [
        # name, elev, azim, title, focus, hw, aspect, part numbers (None = all), clip box or (angle, box) section, size, light glass
        ("T1_cap_lock_text_plan", 88, ta, "Cartridge cap M-C01 alone, plan at the LOCK text; picture 'up' = towards the lid's axis", pol(65.2, ta, -16.5), 17, 0.6,
         ["M-C01"], None, (12, 7.2)),
        ("T2_cap_lock_text_through_glass", 42, ta, "LOCK, arrow and the 180 deg line through the glass (upper lid off): hub, nut, cap, nozzle ring", pol(66, ta, -14), 30, 0.7,
         LOWER, RV.near(60, ta, 60, -40, 20), (12, 8.4)),
        ("T3_cap_from_above_whole", 55, ta, "Lower lid centre from above, upper lid off: three lines, LOCK and arrow outside the nut's lip", (0, 0, -10), 92, 0.75,
         LOWER, (-100, 100, -100, 100, -45, 20), (12, 9)),
        ("N1_nut_slot_inside", 8, 35 + rot_ + 180, "Clamp nut M-H02 alone: an L-slot seen from the axis (entry leg left, dip and R3 end right)", pol(36.0, 35 + rot_, -10.5), 9, 0.6,
         ["M-H02"], (35 + rot_, (25, 60, -40, 40, -14, -7)), (12, 7.2)),
        ("N2_nut_slot_plan_section", 88, 35 + rot_, "Clamp nut M-H02: plan section at z -10.0 through an L-slot (keyseat cutter R3 end, entry leg corners R1.1)", pol(36.2, 37 + rot_, -10.0), 9, 0.6,
         ["M-H02"], (-200, 200, -200, 200, -40, -10.0), (12, 7.2)),
        ("N3_nut_dip_plan_section", 88, 45 + rot_, "Clamp nut M-H02: plan section at z -10.95 through the dip, with the cap's ear in it", pol(36.2, 45 + rot_, -10.95), 5, 0.6,
         ["M-H02", "M-C01"], (-200, 200, -200, 200, -40, -10.95), (12, 7.2)),
        ("H1_hub_rib_mouth", 35, 30 + 20, "Hub M-H01 alone from above: a rib running into the R3 mouth, window corners R1.5", pol(40, 30, 2.5), 9, 0.7,
         ["M-H01"], None, (12, 8.4)),
        ("H2_hub_rib_section", 0, 30 - 90, "Hub M-H01: section through a rib at 30 deg", pol(40, 30, -1.5), 9, 0.75,
         ["M-H01"], (30, (-300, 300, 0, 300, -200, 200)), (12, 9)),
        ("H3_hub_window_plan", 88, 30, "Hub M-H01: plan section at z -2 (annulus windows with their corner radius)", pol(39.3, 30, -2.0), 9, 0.6,
         ["M-H01"], (-200, 200, -200, 200, -40, -2.0), (12, 7.2)),
        ("F1_frame_bar_end", -40, 20 + rot_, "Filter frame M-C04 alone from below: comb bar end under the wall", pol(62, 28 + rot_, -31), 14, 0.7,
         ["M-C04"], None, (12, 8.4)),
        ("F2_frame_comb_from_above", 50, 28 + rot_ + 180, "Filter frame M-C04 alone from inside: comb bar, slots 1.0 wide, bar end in the wall", pol(60, 28 + rot_, -30), 12, 0.7,
         ["M-C04"], None, (12, 8.4)),
        ("C1_cap_key_section", 0, 30 + rot_ - 90, "Cap M-C01: section through a key at 30 deg (key underside level with the cord groove's top)", pol(72.5, 30 + rot_, -23.5), 5, 0.75,
         ["M-C01", "M-K01", "S5"], (30 + rot_, (-300, 300, 0, 300, -200, 200)), (12, 9)),
        ("C2_ring_crest_section", 0, 15 + rot_ - 90, "Nozzle ring M-C02: section through a rib at 15 deg (rib end on the crest's radius)", pol(74.5, 15 + rot_, -16.5), 4, 0.75,
         ["M-C02", "M-D01", "M-C01"], (15 + rot_, (-300, 300, 0, 300, -200, 200)), (12, 9)),
    ]


def main(argv):
    from params import P
    parts, frames = load()
    by = {}
    for p in parts:
        by.setdefault(p.pn, []).append(p)
    os.makedirs(OUT, exist_ok=True)
    for name, elev, azim, title, focus, hw, aspect, pns, clip, size in views(P):
        if argv and not any(name.startswith(a) for a in argv):
            continue
        items = []
        for p in parts:
            if pns is not None and p.pn not in pns:
                continue
            s = p.shape
            if hw <= 40:                                    # close-up: keep only the neighbourhood (a fine mesh of a whole part is slow)
                k = 2.4 * hw
                s = RV.clip_box(s, (focus[0] - k, focus[0] + k, focus[1] - k, focus[1] + k, focus[2] - k, focus[2] + k))
                if s is None:
                    continue
            if clip is not None:
                if len(clip) == 2:
                    s = RV.clip_box(s, clip[1], clip[0])
                    if s is not None and name.startswith(("H2", "C1", "C2")):
                        s = RV.clip_box(s, (-300, 300, 0, 1.0, -200, 200), clip[0])
                else:
                    s = RV.clip_box(s, clip)
            if s is None:
                continue
            try:
                if s.Volume() < 1e-7:
                    continue
            except Exception:  # noqa
                continue
            c = colour(p.pn)
            if name[0] in "NHFC" and c[3] > 0.99:           # shape studies: light grey, so that black parts show their form
                c = (0.74, 0.76, 0.80, 1.0) if p.pn == pns[0] else (0.55, 0.60, 0.70, 1.0)
            items.append((s, c))
        fx, fy = RV.proj(elev, azim, focus)
        path = os.path.join(OUT, "lid_%s.png" % name)
        if name[0] in "NHFC":
            title += "  [shape study: drawn light grey]"
        RV.draw(items, path, elev, azim, title, size=size, xlim=(fx - hw, fx + hw), ylim=(fy - hw * aspect, fy + hw * aspect),
                tol=0.06 if hw > 50 else (0.03 if hw > 20 else 0.012), ang=0.06 if hw > 50 else (0.05 if hw > 20 else 0.04))
        print("  wrote", os.path.basename(path), flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
