"""V-joint independent check: measurements on the model's solids (walls, fits at all three blocks, pilot clearance all round,
flow sections, strength sections, insert walls, skin, masses, round-trip difference of M-T01).

    python3 proto/docs/r4/check/joint/vj_measure.py      -> proto/docs/r4/check/joint/vj_measure.txt
"""
import json
import math
import os
import sys
import traceback

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vj_common import *  # noqa
from lib import ring, sector, cylinder, common_volume, min_distance, polar_xy, box  # noqa
from params import P  # noqa
import r4_checks_joint as RJ  # noqa

J = P["r4_joint"]
LINES = []
RES = {}


def out(s=""):
    print(s, flush=True)
    LINES.append(s)


def sect(name, fn):
    out("\n== " + name)
    try:
        fn()
    except Exception:  # noqa
        out("ERROR in %s:\n%s" % (name, traceback.format_exc()))
    open(os.path.join(OUT, "vj_measure.txt"), "w").write("\n".join(LINES) + "\n")


parts, derived = build_retry(["lid_hub_nut", "puck_drum", "puck_top", "lid_glass", "lid_cartridge", "puck_fan"])
pn = {}
for p in parts:
    pn.setdefault(p.pn + ":" + p.name, p)
    pn.setdefault(p.pn, p)
hub, drum, top, slv = pn["M-H01"].shape, pn["M-FW01"].shape, pn["M-T01"].shape, pn["M-F02"].shape
glass, g1, nut = pn["M-D01"].shape, pn["G1"].shape, pn["M-H02"].shape
HALF = {90.0: 11.0, 205.0: 8.0, 330.0: 8.0}


def masses():
    for k in ("M-H01", "G1", "M-FW01", "M-F02", "M-T01", "BP-72", "M-F04", "M-S01", "BP-16", "M-F01"):
        p = pn[k]
        out("%-8s %-16s solids %d qty %d valid %s mass %.2f g  material %s" % (p.pn, p.name, len(p.shape.Solids()), p.qty, p.shape.isValid(), p.mass(), p.material[:60]))
    for p in parts:
        if p.pn == "BP-70":
            out("%-8s %-16s solids %d qty %d valid %s mass %.2f g  title %s" % (p.pn, p.name, len(p.shape.Solids()), p.qty, p.shape.isValid(), p.mass(), p.title[:70]))


def walls():
    rules = {"M-H01": 0.8, "M-FW01": 1.0, "M-T01": 1.0, "M-F02": 0.8, "M-S01": 0.8, "M-F04": 1.0}
    for k, lim in rules.items():
        s = pn[k].shape
        if len(s.Solids()) > 1:
            s = cq.Shape.cast(s.Solids()[0].wrapped)
        res = wall_thickness(s, defl=0.08 if k in ("M-S01", "M-F04", "M-F02") else 0.15)
        res.sort(key=lambda x: x[0])
        under = [x for x in res if x[0] < lim - 0.02]
        # cluster the thinnest places
        seen, top_ = [], []
        for t, c in res:
            r, a, z = rz(c)
            if any(abs(r - r2) < 1.5 and min(abs(a - a2), 360 - abs(a - a2)) * r / 57.3 < 3.0 and abs(z - z2) < 1.5 for r2, a2, z2 in seen):
                continue
            seen.append((r, a, z))
            top_.append("t %.2f at r %.1f a %.0f z %.2f" % (t, r, a, z))
            if len(top_) >= 8:
                break
        out("%-7s rule >= %.1f: rays %d, smallest %.3f, under the rule %d rays; thinnest places: %s" % (k, lim, len(res), res[0][0] if res else -1, len(under), "; ".join(top_)))
        RES["wall_" + k] = res[0][0] if res else None


