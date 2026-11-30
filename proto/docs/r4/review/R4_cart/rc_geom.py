"""Review of R4_cartridge.md (first round): independent geometry check against the r3 model.
Builds the r3 cap M-C01, basket M-K01, cord S5, nut, hub, glass from proto/cad/p1 (unchanged), probes their real faces
where the cartridge touches them, builds the cartridge frame M-C10 again from the definition's parameter block
(section 10.2, coded here independently of cart_mockup.py) and measures its clearances at 12 angles (the cartridge has
no key, so every angle must be clear).  Run:  python3 proto/docs/r4/review/R4_cart/rc_geom.py   (about 2 to 4 min)
Output: rc_geom.out next to this file.  Frame: r from the lid axis, z up, mm (z 0 = glass outer surface at r 46).
"""
import os
import sys
from math import pi, cos, sin, radians

HERE = os.path.dirname(os.path.abspath(__file__))
CAD = os.path.abspath(os.path.join(HERE, "..", "..", "..", "..", "cad", "p1"))
sys.path.insert(0, CAD)
import cadquery as cq  # noqa: E402
from lib import box, cylinder, rot, poly_profile, rect_profile, fuse_all  # noqa: E402
from params import P  # noqa: E402
import assembly  # noqa: E402

OUT = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    OUT.append(s)


def z_hits(shape, r, ang, z0=-45.0, z1=12.0):
    """z intervals where a vertical line at (r, ang) passes through the shape."""
    x, y = r * cos(radians(ang)), r * sin(radians(ang))
    probe = box(x - 0.02, x + 0.02, y - 0.02, y + 0.02, z0, z1)
    s = shape.intersect(probe)
    return sorted((round(b.BoundingBox().zmin, 3), round(b.BoundingBox().zmax, 3)) for b in s.Solids())


def r_hits(shape, z, ang, r0=0.0, r1=80.0):
    """r intervals where a radial line at height z and angle ang passes through the shape."""
    probe = rot(box(r0, r1, -0.02, 0.02, z - 0.02, z + 0.02), ang)
    s = shape.intersect(probe)
    res = []
    for b in s.Solids():
        bb = b.BoundingBox()
        pts = [(bb.xmin, bb.ymin), (bb.xmax, bb.ymax)]
        rr = sorted((x * x + y * y) ** 0.5 for x, y in pts)
        res.append((round(rr[0], 3), round(rr[1], 3)))
    return sorted(res)


# ------------------------------------------------------------------ definition section 10.2 (coded independently)
D = dict(ring_r=(67.2, 68.4), ring_z=(-31.0, -21.4), flange_r=72.5, flange_z=(-31.0, -29.5), rim_r=(71.3, 72.5),
         rim_top=-27.5, rib_up=(69.2, -23.1, -22.1), rib_lo=(69.0, -25.0, -24.0), web_r=(64.5, 67.25), web_w=5.0,
         spoke_w=(2.0, 5.0), cup_r=(32.25, 33.25), cup_z=(-13.75, 4.95), tab_r=(67.5, 69.5), tab_len=14.0, tab_z=-35.3,
         lip=(68.4, 71.8, 0.8), pack_r=67.0, pot_bead_h=0.5)


def cap_under_def(r):
    """The definition's cap underside line (section 2.1, spokes' top +1.0)."""
    pts = [(33.25, -13.75), (35.25, -13.75), (38.0, -14.5), (42.0, -14.7), (66.6, -18.08)]
    for (a, za), (b, zb) in zip(pts, pts[1:]):
        if a <= r <= b:
            return za + (zb - za) * (r - a) / (b - a)
    return None


def spoke_top(r):
    # definition: (66.6,-19.08),(42.0,-15.7),(38.0,-15.5),(35.25,-14.75),(33.25,-14.75)
    pts = [(33.25, -14.75), (35.25, -14.75), (38.0, -15.5), (42.0, -15.7), (66.6, -19.08)]
    for (a, za), (b, zb) in zip(pts, pts[1:]):
        if a <= r <= b:
            return za + (zb - za) * (r - a) / (b - a)


