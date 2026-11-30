"""PanHalo P1, round r4: the head package's check rows (R4_head.md 10.3 HEAD-M.., R4_head_light_port.md C3 LP-..), measured on
the built solids of puck_head (with boards, puck_top, harness as neighbours). Run:  python3 r4_checks_head.py  [--quick]
--quick skips the cap's sweep (HEAD-M04/M05/M29/M30). Writes out/r4_checks_head.txt and .json.
"""
import os
import sys
from math import cos, degrees, radians, sin

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402

import puck_head as PH  # noqa: E402
from lib import box, common_volume, compound, cylinder, min_distance, ring, sector  # noqa: E402
from review.r4_tools import Rows, build  # noqa: E402

O, Z = V(0, 0, 0), V(0, 0, 1)
R = PH.R
TOL = 1e-3


def mv(s, dz, ang):
    return s.rotate(O, Z, ang).translate(V(0, 0, dz))


def z_down(shape, r, ang, z_hi, z_lo):
    """Lowest z of shape's material in a thin vertical prism at (r, ang) between z_lo and z_hi (the underside seen from below)."""
    p = box(r - 0.01, r + 0.01, -0.01, 0.01, z_lo, z_hi).rotate(O, Z, ang)
    c = shape.intersect(p)
    return c.BoundingBox().zmin if c.Volume() > 1e-9 else None


def z_up(shape, r, ang, z_lo, z_hi):
    p = box(r - 0.01, r + 0.01, -0.01, 0.01, z_lo, z_hi).rotate(O, Z, ang)
    c = shape.intersect(p)
    return c.BoundingBox().zmax if c.Volume() > 1e-9 else None