def fits():
    for a, h in HALF.items():
        lz = RJ.probe_z(hub, 57.0, a)
        lug = [iv for iv in lz if iv[0] > 4.0]
        tr = RJ.probe_z(hub, J["track_r"], a - 3.0)
        track = max(iv[1] for iv in tr) if tr else -1
        fz = [iv for iv in RJ.probe_z(drum, 56.0, a) if iv[0] < 3.0 and iv[1] < 6.0]
        beam = [iv[0] for iv in RJ.probe_z(drum, 57.5, a) if iv[0] > 7.0]
        wall = [iv for iv in RJ.probe_r(drum, 6.8, a) if iv[1] > 60.0]
        hr = [iv for iv in RJ.probe_r(hub, 6.8, a) if iv[1] > 55]
        fe = [iv for iv in RJ.probe_r(drum, 3.8, a) if 54.0 < iv[0] < 56.0]
        pe = [iv for iv in RJ.probe_r(hub, 3.8, a) if iv[1] > 53.0]
        bz = [iv for iv in RJ.probe_r(drum, 6.0, a) if 44.0 < iv[1] < 51.5]
        pp = [iv for iv in RJ.probe_r(hub, 6.0, a) if iv[0] > 50.0]
        bf = [iv for iv in RJ.probe_z(drum, J["boss"][0] + 2.6, a) if iv[0] < 6.0]
        tk = [iv for iv in RJ.probe_z(hub, J["boss"][0] + 2.6, a) if iv[1] < 4.0]
        out("block %3.0f: lug t %.3f (z %.2f-%.2f); lug underside - track %.3f; foot t %.3f (top z %.3f); seat gap lug-foot %.3f; lug top->beam %.3f; "
            "lug end->wall %.3f; foot end->post %.3f; boss->post %.3f; boss face->track %.3f" % (
                a, lug[0][1] - lug[0][0], lug[0][0], lug[0][1], lug[0][0] - track, fz[0][1] - fz[0][0], fz[0][1], lug[0][0] - fz[0][1],
                (min(beam) - lug[0][1]) if beam else -1, (wall[-1][0] - hr[-1][1]) if wall and hr else -1,
                (fe[0][0] - pe[-1][1]) if fe and pe else -1, (pp[0][0] - bz[-1][1]) if bz and pp else -1, (bf[0][0] - tk[-1][1]) if bf and tk else -1))
        # seat area at this block
        lugs = hub.intersect(sector(54.0, 58.6, J["lug_z"][0], J["lug_z"][1], a, 2 * h + 2))
        area = common_volume(lugs.translate(V(0, 0, -0.05)), drum) / 0.05
        out("           seat area (lug moved 0.05 into the foot) %.1f mm2" % area)
        RES["seat_%d" % a] = area
    # pilot clearance all round, at z 2.4 (full cylinder part of the bore over the register)
    gaps = []
    for k in range(0, 360, 5):
        s_ = [iv for iv in RJ.probe_r(slv, 2.4, float(k), 30, 40)]
        h_ = [iv for iv in RJ.probe_r(hub, 2.4, float(k), 30, 40)]
        if s_ and h_:
            gaps.append(min(iv[0] for iv in s_) - max(iv[1] for iv in h_ if iv[1] < 37.0))
    out("pilot radial clearance at z 2.4, 72 angles: min %.4f max %.4f (definition 0.05 nominal, 0.05-0.10 with tolerances)" % (min(gaps), max(gaps)))
    # capture: sleeve mouth radius at its end vs the register's top radius
    ms = [iv for iv in RJ.probe_r(slv, 1.92, 10.0, 30, 40)]
    rt = [iv for iv in RJ.probe_r(hub, 3.68, 10.0, 30, 40)]
    out("pilot capture: sleeve mouth inner r at z 1.92 %.3f; register outer r at z 3.68 %.3f; capture %.3f (needed: lug end to wall 0.50 nominal, 0.88 worst)" % (
        min(iv[0] for iv in ms), max(iv[1] for iv in rt if iv[1] < 37), min(iv[0] for iv in ms) - max(iv[1] for iv in rt if iv[1] < 37)))
    # chimney top vs sleeve mouth (risk R9)
    if "M-C01" in pn:
        cb = pn["M-C01"].shape.BoundingBox()
        ch = [iv for iv in RJ.probe_r(pn["M-C01"].shape, cb.zmax - 0.05, 10.0, 0, 60)]
        ch2 = [iv for iv in RJ.probe_r(pn["M-C01"].shape, cb.zmax - 1.5, 10.0, 0, 60)]
        out("cartridge cap top z %.2f; outer r at its top %.3f, 1.5 below %.3f; sleeve bore r above the shoulder %.3f; pilot mouth r %.3f" % (
            cb.zmax, max(iv[1] for iv in ch) if ch else -1, max(iv[1] for iv in ch2) if ch2 else -1,
            min(iv[0] for iv in RJ.probe_r(slv, 6.0, 10.0, 30, 40)), min(iv[0] for iv in ms)))
        out("cartridge cap to pilot sleeve, locked: %.3f; to lower drum %.3f; to guard %.3f" % (
            min_distance(pn["M-C01"].shape, slv), min_distance(pn["M-C01"].shape, drum), min_distance(pn["M-C01"].shape, pn["M-F01"].shape)))
    # stop contact and plunger
    out("plunger bodies to hub (locked) %.4f; balls (as modelled) common with hub %.4f mm3" % (min_distance(RJ.plunger_bodies(), hub), common_volume(pn["BP-72"].shape, hub)))
    # skirt edge all round
    sk = drum.intersect(ring(60.01, 62.0, -5.0, 3.0))
    out("drum skirt r>60: lowest z all round %.3f" % sk.BoundingBox().zmin)


