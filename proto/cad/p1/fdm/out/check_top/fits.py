"""P-top check (independent): fits and overlaps measured on fdm/out/brep/ solids with my own probes.
Run from proto/cad/p1:  bash -c "ulimit -v 4500000; timeout 1200 python3 fdm/out/check_top/fits.py [part ...]"
Parts: static, hat, board, wheel, top, neighbours, master
"""
import math
import os
import sys
import time

P1 = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, P1)
import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402
from lib import box, common_volume, cylinder, min_distance, polar_xy, ring, sector  # noqa: E402

BREP = os.path.join(P1, "fdm", "out", "brep")
O, Z = V(0, 0, 0), V(0, 0, 1)
T0 = time.time()


def load(k):
    return cq.Shape.importBrep(os.path.join(BREP, k + ".brep"))


def out(*a):
    print("[%5.0fs] " % (time.time() - T0) + " ".join(str(x) for x in a), flush=True)


def rays_r(shape, z, ang, r0, r1, d=0.01):
    """Solid intervals along a radial line (my own: box pin, intervals by the vertices' radii)."""
    pin = box(r0, r1, -d / 2, d / 2, z - d / 2, z + d / 2).rotate(O, Z, ang)
    x = shape.intersect(pin)
    res = []
    for s in x.Solids():
        if s.Volume() < 1e-12:
            continue
        rs = [math.hypot(*v.toTuple()[:2]) for v in s.Vertices()]
        res.append((round(min(rs), 3), round(max(rs), 3)))
    return sorted(res)


def rays_z(shape, x, y, z0, z1, d=0.01):
    pin = box(x - d / 2, x + d / 2, y - d / 2, y + d / 2, z0, z1)
    xs = shape.intersect(pin)
    return sorted((round(s.BoundingBox().zmin, 3), round(s.BoundingBox().zmax, 3)) for s in xs.Solids() if s.Volume() > 1e-12)