def spoke_under(r):
    # definition: z -21.0 from r 66.6 to 45, rising to -18.75 at r 33.25
    if r >= 45.0:
        return -21.0
    return -21.0 + (45.0 - r) / (45.0 - 33.25) * 2.25


def build_frame():
    r0, r1 = D["ring_r"]
    z0, z1 = D["ring_z"]
    ring = rect_profile(r0, r1, z0, z1).revolve()
    flange = rect_profile(r1 - 0.01, D["flange_r"], D["flange_z"][0], D["flange_z"][1]).revolve()
    rim = rect_profile(D["rim_r"][0], D["rim_r"][1], D["flange_z"][1] - 0.01, D["rim_top"]).revolve()
    ribu = rect_profile(r1 - 0.01, D["rib_up"][0], D["rib_up"][1], D["rib_up"][2]).revolve()
    ribl = rect_profile(r1 - 0.01, D["rib_lo"][0], D["rib_lo"][1], D["rib_lo"][2]).revolve()
    adds = [flange, rim, ribu, ribl]
    # spokes: side outline in (r,z), extruded wide, cut to the plan (2.0 to r 50, 5.0 at r 64.5 to 66.6)
    rs = [33.25, 35.25, 38.0, 42.0, 50.0, 60.0, 66.6]
    top = [(r, spoke_top(r)) for r in rs]
    bot = [(r, spoke_under(r)) for r in reversed(rs)]
    foot = [(29.5, -13.75)]
    outline = foot + top + bot
    side = cq.Workplane("XZ").polyline(outline).close().extrude(5.0, both=True).val()
    plan = cq.Workplane("XY").polyline([(29.0, -1.0), (50.0, -1.0), (64.5, -2.5), (66.7, -2.5), (66.7, 2.5), (64.5, 2.5),
                                        (50.0, 1.0), (29.0, 1.0)]).close().extrude(60).translate((0, 0, -40)).val()
    spoke = side.intersect(plan)
    web = box(D["web_r"][0], 66.6, -2.5, 2.5, -31.0, -21.0).fuse(box(66.6, D["web_r"][1] + 0.01, -2.5, 2.5, -31.0, -21.4))
    for a in (0.0, 120.0, 240.0):
        adds += [rot(spoke, a), rot(web, a)]
    cup = rect_profile(D["cup_r"][0], D["cup_r"][1], D["cup_z"][0], D["cup_z"][1]).revolve()
    floor = cylinder(D["cup_r"][0] + 0.01, -13.75, -12.75)  # solid floor: only for clearances
    adds += [cup, floor]
    for a in (90.0, 270.0):
        adds.append(rot(box(D["tab_r"][0], D["tab_r"][1], -7.0, 7.0, D["tab_z"], -30.99), a))
    return fuse_all(ring, adds)


