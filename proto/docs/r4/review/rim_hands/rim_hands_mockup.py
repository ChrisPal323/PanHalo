"""Lens review of R4_rim.md (the founder's eye and the user's hands): mock-up solids from the definition's numbers and pictures.

Builds the r4 seat ring, top ring and the twelve screws with the definition's own builders (proto/docs/r4/lid/rim_r4_check.py,
imported, not changed), the r3 glass, S2, the edge tube and S1 from the model modules (imported, not changed), and renders:

  rh_side_low.png      a screw place and a vent seen from the side, 8 deg above the brim (what the founder sees in the STEP)
  rh_above.png         the same place from 35 deg above
  rh_below_red.png     from below with S1 as the model shows it (red, opaque)
  rh_below_clear.png   from below with S1 see-through, as the sheet on purchase line 12 is ("transparent"), with the twelve
                       12 mm paper squares of step 7c over the heads
  rh_below_bare.png    from below with S1 off (the dry fit, and what the founder sees if S1 is hidden in the STEP)
  rh_top_ring_under.png  the top ring alone, upside down (bosses)

Also prints the numbers the review uses (ruler and card over a head, rings per sheet, turn-over masses).
Run:  cd proto/cad/p1 && python3 ../../docs/r4/review/rim_hands/rim_hands_mockup.py      (about 2 to 3 minutes)
"""
import os
import sys
from math import cos, radians, sin, sqrt, pi

HERE = os.path.dirname(os.path.abspath(__file__))
LID = os.path.join(HERE, "..", "..", "lid")
P1 = os.path.join(HERE, "..", "..", "..", "..", "cad", "p1")
sys.path.insert(0, os.path.abspath(LID))
sys.path.insert(0, os.path.abspath(P1))

import cadquery as cq  # noqa: E402

import rim_r4_check as C  # noqa: E402  (the definition's own builders)
import lid_glass  # noqa: E402
import lid_rim  # noqa: E402
from lib import box, polar_xy, rot  # noqa: E402
from review.r4_tools import picture  # noqa: E402
import part_style  # noqa: E402,F401

AL = (0.80, 0.81, 0.83, 1.0)        # clear-anodised aluminium (as the model's style, est.)
SCREW = (0.55, 0.55, 0.57, 1.0)
RED = (0.70, 0.20, 0.15, 1.0)
CLEAR_S1 = (0.90, 0.90, 0.88, 0.35)  # a "transparent" 2 mm silicone sheet, drawn see-through
PAPER = (0.97, 0.96, 0.92, 1.0)
GLASS = (0.75, 0.88, 0.95, 0.30)
SIL = (0.88, 0.86, 0.82, 1.0)


def sector(shape, a_mid, half_deg=22.0):
    """Keep only the part of shape within a_mid +- half_deg (a wedge), for quick close-up pictures."""
    r = 400.0
    pts = [(0, 0)] + [(r * cos(radians(a_mid + t)), r * sin(radians(a_mid + t))) for t in (-half_deg, 0, half_deg)]
    w = cq.Workplane("XY").workplane(offset=-200).polyline(pts).close().extrude(400).val()
    return shape.intersect(w)