def flow():
    gl = lambda r: max(iv[1] for iv in RJ.probe_z(glass, r, 15.0))  # noqa
    rows = []
    for r in (42.05, 43.0, 44.0, 45.0, 46.0, 47.0, 48.0, 49.0, 50.0, 51.0, 52.0, 53.0, 53.9, 54.5, 55.0, 55.5, 56.0, 56.5, 57.0, 57.5, 58.0, 58.5, 59.0, 59.5, 59.9):
        zlo, zhi = gl(r) + 1e-3, 10.19
        shell = ring(r - 0.01, r + 0.01, zlo, zhi)
        gross = shell.Volume()
        solid = sum(common_volume(shell, s) for s in (hub, drum, g1, nut, slv))
        free = (gross - solid) / 0.02 / 100.0
        rows.append((r, free))
        out("cylinder section r %.2f (glass top z %.2f to z 10.19): gross %.2f cm2, free %.2f cm2" % (r, zlo, gross / 0.02 / 100, free))
    mn = min(rows, key=lambda x: x[1])
    out("smallest cylinder section r 42-60: %.2f cm2 at r %.2f (named under-deck r 42: 17.15; under-skirt throat 18.47)" % (mn[1], mn[0]))
    RES["flow_min"] = mn
    # under-deck height at r 42.05 all round
    hs = []
    for k in range(0, 360, 10):
        dk = [iv for iv in RJ.probe_z(drum, 42.05, float(k)) if iv[0] > 5]
        ht = [iv for iv in RJ.probe_z(hub, 42.05, float(k)) if iv[1] < 5]
        if dk and ht:
            hs.append(dk[0][0] - ht[-1][1])
    out("under-deck gap at r 42.05, 36 angles: min %.3f max %.3f -> 2 pi r h min %.2f cm2" % (min(hs), max(hs), 2 * math.pi * 42.05 * min(hs) / 100))
    # annulus entry: sleeve outer radius all round
    so = slv.intersect(ring(0, 60, -5, J["pilot"]["flange_z"][0] - 0.01)).BoundingBox()
    out("pilot sleeve outer radius below its flange (bbox) %.3f -> annulus entry pi(42^2 - r^2) = %.2f cm2" % (so.xmax, math.pi * (42 ** 2 - so.xmax ** 2) / 100))
    # hub annulus at z = -3, 0.5, 1.5, 2.5 (net of ribs, register, sleeve skirt)
    for z in (-3.0, 0.5, 1.2, 2.5, 3.3):
        shell = ring(P["well_r"][0] - 0.5, 42.0, z - 0.01, z + 0.01)
        solid = sum(common_volume(shell, s) for s in (hub, slv, pn["M-C01"].shape if "M-C01" in pn else hub.translate(V(0, 0, 500))))
        out("annulus r %.2f-42.0 at z %.1f: free %.2f cm2 (hub, sleeve, cartridge cap removed)" % (P["well_r"][0] - 0.5, z, (shell.Volume() - solid) / 0.02 / 100))