def main():
    parts, _, _ = assembly.build(verbose=False, only=["lid_glass", "lid_hub_nut", "lid_cartridge", "lid_basket"])
    by = {}
    for p in parts:
        by.setdefault(p.pn, p)
    say("r3 parts built:", sorted(by))
    cap, bk = by["M-C01"].shape, by["M-K01"].shape
    rd = P["nut_rot"]
    say("nut_rot (angle of the cap's own frame in the lid):", rd)

    say("\n== A. The r3 cap M-C01, probed on the model (cap's own angles + nut_rot)")
    for a in (0.0, 60.0, 90.0):
        for r in (66.0, 67.0, 67.4, 68.0, 68.6, 69.0, 69.6, 70.5):
            h = z_hits(cap, r, a + rd, -30.0, -10.0)
            say("  cap at r %.1f, ang %5.1f: solid z intervals %s" % (r, a, h))
    for a in (0.0, 30.0, 90.0):
        say("  skirt at z -24.0, ang %5.1f: solid r %s" % (a, r_hits(cap, -24.0, a + rd, 60.0, 80.0)))
        say("  skirt at z -26.9, ang %5.1f: solid r %s" % (a, r_hits(cap, -26.9, a + rd, 60.0, 80.0)))
        say("  chimney at z 0.0, ang %5.1f: solid r %s" % (a, r_hits(cap, 0.0, a + rd, 20.0, 40.0)))
    for a in (30.0, 150.0, 270.0, 60.0):
        say("  chimney stops, vertical line r 31.0, ang %5.1f: z %s" % (a, z_hits(cap, 31.0, a + rd, -15.0, 10.0)))
    # lowest point of the cap over the clean plenum, all angles: compare with the definition's line
    worst = []
    for a in range(0, 360, 15):
        for r in (36.0, 40.0, 45.0, 50.0, 55.0, 60.0, 64.0, 66.5):
            h = z_hits(cap, r, a, -25.0, -10.0)
            if h:
                zl = h[0][0]
                worst.append((round(zl - cap_under_def(r), 3), r, a, zl))
    worst.sort()
    say("  cap underside vs the definition's line (z_model - z_def), lowest 5 of 192 probes:", worst[:5])
    say("  highest 3:", worst[-3:])

    say("\n== B. The r3 basket M-K01, probed")
    for a in (0.0, 45.0):
        say("  basket at z -26.0, ang %4.1f: solid r %s" % (a, r_hits(bk, -26.0, a + rd, 60.0, 80.0)))
        for r in (67.5, 68.5, 69.5, 70.5, 71.5, 72.5):
            say("  basket at r %.1f, ang %4.1f: z %s" % (r, a, z_hits(bk, r, a + rd, -40.0, -20.0)))
    for a in (90.0, 30.0):
        say("  basket bead / key region r 73.4, ang %5.1f: z %s" % (a, z_hits(bk, 73.4, a + rd, -32.0, -20.0)))

    say("\n== C. The frame (definition 10.2, coded here) against the r3 parts at 12 angles (no key: all must clear)")
    fr0 = build_frame()
    say("  frame valid %s, solids %d, volume %.2f cm3" % (fr0.isValid(), len(fr0.Solids()), fr0.Volume() / 1000))
    others = {pn: by[pn].shape for pn in ("M-C01", "M-K01", "S5", "M-H02", "M-H01", "M-C02", "BP-28") if pn in by}
    res = {}
    for a in range(0, 120, 10):
        f = rot(fr0, rd + a)
        row = []
        for pn, s in others.items():
            d = f.distance(s)
            ov = f.intersect(s).Volume()
            row.append("%s %.3f%s" % (pn, d, "" if ov < 1e-3 else " OVERLAP %.3f" % ov))
            res.setdefault(pn, []).append(d)
        say("  turned %3d deg: " % a + ", ".join(row))
    for pn, v in res.items():
        say("  %-6s smallest %.3f, largest %.3f over the 12 angles" % (pn, min(v), max(v)))

    say("\n== D. The lip G11 as cut (flat ring r 68.4 to 71.8, z -24.0 to -23.2) against the cap")
    lip = rect_profile(68.42, 71.8, -23.95, -23.15).revolve()
    ov = lip.intersect(cap).Volume()
    ring_vol = pi * (71.8 ** 2 - 70.85 ** 2) * 0.8
    say("  lip/cap overlap %.1f mm3; a full ring r 70.85 to 71.8 x 0.8 would be %.1f mm3 (so the overlap is the bore only: %s)"
        % (ov, ring_vol, abs(ov - ring_vol) < 0.03 * ring_vol))
    out = os.path.join(HERE, "rc_geom.out")
    open(out, "w").write("\n".join(OUT) + "\n")
    print("written", out)


if __name__ == "__main__":
    main()