def main():
    out = HERE
    print("building r3 glass and rim (S1, S2, tube) ...")
    glass = lid_glass.build()[0][0].shape
    parts3, _ = lid_rim.build(glass=glass)
    by3 = {p.pn: p for p in parts3}
    print("parts of the r3 rim module:", sorted(by3))
    print("building the r4 seat ring and top ring (definition's builders) ...")
    seat4, _, _ = C.build_seat_ring_r4()
    top4, _, _ = C.build_top_ring_r4()
    dk, k, key = C.RIM["rim_head"]
    z_h = C.head_top_z(C.RIM["rim_csk"][0], 3.0 + 2 * k)
    screws = [C.screw_solid(a, z_h - 0.02, C.RIM["rim_screw"][1]) for a in C.ANG]
    papers = []
    for a in C.ANG:
        x, y = polar_xy(C.RS, a)
        papers.append(box(x - 6, x + 6, y - 6, y + 6, C.Z_WEB_BOT - 0.08, C.Z_WEB_BOT - 0.01).rotate((x, y, 0), (x, y, 1), a))

    a_mid = 270.0                       # a vent at 270 deg (front, the cook's side); screws at 255 and 285 deg
    S = lambda s: sector(s, a_mid)      # noqa: E731
    seat_s, top_s = S(seat4), S(top4)
    scr_s = [S(s) for s in screws if abs(((C.ANG[screws.index(s)] - a_mid + 180) % 360) - 180) < 23]
    pap_s = [S(p) for p in papers if True]
    pap_s = [p for p in pap_s if p.Volume() > 1e-3]
    s1 = S(by3["S1"].shape)
    others = []
    for pn, col in (("S2", SIL), ("S3", SIL)):
        if pn in by3:
            others.append((S(by3[pn].shape), col))
    gl = S(glass)
    px, py = polar_xy(152.0, a_mid)
    cen = (px, py, -66.0)

    base = [(seat_s, AL), (top_s, AL)] + [(s, SCREW) for s in scr_s] + others
    picture(base + [(s1, RED), (gl, GLASS)], os.path.join(out, "rh_side_low.png"), elev=8, azim=-90,
            title="r4 rim from the side, 8 deg above the brim: screws at 255 and 285 deg, vent at 270 (mock-up)", centre=cen, half_w=48)
    picture(base + [(s1, RED), (gl, GLASS)], os.path.join(out, "rh_above.png"), elev=35, azim=-90,
            title="r4 rim from 35 deg above (mock-up)", centre=cen, half_w=48)
    picture(base + [(s1, RED)], os.path.join(out, "rh_below_red.png"), elev=-55, azim=-90,
            title="from below, S1 red and opaque as modelled (mock-up)", centre=(px * 0.97, py * 0.97, -71.0), half_w=48, below=True)
    picture(base + [(p, PAPER) for p in pap_s] + [(s1, CLEAR_S1)], os.path.join(out, "rh_below_clear.png"), elev=-55, azim=-90,
            title="from below, S1 see-through as the 'transparent' sheet of purchase line 12, paper squares on the heads (mock-up)",
            centre=(px * 0.97, py * 0.97, -71.0), half_w=48, below=True)
    picture(base, os.path.join(out, "rh_below_bare.png"), elev=-55, azim=-90,
            title="from below, S1 off: the dry fit (6.1), or S1 hidden in the STEP (mock-up)",
            centre=(px * 0.97, py * 0.97, -71.0), half_w=48, below=True)
    tr = top_s.rotate((0, 0, 0), (1, 0, 0), 180)
    tx, ty = polar_xy(150.0, a_mid)
    picture([(tr, AL)], os.path.join(out, "rh_top_ring_under.png"), elev=30, azim=-90,
            title="top ring M-D05 upside down: two of the twelve bosses dia 4.8 x 7.0 (mock-up)", centre=(tx, -ty, 63.0), half_w=50)

    # ---------------------------------------------------------------- numbers for the review
    r_lip_in, r_lip_out, rs = 124.2, 163.3, C.RS
    half_t = sqrt(r_lip_out ** 2 - rs ** 2)
    print("\nNUMBERS")
    print("straight edge laid along the circle over a head stays on the recess floor if no longer than %.1f mm" % (2 * half_t))
    print("straight edge laid across (radially): recess width %.1f mm, lips 1.0 high: a ruler bridges the lips" % (r_lip_out - r_lip_in))
    for L in (85.6, 54.0):
        print("  card edge %.1f mm along the circle: ends at r %.2f (lip at %.1f)" % (L, sqrt(rs ** 2 + (L / 2) ** 2), r_lip_out))
    d_ring = 326.0
    for W, H in ((500, 500), (500, 1000), (36 * 25.4, 36 * 25.4), (1000, 1000)):
        n = int(W // d_ring) * int(H // d_ring)
        print("rings of dia %.0f in a %.0f x %.0f mm sheet (square nesting): %d" % (d_ring, W, H, n))
    # two circles along the diagonal of a 500 square: centres at (163,163) and (337,337)
    print("two rings on the diagonal of a 500 square: centre distance %.1f mm, needed %.1f" % (sqrt(2) * (500 - 2 * 163), d_ring))
    vol = lambda s: s.Volume()  # noqa: E731
    print("masses (g): seat ring r4 %.1f, top ring r4 %.1f, glass %.1f, S1 %.1f" % (
        vol(seat4) * 2.70e-3, vol(top4) * 2.70e-3, vol(glass) * 2.23e-3, vol(by3["S1"].shape) * 1.15e-3))
    # head proud if the shop leaves the thread short: tip reach into the boss
    shank = C.RIM["rim_screw"][1] - k
    print("rim screw in the BARE top ring: tip %.2f mm (nominal) / %.2f (long) below the boss end when the head's cone meets "
          "the 3.3 lead-in; full thread 6.5 min, drill 7.3 max" % (0.15 + shank, 0.15 + shank + 0.29))
    print("socket-head M3 x 8 (91290A113 / 91292A112) in the bare top ring: tip 8.0 below the boss end: past the drill's "
          "full diameter (7.3 max) onto its point, 0.95 under the seen face")


if __name__ == "__main__":
    main()