def strength():
    E = []
    # lifting shock: 45 N on three feet; sideways 50 N at the head top z 54.6
    z_seat = J["lug_z"][0]
    M50 = 50.0 * (54.6 - z_seat)
    r_seat, r_stop = 56.55, J["boss"][0]
    F_side = M50 / (r_seat + 0.5 * r_stop) + 25.7 / 3.0
    out("loads: lifting 45 N on three feet = 15 N each; sideways 50 N at z 54.6: moment %.0f N mm about the seat plane; worst single foot %.1f N "
        "(moment over the lever foot to the line of the two far down stops %.1f mm, plus the preload share 8.6 N)" % (M50, F_side, r_seat + 0.5 * r_stop))
    for a, h in HALF.items():
        # lug section just outside the root fillet, and at the root
        A55 = slice_area(hub.intersect(sector(54.0, 59.0, 4.0, 9.0, a, 2 * h + 4)), 55.0, 55.05, 4.0, 9.0) / 0.05
        A54 = slice_area(hub.intersect(sector(54.0, 59.0, 4.0, 9.0, a, 2 * h + 4)), 54.01, 54.06, 4.0, 9.0) / 0.05
        t = 3.0
        b = A55 / t
        for F, case in ((15.0, "lift shock"), (F_side, "50 N side")):
            s_l = 6 * F * (r_seat - 54.0) / (b * t * t)
            out("block %3.0f lug: section at r 55.0 %.1f mm2 (b %.1f x t 3.0), at the root r 54.0 %.1f mm2; %s %.1f N: bending %.2f MPa (Al limit 215)" % (a, A55, b, A54, case, F, s_l))
        # post section at z 4.5
        Ap = slice_area(hub.intersect(sector(51.0, 54.0, 4.0, 5.0, a, 2 * h + 2)), 51.0, 54.0, 4.5, 4.55) / 0.05
        bp = Ap / 2.4
        s_p = F_side / Ap + 6 * F_side * (r_seat - 52.8) / (bp * 2.4 ** 2)
        out("           post section z 4.5: %.1f mm2 (b %.1f x 2.4): 50 N side %.1f N -> %.1f MPa" % (Ap, bp, F_side, s_p))
        # foot root at the skirt: slice at r 59.9 within the foot's arc
        fa0, fa1 = a - h - 1.0, a + h
        foot = drum.intersect(sector(54.0, 60.0, 2.2, 5.31, 0.5 * (fa0 + fa1), fa1 - fa0))
        Af = slice_area(foot, 59.88, 59.93, 2.2, 5.31) / 0.05
        tf = 3.0
        bf = Af / tf
        for F, case in ((15.0, "lift shock"), (F_side, "50 N side")):
            M = F * (59.9 - r_seat)
            s_f = 6 * M / (bf * tf * tf)
            out("           foot root r 59.9: %.1f mm2 (b %.1f x 3.0); %s %.1f N: bending %.2f MPa, x1.5 root %.2f MPa (nylon shock limit 12)" % (Af, bf, case, F, s_f, 1.5 * s_f))
        # skirt wall above the foot, horizontal section z 6.5 over the foot's arc
        Aw = slice_area(drum.intersect(sector(58.0, 62.0, 6.0, 7.0, 0.5 * (fa0 + fa1), fa1 - fa0)), 58.0, 62.0, 6.5, 6.55) / 0.05
        tw = 2.5
        bw = Aw / tw
        for F, case, lim in ((15.0 * 25.7 / 45.0 * 0 + 8.6, "preload (long)", 3.0), (15.0, "lift shock", 12.0), (F_side, "50 N side", 12.0)):
            s_w = F / Aw + 6 * F * (60.25 - r_seat) / (bw * tw * tw)
            out("           skirt wall z 6.5 over the foot: %.1f mm2 (b %.1f x 2.5); %s %.1f N: %.2f MPa (limit %.0f)" % (Aw, bw, case, F, s_w, lim))
        # stop block contact: drum turned 0.05 deg further clockwise
        c = common_volume(drum.rotate(O, Z, -0.05).intersect(sector(53, 60.5, 4, 9.5, a + h, 6)), hub.intersect(sector(53, 60.5, 4, 9.5, a + h, 6)))
        # displacement at r 56.5: 0.05 deg -> 0.0493 mm
        Ac = c / (math.radians(0.05) * 56.5)
        F5 = 5000.0 / 56.5
        out("           stop block contact area %.1f mm2 (overlap %.3f mm3 at 0.05 deg); 5 N m: one block alone %.1f N -> %.1f MPa; three sharing %.1f MPa (limit 12)" % (
            Ac, c, F5, F5 / max(Ac, 1e-6), F5 / 3 / max(Ac, 1e-6)))
        # stop block attachment to the thick wall (shear at r 58.95, z 5.3-8.7 within the block's arc)
        As = slice_area(drum.intersect(sector(57.0, 60.0, 5.2, 8.8, a + h + 4.0, 8.0)), 58.9, 58.95, 5.2, 8.8) / 0.05
        out("           stop block to thick wall, shear section r 58.9: %.1f mm2 -> 5 N m one block %.2f MPa (shear limit 7)" % (As, F5 / max(As, 1e-6)))
        RES["stop_A_%d" % a] = Ac
    # plunger thread length in the nylon
    bodies = RJ.plunger_bodies()
    L = bodies.Solids()[0].intersect(drum).BoundingBox()
    out("plunger body inside the drum (thread engagement in nylon): z %.2f to %.2f = %.2f mm" % (L.zmin, L.zmax, L.zmax - L.zmin))
    A_th = math.pi * 3.5 * (L.zmax - L.zmin) * 0.5
    out("  knock 110 N on one down stop: thread shear %.2f MPa on pi x 3.5 x L x 0.5 = %.1f mm2 (limit 7 shear)" % (110.0 / A_th, A_th))
    bw_ = [iv for iv in RJ.probe_r(drum, 7.0, 90.0, 40, 52)]
    out("  plunger boss at z 7.0 (key block): r intervals %s -> nylon outside an M4 thread (r 2.0): %s" % (
        bw_, ["%.2f" % (iv[1] - J["boss"][0] - 2.0) for iv in bw_ if iv[1] > J["boss"][0]]))