def main(which):
    hat = load("M-T02_hat")
    wheel = load("M-FW02_fan-wheel")
    top = load("M-T01_drum-top")
    out("loaded; valid", hat.isValid(), wheel.isValid(), top.isValid(), "solids", len(hat.Solids()), len(wheel.Solids()), len(top.Solids()))
    out("volumes cm3 hat %.2f wheel %.2f top %.2f" % (hat.Volume() / 1e3, wheel.Volume() / 1e3, top.Volume() / 1e3))
    for nm, s in (("hat", hat), ("wheel", wheel), ("top", top)):
        bb = s.BoundingBox()
        out("box", nm, "x %.2f..%.2f y %.2f..%.2f z %.2f..%.2f" % (bb.xmin, bb.xmax, bb.ymin, bb.ymax, bb.zmin, bb.zmax))

    from params import P
    # bought parts in the PRINTED positions (fan board 0.1 lower: z 30.5)
    from bought import motor as BM
    from bought import fasteners as F
    from fits import M2
    zs = P["z_bell"] + P["motor_H"]
    mot = BM.motor("BP-50", worst=True).translate(V(0, 0, zs))
    leads = BM.leads_up("BP-50", z_from=0.0, z_to=31.5 + 1.0 - zs).translate(V(0, 0, zs))
    pcd, _, _, a0 = P["hat_motor_holes"]
    mscrews = [M2.screw_solid("csk", 4.0, *polar_xy(pcd / 2, a0 + 90.0 * i), P["hat_boss"][1], up=False) for i in range(4)]
    cup_head_proud = (4.0 - 3.6) / 2 + 0.2
    cscrews = [M2.screw_solid("csk", 3.0, x, 0.0, P["cup"]["floor"][0] - cup_head_proud, up=True) for x in (-2.5, 2.5)]
    fb = dict(P["fb"])
    fb["z"] = (30.5, 31.5)
    P["fb"] = fb
    import boards
    board = boards.fan_board_envelope()
    hd, hr, ha = fb["holes"]
    fbs = []
    for a in ha:
        x, y = polar_xy(hr, a)
        fbs.append(F.washer_solid("93475A210", x, y, 31.5 + 0.03))
        fbs.append(F.solid("92095A177", x, y, 31.5 + 0.03 + 0.5 + 0.03, up=False))
    J = P["r4_joint"]
    c = J["col"]
    cins = [F.insert_solid("94459A130", *polar_xy(c["r"], a), z_open=17.0, up=True) for a in c["angles"]]
    nins = [F.insert_solid("94459A130", x, y, z_open=37.0, up=False) for x, y in P["collar_nuts"][0]]
    out("bought built")

    if "static" in which:
        # pair overlaps
        pairs = [("hat", hat, "top", top), ("hat", hat, "wheel", wheel), ("wheel", wheel, "top", top)]
        for a, A, b, B in pairs:
            out("OVERLAP %s/%s %.4f mm3" % (a, b, common_volume(A, B)))
        bought = [("motor", mot), ("leads", leads)] + [("mscrew%d" % i, s) for i, s in enumerate(mscrews)] + [("cupscrew%d" % i, s) for i, s in enumerate(cscrews)] + \
                 [("board", board)] + [("fbscrew%d" % i, s) for i, s in enumerate(fbs)] + [("colins%d" % i, s) for i, s in enumerate(cins)] + [("neckins%d" % i, s) for i, s in enumerate(nins)]
        for bn, B in bought:
            for pn, Pp in (("hat", hat), ("wheel", wheel), ("top", top)):
                v = common_volume(B, Pp)
                d = min_distance(B, Pp)
                if v > 1e-4 or d < 0.6:
                    out("BOUGHT %-10s %-5s overlap %.4f mm3  dist %.3f" % (bn, pn, v, d))

    if "hat" in which:
        # opening radius all round (between ribs/key) at z 26.3 and at the flange's lower edge z 25.7
        for z in (25.7, 26.3, 26.9):
            rs = []
            for k in range(0, 360, 3):
                iv = rays_r(top, z, k, 20.0, 30.0)
                rs.append((iv[0][0] if iv else 99, k))
            rs.sort()
            out("opening z %.1f: smallest r %s ; largest r %s" % (z, rs[:8], rs[-3:]))
        hz = rays_r(hat, 26.3, 90.0, 20.0, 30.0)
        out("hat flange at z 26.3, 90 deg:", hz)
        for z in (25.6, 26.0, 26.5, 26.95):
            out("hat flange r at z %.2f:" % z, rays_r(hat, z, 60.0, 20.0, 30.0))
        # per-rib overlap
        for a in (0.0, 120.0, 240.0):
            s = sector(24.0, 27.0, 25.0, 27.5, a, 6.0)
            out("rib at %3.0f: overlap with hat %.4f mm3" % (a, common_volume(hat.intersect(s), top.intersect(s))))
        # key / notch
        ks = sector(23.0, 27.0, 25.0, 27.5, 180.0, 20.0)
        out("key 180: overlap %.4f, min dist %.3f" % (common_volume(hat, top.intersect(ks)), min_distance(hat.intersect(ks), top.intersect(ks))))
        for y in (-1.9, -1.5, 0.0, 1.5, 1.9):
            out("  at y %.1f, z 26.3, x from -27: top" % y, [(round(-b, 3), round(-a, 3)) for a, b in [(iv[0], iv[1]) for iv in []]])
        for yy in (-1.6, 1.6):
            pin = box(-27.5, -23.0, yy - 0.005, yy + 0.005, 26.295, 26.305)
            t_ = [(round(s.BoundingBox().xmin, 3), round(s.BoundingBox().xmax, 3)) for s in top.intersect(pin).Solids()]
            h_ = [(round(s.BoundingBox().xmin, 3), round(s.BoundingBox().xmax, 3)) for s in hat.intersect(pin).Solids()]
            out("  key line y %.1f z 26.3: top x %s  hat x %s" % (yy, t_, h_))
        for xx in (-25.5, -25.0):
            pin = box(xx - 0.005, xx + 0.005, -4, 4, 26.295, 26.305)
            t_ = [(round(s.BoundingBox().ymin, 3), round(s.BoundingBox().ymax, 3)) for s in top.intersect(pin).Solids()]
            h_ = [(round(s.BoundingBox().ymin, 3), round(s.BoundingBox().ymax, 3)) for s in hat.intersect(pin).Solids()]
            out("  key line x %.1f z 26.3: top y %s  hat y %s" % (xx, t_, h_))
        # pilaster undersides and tops, hat flange top
        for a in P["pilasters"][0]:
            out("pilaster %.1f: z intervals at r 25.0:" % a, rays_z(top, *polar_xy(25.0, a), 20, 40), " hat at r 25.0:", rays_z(hat, *polar_xy(25.0, a), 20, 40))
        for a in P["hat_posts"][3]:
            out("hat post %.0f: z intervals at r 22.8 (beside the hole):" % a, rays_z(hat, *polar_xy(22.8, a), 20, 40), " hole at r 21:", rays_z(hat, *polar_xy(21.0, a), 20, 40))
            out("   post hole radius at z 29 :", rays_r(hat.translate(V(*[-v for v in polar_xy(21.0, a)], 0)), 29.0, 0.0, 0.0, 5.0))
        d = min_distance(hat.intersect(ring(17.0, 27.0, 27.05, 31.0)), top)
        out("hat posts (above the flange) to the drum top (pilasters): %.3f" % d)
        # insertion path: hat from 3 below up to home in 0.1 steps; overlap outside the three ribs
        ribzone = [sector(24.0, 27.0, 24.0, 28.0, a, 8.0) for a in (0.0, 120.0, 240.0)]
        topx = top
        for rz in ribzone:
            topx = topx.cut(rz)
        topx = topx.intersect(cylinder(32.0, 22.0, 32.0))
        worst = 0.0
        for k in range(0, 31):
            dz = -3.0 + 0.1 * k
            v = common_volume(hat.translate(V(0, 0, dz)), topx)
            worst = max(worst, v)
        out("hat push-in path dz -3.0..0 (0.1 steps): largest overlap outside the ribs %.4f mm3" % worst)
        # grown: hat shifted 0.15 sideways (worst) against the opening without ribs
        for a in range(0, 360, 30):
            v = common_volume(hat.translate(V(*polar_xy(0.15, a), 0)), topx)
            out("  hat shifted 0.15 to %3d deg: overlap outside ribs %.4f" % (a, v))

    if "board" in which:
        out("board to top %.3f, to hat %.3f" % (min_distance(board, top), min_distance(board, hat)))
        for a in P["pilasters"][0]:
            pil = top.intersect(sector(23.5, 26.5, 27.5, 30.5, a, 20.0))
            d = min_distance(board, pil)
            out("board envelope to pilaster %.1f: %.3f" % (a, d))
            for s in (0.1, 0.2):
                v = common_volume(board.translate(V(*polar_xy(s, a), 0)), pil)
                v2 = min_distance(board.translate(V(*polar_xy(s, a), 0)), pil)
                out("   board shifted %.1f towards it: overlap %.4f dist %.3f" % (s, v, v2))
        # where is the closest point
        from OCP.BRepExtrema import BRepExtrema_DistShapeShape
        dd = BRepExtrema_DistShapeShape(board.wrapped, top.wrapped)
        dd.Perform()
        for i in range(1, min(dd.NbSolution(), 6) + 1):
            p1, p2 = dd.PointOnShape1(i), dd.PointOnShape2(i)
            out("   closest board-top pair %d: board (%.2f %.2f %.2f) r %.2f a %.1f  top (%.2f %.2f %.2f)" % (i, p1.X(), p1.Y(), p1.Z(), math.hypot(p1.X(), p1.Y()), math.degrees(math.atan2(p1.Y(), p1.X())), p2.X(), p2.Y(), p2.Z()))
        bb = board.BoundingBox()
        out("board envelope z %.2f..%.2f" % (bb.zmin, bb.zmax))

    if "wheel" in which:
        out("wheel cup: bore r at z 20 (0/90 deg):", rays_r(wheel, 20.0, 0.0, 0.0, 20.0), rays_r(wheel, 20.0, 90.0, 0.0, 20.0))
        out("wheel cup floor z at r 6 (0 deg):", rays_z(wheel, 6.0, 0.0, 10, 30), " at r 3.5 (90):", rays_z(wheel, 0.0, 3.5, 10, 30), " at r 12, 90:", rays_z(wheel, 0.0, 12.0, 10, 30))
        out("wheel at r 2.5 x axis (screw axis):", rays_z(wheel, 2.5, 0.0, 10, 30), " r 1.6:", rays_z(wheel, 1.6, 0.0, 10, 30), " r 1.0:", rays_z(wheel, 1.0, 0.0, 10, 30))
        for zz in (13.7, 14.0, 14.3):
            pin = box(0.0, 6.0, -0.005, 0.005, zz - 0.005, zz + 0.005)
            out("   floor along +x at z %.1f: %s" % (zz, [(round(s.BoundingBox().xmin, 3), round(s.BoundingBox().xmax, 3)) for s in wheel.intersect(pin).Solids()]))
        out("motor/wheel overlap %.4f, dist %.3f" % (common_volume(mot, wheel), min_distance(mot, wheel)))
        for i, s in enumerate(cscrews):
            out("cup screw %d: overlap wheel %.4f; bb z %.2f..%.2f" % (i, common_volume(s, wheel), s.BoundingBox().zmin, s.BoundingBox().zmax))
        for nm, k in (("lower drum", "M-FW01_lower-drum"), ("pilot sleeve", "M-F02_pilot-sleeve"), ("guard", "M-F01_inlet-guard"), ("cap", "M-C01_cartridge-cap"),
                      ("hub", "M-H01_hub"), ("nut", "M-H02_clamp-nut")):
            try:
                S = load(k)
            except Exception as e:
                out("load", k, e)
                continue
            ds = [min_distance(wheel, S)]
            for i, s in enumerate(cscrews):
                ds.append(min_distance(s, S))
            dm = min_distance(mot, S)
            out("%s: wheel %.3f, cup screws %.3f / %.3f, motor+stub %.3f" % (nm, ds[0], ds[1], ds[2], dm))
        ld = load("M-FW01_lower-drum")
        w = P["wheel"]
        pitch = 360.0 / w["blades"]
        res = {}
        for k in range(12):
            wk = wheel.rotate(O, Z, k * pitch / 12.0)
            for nm, S in (("top", top), ("hat", hat), ("ld", ld)):
                d = min_distance(wk, S)
                res[nm] = min(res.get(nm, 99), d)
        out("wheel turned 12 steps over one blade pitch: least distance top %.3f hat %.3f lower drum %.3f" % (res["top"], res["hat"], res["ld"]))
        # unfavourable: motor 0.7 short (H 12.8, wheel up) + 0.15; motor 0.3 long (H 13.8, wheel down) + 0.15; sideways 0.15 + runout 0.1
        for dz, nm in ((0.85, "up 0.85 (H 12.8 and +0.15)"), (-0.45, "down 0.45 (H 13.8 and +0.15)")):
            wk = wheel.translate(V(0, 0, dz))
            out("wheel %s: top %.3f hat %.3f lower drum %.3f" % (nm, min_distance(wk, top), min_distance(wk, hat), min_distance(wk, ld)))
        for a in range(0, 360, 45):
            wk = wheel.translate(V(*polar_xy(0.25, a), 0))
            out("wheel sideways 0.25 to %3d: top %.3f lower drum %.3f" % (a, min_distance(wk, top), min_distance(wk, ld)))

    if "top" in which:
        ld = load("M-FW01_lower-drum")
        out("top / lower drum overlap %.4f dist %.4f" % (common_volume(top, ld), min_distance(top, ld)))
        for a in c["angles"]:
            x, y = polar_xy(c["r"], a)
            out("column %.0f: top z at axis+2.6:" % a, rays_z(top, x + 2.6 * math.cos(math.radians(a)), y + 2.6 * math.sin(math.radians(a)), 10, 40),
                " lower drum:", rays_z(ld, x + 2.6 * math.cos(math.radians(a)), y + 2.6 * math.sin(math.radians(a)), 0, 30))
            out("   hole in top at z 17.05 / 17.3 / 20 / 22.7:", [rays_r(top.translate(V(-x, -y, 0)), zz, 0.0, 0.0, 6.0) for zz in (17.05, 17.3, 20.0, 22.7)])
            out("   hole floor (axis+1.0):", rays_z(top, x + 1.0, y, 14, 30), " lower drum pass r at z 15:", rays_r(ld.translate(V(-x, -y, 0)), 15.0, 0.0, 0.0, 6.0))
            out("   column outside r at z 18, 22 (from its axis):", [rays_r(top.translate(V(-x, -y, 0)), zz, a, 0.0, 8.0) for zz in (18.0, 22.0)])
        for x, y in P["collar_nuts"][0]:
            out("neck hole (%.1f, %.1f): r at z 36.95, 36.5, 34, 31.3:" % (x, y), [rays_r(top.translate(V(-x, -y, 0)), zz, 0.0, 0.0, 6.0) for zz in (36.95, 36.5, 34.0, 31.3)],
                " floor:", rays_z(top, x + 1.0, y, 20, 40))
            a = math.degrees(math.atan2(y, x))
            out("   walls round it along its radius:", rays_r(top, 34.0, a, 20.0, 40.0))
        for v in cins + nins:
            pass
        out("col inserts overlap top: %s" % [round(common_volume(i, top), 4) for i in cins])
        out("neck inserts overlap top: %s" % [round(common_volume(i, top), 4) for i in nins])

    if "master" in which or "master2" in which:
        import puck_top
        r4top, _ = puck_top.build_top()
        out("r4 top built")
        zones = [] if "master2" in which else [("neck top band z 36.0-37.5, r 26-36", ring(25.0, 36.5, 36.0, 38.0)),
                 ("latch zone r 29.5-33.7, 170-222 deg, z 37.0-45", sector(29.5, 33.7, 37.0, 45.0, 196.0, 52.0)),
                 ("column end band z 16.9-17.6", ring(46.0, 57.0, 16.5, 17.6)),
                 ("outside skin r 36-62 above z 26", ring(36.5, 62.0, 26.0, 40.0).cut(ring(36.5, 62.0, 26.0, 40.0).intersect(ring(0, 1, 0, 1))))]
        for nm, zn in zones:
            try:
                a = r4top.intersect(zn)
                b = top.intersect(zn)
                add = b.cut(a).Volume()
                rem = a.cut(b).Volume()
            except Exception as e:
                out("MASTER %s: boolean failed (%s); volumes printed %.4f r4 %.4f" % (nm, type(e).__name__, top.intersect(zn).Volume(), r4top.intersect(zn).Volume()))
                continue
            out("MASTER %s: printed-only %.4f mm3, r4-only %.4f mm3" % (nm, add, rem))
            if rem > 1e-3 or add > 1e-3:
                for s in a.cut(b).Solids():
                    bb = s.BoundingBox()
                    if s.Volume() > 1e-3:
                        out("    r4-only piece %.3f mm3 at x %.1f..%.1f y %.1f..%.1f z %.2f..%.2f" % (s.Volume(), bb.xmin, bb.xmax, bb.ymin, bb.ymax, bb.zmin, bb.zmax))
                for s in b.cut(a).Solids():
                    bb = s.BoundingBox()
                    if s.Volume() > 1e-3:
                        out("    printed-only piece %.3f mm3 at x %.1f..%.1f y %.1f..%.1f z %.2f..%.2f" % (s.Volume(), bb.xmin, bb.xmax, bb.ymin, bb.ymax, bb.zmin, bb.zmax))
        if "master2" in which:
            for nm, zn in (("latch zone r 29.5-33.7, 170-222 deg, z 37.0-45", sector(29.5, 33.7, 37.0, 45.0, 196.0, 52.0)),
                           ("column end band z 16.9-17.6", ring(46.0, 57.0, 16.5, 17.6))):
                out("MASTER2 %s: printed %.4f mm3, r4 %.4f mm3" % (nm, top.intersect(zn).Volume(), r4top.intersect(zn).Volume()))
            ld = load("M-FW01_lower-drum")
            for nm, sh in (("printed", top), ("r4", r4top)):
                for rr in (45.0, 52.0, 55.5):
                    shell = ring(rr - 0.1, rr + 0.1, 10.0, 30.0)
                    v = shell.Volume() - shell.intersect(sh).Volume() - shell.intersect(ld).Volume()
                    out("AIR %s top with the printed lower drum: open area on the cylinder r %.1f, z 10 to 30: %.1f mm2" % (nm, rr, v / 0.2))
        # the head base (printed) on the neck top
        for k in ("M-G01_head-base", "M-G09_latch-bolt"):
            try:
                S = load(k)
                out("%s vs top: overlap %.4f dist %.3f" % (k, common_volume(S, top), min_distance(S, top)))
            except Exception as e:
                out(k, e)
    out("done")


if __name__ == "__main__":
    main(sys.argv[1:] or ["static", "hat", "board", "wheel", "top", "master"])