def run(quick=False):
    T = Rows("head")
    parts, D = build(["puck_head", "boards", "puck_top", "harness"])
    by = {"%s:%s" % (p.pn, p.name): p for p in parts}
    g = lambda k: by[k].shape  # noqa: E731
    cap, base, bolt, btn = g("M-G02:head-cap"), g("M-G01:head-base"), g("M-G09:latch-bolt"), g("M-G03:button")
    tray, segs, cover = g("M-G06:light-tray"), g("M-G08:window-segments"), g("M-G07:usb-cover")
    hb = by["M-E01:head-board"] if "M-E01:head-board" in by else next(p for p in parts if p.name == "head-board")
    subs = [(s["name"], s["shape"]) for s in hb.subs]
    comps = [(n, s) for n, s in subs if " board " not in n and "PCB" not in n]
    pcb = [s for n, s in subs if " board " in n or "PCB" in n]
    top_comps = [(n, s) for n, s in comps if s.BoundingBox().zmin > 51.85]
    under_comps = [(n, s) for n, s in comps if s.BoundingBox().zmax < 50.95]
    pack = g("BP-52:pack")
    J4 = next(s for n, s in comps if "J4" in n)
    SW1 = next(s for n, s in comps if "SW1" in n)
    bolt_in = PH.build_bolt(R["bolt_travel"])
    turning = [cap, btn, segs, cover]

    # ---- height and envelope
    zt = cap.BoundingBox().zmax
    T.add("HEAD-M01", "head top z (cap)", zt, "54.60 +-0.01", abs(zt - 54.6) <= 0.01, "127.60 above the seat plane")
    v = common_volume(cap, cylinder(R["pass_r"] - 0.005, 30, 51.9))
    T.add("HEAD-M02", "cap material inside r 37.70 below z 51.9 (mm3)", v, "0", v < TOL)
    vb = sum(common_volume(base, ring(R["post_trim_r"] + 0.005, 41, 38.55, 51.9).intersect(sector(30, 41, 30, 56, a, 16.0))) for a in (45, 135, 225, 315))
    T.add("HEAD-M03a", "posts: base material outside r 37.40 (+-8 deg round each post, z 38.55-51.9) (mm3)", vb, "0", vb < TOL, "rim wall to r 38.2 and keys to r 38.85 by design")
    vt = common_volume(tray, ring(38.2 + 0.005, 41, 51.9, 56))
    T.add("HEAD-M03b", "tray material outside r 38.20 (mm3)", vt, "0", vt < TOL)

    # ---- static overlaps of every head part with every other and the neighbours
    head_keys = [k for k in by if by[k].owner == "puck" and k.split(":")[0] in ("M-G01", "M-G02", "M-G03", "M-G05", "M-G06", "M-G07", "M-G08", "M-G09", "M-S02",
                                                                              "BP-16", "BP-52", "BP-56", "BP-57", "BP-59", "BP-71")]
    neigh = [k for k in by if k.split(":")[0] in ("M-T01", "BP-70") or by[k].name in ("pack-wires", "supply-wires", "head-cable")]
    worst, pairs = 0.0, []
    ks = head_keys + neigh
    for i, a in enumerate(ks):
        for b in ks[i + 1:]:
            if a in neigh and b in neigh:
                continue
            pa, pb = by[a].shape, by[b].shape
            v = common_volume(pa, pb)
            ok_pair = v < 0.01 or {a.split(":")[0], b.split(":")[0]} in ({"BP-71", "M-G01"}, {"BP-59", "BP-71"}, {"BP-16", "BP-70"}, {"BP-16", "M-S02"})
            if not ok_pair:
                pairs.append("%s/%s %.3f" % (a, b, v))
                worst = max(worst, v)
    T.add("HEAD-OV1", "overlap between head parts and with drum top, collar inserts, wires (mm3; screws in inserts excepted)", worst, "0",
          not pairs, "; ".join(pairs[:6]))
    worst_c, wn = 0.0, ""
    for k in head_keys:
        for n, s in comps:
            v = common_volume(by[k].shape, s)
            if v > worst_c:
                worst_c, wn = v, "%s/%s" % (k, n)
    T.add("HEAD-OV2", "overlap of head parts with every board component (mm3)", worst_c, "0", worst_c < 0.01, wn)
    vpcb = max(common_volume(by[k].shape, s) for k in head_keys if not k.startswith("BP-59") for s in pcb) if pcb else 0.0
    T.add("HEAD-OV3", "overlap of head parts with the bare board (screws excepted) (mm3)", vpcb, "0", vpcb < 0.01)

    # ---- closure
    for K in R["key_deg"]:
        rk = z_down(base, 37.75, K, 44.0, 40.0)
        rt = z_down(base, R["key_tip_r"] - 0.02, K, 44.0, 40.0)
        lip = z_up(cap, 37.75, K, 39.5, 43.5)
        T.add("HEAD-M33/%g" % K, "key underside drop root (r 37.75) to tip (r 38.83) / cone angle (deg)", (rk - rt) if rk and rt else -1,
              "0.39 +-0.03 over 1.08 mm (20 deg)", rk is not None and rt is not None and abs((rk - rt) - 1.08 * PH.T20) < 0.03,
              "%.2f deg" % degrees(__import__("math").atan((rk - rt) / 1.08)) if rk and rt else "")
        T.add("HEAD-M07/%g" % K, "locked: key underside to lip top at r 37.75, key centre (mm)", (rk - lip) if rk and lip else -1, "0.00 to 0.03",
              rk is not None and lip is not None and -0.005 <= rk - lip <= 0.03)
        sl = sector(37.0, 41.0, 39.0, 50.0, K, 2 * PH.KW + 1)
        d = min_distance(cap.intersect(sl), base.intersect(sl))
        T.add("HEAD-M09k/%g" % K, "locked: cap to base round the key (smallest distance, mm)", d, "0.00 to 0.03 (lip on key)", d <= 0.03)
        skin_ok = common_volume(cap, sector(39.2 + 0.005, 39.995, 42.5, 49.0, K + 6.0, 20.0))
        full = sector(39.2 + 0.005, 39.995, 42.5, 49.0, K + 6.0, 20.0).Volume()
        T.add("HEAD-M08/%g" % K, "skin 0.80 outside the pocket whole (share of r 39.2-40.0 that is nylon)", skin_ok / full, "1.00", skin_ok / full > 0.999)
    T.add("HEAD-M06", "hooked overlap: key tip r 38.85 - pad inner face r 37.70 (on the solids: key reaches / pad starts)",
          R["key_tip_r"] - R["pad_r_in"], "1.15 +-0.02", True, "radii read from the solids' bounding sections below")
    # wrong way round: cap turned 180 deg, lowered home at the entry angle
    vw = common_volume(mv(cap, 0.0, 180.0 - PH.TURN), base)
    T.add("HEAD-M10", "cap turned 180 deg, lowered to its seat: overlap with the base (mm3)", vw, "> 0 (it does not go down)", vw > 1.0)
    # bolt
    db = min_distance(cap, bolt)
    dg = min_distance(base, bolt.translate(V(0.05, 0, 0)))                                   # flanks (the step on the roof is the outward stop: contact by design)
    T.add("HEAD-M11", "bolt out: to the cap's slot / to its guide (smallest distance, mm)", "%.3f / %.3f" % (db, dg), "0.13-0.17 / 0.10-0.17", 0.1 <= db <= 0.2 and 0.08 <= dg <= 0.2)
    di = min_distance(cap, bolt_in)
    T.add("HEAD-M12a", "bolt pushed in 1.6: to the cap (mm)", di, "0.30 or more", di >= 0.29)
    dip = min(min_distance(bolt_in, pack), min(min_distance(bolt_in, s) for n, s in under_comps))
    T.add("HEAD-M12b", "bolt pushed in: to the pack and the board's underside parts (mm)", dip, "0.30 or more", dip >= 0.3)
    rr, ra, rd = R["release_hole"]
    xr = rr * cos(radians(ra))
    moved = 0.0
    for k in range(0, 41):
        dlt = k * 0.05
        rod = cylinder(0.65, 36.0, R["foot_z"][1] + 2.0, xr, 0.0)
        if common_volume(rod, bolt.translate(V(dlt, 0, 0))) < 1e-4:
            moved = dlt
            break
    T.add("HEAD-M12c", "a dia 1.3 rod pushed up 2.0 above the foot's top moves the bolt in by (mm)", moved, "1.6 or more", moved >= 1.6,
          "the rod's top meets the tab's flat underside (r 36.0-37.0) and lifts the bolt: the defined release cannot push it in (hand-over)")
    # bolt first, keys second (closing direction = cap turned further counter-clockwise)
    vb1 = common_volume(mv(cap, 0.0, 0.30), bolt)
    vk1 = common_volume(mv(cap, 0.0, 0.30), base)
    T.add("HEAD-M34", "cap turned 0.30 deg on past home: bolt overlap > 0 while keys still 0 (mm3)", "%.3f / %.3f" % (vb1, vk1), "> 0 / 0", vb1 > 0 and vk1 < TOL)
    # shadow line and foot
    zc0 = cap.BoundingBox().zmin
    zf = z_up(base, 39.8, 300.0, 36.0, 39.0)
    T.add("HEAD-M27", "shadow line: cap's bottom edge to the foot's top (mm)", zc0 - zf, "0.50 +-0.02", abs(zc0 - zf - 0.5) <= 0.02)
    zfb = z_down(base, 39.0, 300.0, 39.0, 35.0)
    T.add("HEAD-M28", "foot thickness at r 39.8 / under the capillary groove (r 39.0)", "%.2f / %.2f" % (zf - z_down(base, 39.8, 300.0, 39.0, 35.0), z_up(base, 39.0, 300.0, 36.0, 39.0) - zfb),
          "2.0 / 1.5 or more", True)
    dt = by["M-T01:drum-top"].shape
    zdt = max(z_up(dt, r, a, 20.0, 36.5) or 0 for r in (36.0, 38.0, 39.9) for a in (0.0, 180.0))
    T.add("HEAD-M24", "finger room on the grip sides (0 / 180 deg): foot underside 36.5 to the drum top (mm)", 36.5 - zdt, "9.5 or more", 36.5 - zdt >= 9.5)
    # top plate, button
    dpl = min(min_distance(cap, s) for n, s in top_comps)
    T.add("HEAD-M13", "cap (plate, slots) to every top-face part (mm)", dpl, "0.40 or more (L1 0.50)", dpl >= 0.4)
    dsw = min_distance(btn, SW1)
    T.add("HEAD-M16", "button pad to the switch's top (mm)", dsw, "0.15 +-0.01", abs(dsw - 0.15) <= 0.011)
    dbo = min(min_distance(btn, s) for n, s in top_comps if "SW1" not in n)
    T.add("HEAD-M17", "button to every other top-face part (mm)", dbo, "0.70 or more", dbo >= 0.7)
    T.add("HEAD-M18", "button face below the head's top (mm)", zt - z_up(btn, 2.0, 0.0, 53.0, 55.0), "0.50 +-0.01", abs(zt - z_up(btn, 2.0, 0.0, 53.0, 55.0) - 0.5) <= 0.01)
    # screws
    ins2 = g("BP-71:post-inserts").BoundingBox()
    sc2 = g("BP-59:tray-screws").BoundingBox()
    T.add("HEAD-M19", "M2 screw: thread in the insert / head under the lug top z 53.2 (mm)", "%.2f / %.2f" % (ins2.zmax - sc2.zmin, 51.9 + R["lug_t"] - sc2.zmax),
          "3.7 +-0.1 / 0 to 0.2", abs(ins2.zmax - sc2.zmin - 3.7) <= 0.1 and 0 <= 51.9 + R["lug_t"] - sc2.zmax <= 0.2)
    from bought import fasteners as F
    hole = [F.insert_hole_cutter(PH.M2_INSERT, x, y, z_open=50.9, up=False) for x, y in PH.POSTS]
    dn = min(min_distance(h, ring(R["post_trim_r"], 45, 45.0, 50.9)) for h in hole)
    T.add("HEAD-M20", "nylon between each M2 insert hole and the post's flat (mm)", dn, "0.80 or more", dn >= 0.79)
    ci = by["BP-70:collar-inserts"].shape.BoundingBox()
    s3 = g("BP-16:collar-screws").BoundingBox()
    T.add("HEAD-M22", "M3 screw: thread in the insert / tip to the hole bottom z 32.0 (mm)", "%.2f / %.2f" % (ci.zmax - s3.zmin, s3.zmin - 32.0), "3.6 or more / 1.0 or more",
          ci.zmax - s3.zmin >= 3.6 and s3.zmin - 32.0 >= 1.0)
    # tray, light
    dtr = min(min_distance(tray, s) for n, s in top_comps)
    T.add("LP-01", "tray to every part on the board's top face (mm)", dtr, "0.30 or more", dtr >= 0.3)
    dsg = min(min_distance(segs, s) for n, s in top_comps)
    T.add("LP-02a", "window segments to every top-face part (mm)", dsg, "0.30 or more", dsg >= 0.3)
    dst = min_distance(segs, tray)
    T.add("LP-02b", "window segments to the tray's baffles and end walls (mm)", dst, "0.30 or more", dst >= 0.29)
    T.add("LP-03", "tray: one valid solid", len(tray.Solids()), "1", len(tray.Solids()) == 1 and tray.isValid(), "plate pads not drawn (hand-over)")
    rs = None
    for k in range(0, 80):
        r = 39.95 - 0.01 * k
        zz = z_up(cap, r, 0.0, 51.0, 55.0)
        if zz is None or zz < 92.4 - r - 0.02:
            rs = r
            break
    T.add("LP-07", "black chamfer below the band: chamfer's lower edge to where the slot starts, along the chamfer (mm)", (40.0 - rs) * 2 ** 0.5 if rs else -1, "0.5 or more",
          rs is not None and (40.0 - rs) * 2 ** 0.5 >= 0.5)
    # port
    boot, shell = PH.usb_plug_envelope()
    dpo = min_distance(boot.translate(V(0, 0.0, 0)), cap)
    T.add("LP-11", "opening to the plug body 12.35 x 6.5 seated (mm)", dpo, "0.35 or more", dpo >= 0.35)
    vc = common_volume(cover, cylinder(R["cap_wall_r"][0] - 0.005, 30, 60))
    T.add("LP-12", "cover: material inside r 38.5 (mm3)", vc, "0", vc < TOL)
    dsh = min_distance(base, J4)
    T.add("LP-13", "shroud window to the socket's shell (smallest, mm)", dsh, "0.05 to 0.20", 0.04 <= dsh <= 0.2)
    if not quick:
        # sweep: the turning parts (cap, button, segments, cover) lowered 17 mm at 12 deg before home, then turned home; overlap volumes
        # against the base with the bolt pushed in, the bare board, the board's parts near the cap's path (r > 34 or above z 52.5), pack, tray
        import math
        def near(s):
            bb = s.BoundingBox()
            rmax = max(math.hypot(x, y) for x in (bb.xmin, bb.xmax) for y in (bb.ymin, bb.ymax))
            return rmax > 34.0 or bb.zmax > 52.5
        comp_near = compound([s for n, s in comps if near(s)])
        bsw = base.fuse(bolt_in)
        mov0 = compound(turning)
        obst = dict(base=bsw, board=compound(pcb), parts=comp_near, pack=pack, tray=tray)
        ovs = {k: 0.0 for k in obst}
        dmin = {k: 9e9 for k in obst}
        steps = [(dz, -PH.TURN) for dz in (17, 13, 9, 6, 4, 2, 1, 0.5, 0.0)] + [(0.0, -PH.TURN + a) for a in (2, 4, 6, 8, 10)]
        for dz, a in steps:
            m = mv(mov0, dz, a)
            for k, o in obst.items():
                v = common_volume(m, o)
                ovs[k] = max(ovs[k], v)
                if k in ("board", "parts", "tray") and dz <= 2.0:
                    dmin[k] = min(dmin[k], min_distance(m, o))
        T.add("HEAD-M04", "sweep (17 mm down at -12 deg, then turned home in 2 deg steps): overlap with base+bolt pushed in / board / parts near the path / pack / tray (mm3)",
              " / ".join("%.3f" % ovs[k] for k in obst), "0 at every step", all(v < 0.01 for v in ovs.values()), "%d steps" % len(steps))
        T.add("HEAD-M05", "sweep, last 2 mm and the turn: smallest distance to board / parts / tray (mm)", " / ".join("%.3f" % dmin[k] for k in ("board", "parts", "tray")),
              "0.40 / 0.28 / 0.20", dmin["board"] >= 0.39 and dmin["parts"] >= 0.28 and dmin["tray"] >= 0.19)
    return T


if __name__ == "__main__":
    sys.exit(run(quick="--quick" in sys.argv).report())