def inserts():
    import cadquery as cq_
    # column inserts: slice M-T01 at z 19.5 (inside the insert zone 17.0-21.3) and at 20.8
    for z in (17.5, 19.5, 21.0):
        sl = top.intersect(box(-70, 70, -70, 70, z - 0.005, z + 0.005))
        for ang in J["col"]["angles"]:
            x, y = polar_xy(J["col"]["r"], ang)
            hole = cylinder(2.0, z - 0.1, z + 0.1, x, y)
            # nylon around: distance from the hole surface to the nearest outside of the column = probe radially
            ring_ = sl.intersect(cylinder(6.0, z - 0.1, z + 0.1, x, y))
            # wall = (outer radius of the solid around the hole) - 2.0, by probing 24 directions from the hole axis
            ws = []
            for k in range(0, 360, 15):
                pin = box(0, 6.0, -0.01, 0.01, z - 0.004, z + 0.004).rotate(O, Z, float(k)).translate(V(x, y, 0))
                xs = ring_.intersect(pin)
                segs = []
                for s in xs.Solids():
                    pts = [v.toTuple() for v in s.Vertices()]
                    ds = [math.hypot(p[0] - x, p[1] - y) for p in pts]
                    segs.append((min(ds), max(ds)))
                segs = [sg for sg in segs if sg[0] < 2.2]
                if segs:
                    ws.append(min(sg[1] for sg in segs) - min(sg[0] for sg in segs))
                else:
                    ws.append(0.0)
            out("column insert at %3.0f deg, z %.1f: nylon round the dia 4.0 hole: min %.2f max %.2f (rule: boss dia 7.0 -> 1.5)" % (ang, z, min(ws), max(ws)))
    # collar inserts: (+-16, +-26.5), hole from z 37 down 5.0
    for (sx, sy) in ((1, 1), (-1, 1), (1, -1), (-1, -1)):
        x, y = 16.0 * sx, 26.5 * sy
        for z in (35.0, 33.0):
            sl = top.intersect(box(-70, 70, -70, 70, z - 0.005, z + 0.005))
            ws = []
            for k in range(0, 360, 10):
                pin = box(0, 8.0, -0.01, 0.01, z - 0.004, z + 0.004).rotate(O, Z, float(k)).translate(V(x, y, 0))
                xs = sl.intersect(pin)
                segs = []
                for s in xs.Solids():
                    pts = [v.toTuple() for v in s.Vertices()]
                    ds = [math.hypot(p[0] - x, p[1] - y) for p in pts]
                    segs.append((min(ds), max(ds)))
                segs = sorted(sg for sg in segs if sg[0] < 2.2)
                ws.append((segs[0][1] - segs[0][0]) if segs else 0.0)
            out("collar insert at (%+.0f, %+.1f), z %.1f: nylon round the dia 4.0 hole: min %.2f max %.2f (definition: 2.24 to the edge, 2.96 to the bore)" % (x, y, z, min(ws), max(ws)))
        pz = RJ.probe_z(top, math.hypot(x, y), math.degrees(math.atan2(y, x)), 20.0, 40.0)
        out("   along its axis: M-T01 z intervals %s (hole bottom z 32.0 expected, 1.2 of nylon under it)" % ["%.2f-%.2f" % iv for iv in pz])
    # column holes along the axis
    for ang in J["col"]["angles"]:
        pz = RJ.probe_z(top, J["col"]["r"], ang, 10.0, 40.0)
        out("column at %3.0f deg along its axis: M-T01 z intervals %s" % (ang, ["%.2f-%.2f" % iv for iv in pz]))


def skin():
    for r in (27.0, 28.5, 30.0, 31.5, 33.0, 34.5, 35.9, 37.0, 38.5, 40.0, 42.0):
        ivs = RJ.probe_z(top, r, 0.0, 15.0, 40.0)
        ivs2 = RJ.probe_z(top, r, 90.0, 15.0, 40.0)
        out("drum top at r %.1f: z intervals (0 deg) %s; (90 deg) %s" % (r, ["%.2f-%.2f" % iv for iv in ivs], ["%.2f-%.2f" % iv for iv in ivs2]))
    # torus faces (fillets) of M-T01 with their radii, near the neck foot
    from OCP.GeomAbs import GeomAbs_Torus
    seen = set()
    for f in top.Faces():
        s = BRepAdaptor_Surface(f.wrapped, True)
        if s.GetType() == GeomAbs_Torus:
            t = s.Torus()
            key = (round(t.MajorRadius(), 2), round(t.MinorRadius(), 2), round(t.Location().Z(), 2))
            if key not in seen and t.MajorRadius() < 45:
                seen.add(key)
    out("M-T01 torus faces (major R, minor r, z of centre), inside r 45: %s" % sorted(seen))
    # neck outer radius at several heights
    for z in (27.0, 29.0, 31.0, 34.0):
        ivs = RJ.probe_r(top, z, 0.0, 0, 70)
        out("drum top at z %.1f along 0 deg: r intervals %s" % (z, ["%.2f-%.2f" % iv for iv in ivs]))
    # fan wheel back plate gap
    if "M-FW02" in pn:
        out("drum top to fan wheel least distance %.3f" % min_distance(pn["M-FW02"].shape, top))


def strip_model():
    """Independent estimate of the skin's root stress at the neck foot under 50 N at the head's top (radial strips, see joint_check.md)."""
    a = RES.get("neck_r", 28.0)
    t = RES.get("skin_t", 1.8)
    for L in (15.0, 23.0, 33.0):
        rat = (12 * a * a / L ** 3 + 6 * a / L ** 2) / (6 * a / L ** 2 + 4 / L)
        for z_root in (26.0, 27.0):
            M = 50.0 * (54.6 - z_root)
            m0 = M / (math.pi * a) / (1 + rat)
            s = 6 * m0 / t ** 2
            out("strip model: neck r %.1f, strip length %.0f (support r %.0f), skin %.2f, root z %.0f: moment %.0f N mm, bending share %.2f, line moment %.2f N mm/mm, stress %.1f MPa" % (
                a, L, a + L, t, z_root, M, 1 / (1 + rat), m0, s))


def readback():
    import glob
    f = glob.glob(os.path.join(CAD, "out", "r4_wip", "P1_M-T01_drum-top_r4wip.step"))
    if not f:
        out("no read-back file")
        return
    rb = cq.importers.importStep(f[0]).val()
    d1 = top.cut(rb)
    d2 = rb.cut(top)
    v1 = sum(s.Volume() for s in d1.Solids())
    v2 = sum(s.Volume() for s in d2.Solids())
    out("M-T01 model %.2f mm3, read back %.2f mm3; model minus read-back %.3f mm3, read-back minus model %.3f mm3" % (top.Volume(), rb.Volume(), v1, v2))
    for s in sorted(d1.Solids(), key=lambda s: -s.Volume())[:5]:
        b = s.BoundingBox()
        out("   piece %.3f mm3 at x %.1f..%.1f y %.1f..%.1f z %.2f..%.2f" % (s.Volume(), b.xmin, b.xmax, b.ymin, b.ymax, b.zmin, b.zmax))
    for s in sorted(d2.Solids(), key=lambda s: -s.Volume())[:5]:
        b = s.BoundingBox()
        out("   extra %.3f mm3 at x %.1f..%.1f y %.1f..%.1f z %.2f..%.2f" % (s.Volume(), b.xmin, b.xmax, b.ymin, b.ymax, b.zmin, b.zmax))
    out("read-back: %d solids, valid %s, faces %d (model %d)" % (len(rb.Solids()), rb.isValid(), len(rb.Faces()), len(top.Faces())))


sect("masses and validity", masses)
sect("fits at the three blocks, pilot, capture, chimney", fits)
sect("flow sections on the solids", flow)
sect("strength sections", strength)
sect("insert walls", inserts)
sect("drum-top skin and neck foot", skin)
sect("strip model of the skin", strip_model)
sect("STEP read-back of M-T01", readback)
sect("wall thickness (ray method)", walls)
json.dump({k: (v if not isinstance(v, tuple) else list(v)) for k, v in RES.items()}, open(os.path.join(OUT, "vj_measure.json"), "w"), indent=1)
out("done")
open(os.path.join(OUT, "vj_measure.txt"), "w").write("\n".join(LINES) + "\n")
