"""A-pla audit: smallest sections of the air paths, printed solids (fdm/out/brep) against r4 solids (fresh build of the r4 modules).
Line probes: a thin square bar (0.02) along a line is intersected with every part; free intervals between parts are integrated.
Run from proto/cad/p1:  bash -c "ulimit -v 4500000; timeout 1500 python3 fdm/out/audit_pla/air.py [printed|r4]"
"""
import math, os, sys, time
sys.path.insert(0, os.getcwd())
import cadquery as cq

W = 0.02
B = "fdm/out/brep/"


def bar_z(x, y, z0, z1):
    return cq.Solid.makeBox(W, W, z1 - z0).translate(cq.Vector(x - W / 2, y - W / 2, z0))


def bar_r(deg, z, r0, r1):
    b = cq.Solid.makeBox(r1 - r0, W, W).translate(cq.Vector(r0, -W / 2, z - W / 2))
    return b.rotate(cq.Vector(0, 0, 0), cq.Vector(0, 0, 1), deg)


def intervals_z(shapes, x, y, z0, z1):
    out = []
    bar = bar_z(x, y, z0, z1)
    for s in shapes:
        bb = s.BoundingBox()
        if bb.xmin > x + 1 or bb.xmax < x - 1 or bb.ymin > y + 1 or bb.ymax < y - 1:
            continue
        for so in s.intersect(bar).Solids():
            b = so.BoundingBox(); out.append((b.zmin, b.zmax))
    return sorted(out)


def intervals_r(shapes, deg, z, r0, r1):
    out = []
    bar = bar_r(deg, z, r0, r1)
    for s in shapes:
        bb = s.BoundingBox()
        if bb.zmin > z + 1 or bb.zmax < z - 1:
            continue
        for so in s.intersect(bar).Solids():
            b = so.BoundingBox()
            rs = [math.hypot(px, py) for px in (b.xmin, b.xmax) for py in (b.ymin, b.ymax)]
            out.append((min(rs), max(rs)))
    return sorted(out)


def free_between(iv, lo, hi):
    """free length inside (lo, hi) not covered by intervals"""
    cov = 0.0; cur = lo
    for a, b in iv:
        a = max(a, cur); b = min(b, hi)
        if b > a:
            cov += b - a; cur = b
    return (hi - lo) - cov


def gap_z_at(shapes, x, y, zlo, zhi, zmid):
    """vertical free gap that contains zmid: from the top of material below zmid to the bottom of material above"""
    iv = intervals_z(shapes, x, y, zlo, zhi)
    below = [b for a, b in iv if b <= zmid + 1e-6]
    above = [a for a, b in iv if a >= zmid - 1e-6]
    inside = [1 for a, b in iv if a < zmid < b]
    if inside:
        return 0.0
    return (min(above) if above else zhi) - (max(below) if below else zlo)


def load_printed():
    d = {}
    for n in ("M-D01_dome", "M-FW01_lower-drum", "M-F02_pilot-sleeve", "M-F01_inlet-guard", "M-H01_hub", "M-H02_clamp-nut",
              "M-T01_drum-top", "M-T02_hat", "M-FW02_fan-wheel", "M-FW02b_fan-shroud", "M-C01_cartridge-cap", "M-C10_filter-frame",
              "M-C11_top-grid", "M-K01_basket", "M-C02_nozzle-ring"):
        d[n.split("_")[0]] = cq.Shape.importBrep(B + n + ".brep")
    d["GLASS"] = d["M-D01"]
    return d


def load_r4():
    import assembly
    parts, derived, _ = assembly.build(verbose=False, only=["lid_glass", "lid_hub_nut", "puck_drum", "puck_top", "puck_fan", "lid_cartridge", "lid_basket"])
    d = {}
    for p in parts:
        if p.pn in d:
            d[p.pn] = d[p.pn].fuse(p.shape) if False else cq.Compound.makeCompound([d[p.pn], p.shape])
        else:
            d[p.pn] = p.shape
    print("r4 parts:", sorted(d.keys()))
    g = [k for k in d if k.startswith("G0") or "glass" in k.lower()]
    print("glass keys", g)
    return d, parts


def main(which):
    t0 = time.time()
    if which == "printed":
        d = load_printed(); glass = d["M-D01"]
    else:
        d, parts = load_r4()
        glass = None
        for p in parts:
            if "glass" in p.name.lower() and p.pn.startswith("G"):
                pass
        cands = [p for p in parts if "glass" in (p.name + p.pn).lower()]
        print("glass candidates", [(p.pn, p.name) for p in cands])
        glass = cands[0].shape
    get = lambda k: d.get(k)
    # S1 inlet under the skirt at r 61.5 (vertical cylinder), gap glass top to drum foot
    S = [glass, get("M-FW01")]
    S = [s for s in S if s is not None]
    g = [gap_z_at(S, 61.5 * math.cos(math.radians(a)), 61.5 * math.sin(math.radians(a)), -15, 6, -0.5) for a in range(0, 360, 30)]
    print("S1 inlet r 61.5: gap min %.3f max %.3f -> area at the min gap 2 pi r g = %.0f mm2" % (min(g), max(g), 2 * math.pi * 61.5 * min(g)))
    # S2 under the deck at r 43 and 42 (vertical cylinder) between floor (hub/glass) and deck underside
    from lib import ring as _ring
    def crop(L, r0, r1, z0, z1):
        reg = _ring(r0, r1, z0, z1); out = []
        for s in L:
            if s is None: continue
            c = s.intersect(reg)
            if c.Volume() > 1e-6: out.append(c)
        return out
    S = crop((glass, get("M-FW01"), get("M-H01"), get("M-F02"), get("M-F01")), 41.5, 43.5, -10, 14)
    for R in (42.0, 43.0):
        tot = 0.0; mn = 99
        n = 36
        for i in range(n):
            a = math.radians(360.0 * i / n)
            gz = gap_z_at(S, R * math.cos(a), R * math.sin(a), -10, 14, 9.0)
            tot += gz * R * 2 * math.pi / n; mn = min(mn, gz)
        print("S2 under deck r %.1f (gap containing z 9.0): area %.0f mm2, smallest height %.3f" % (R, tot, mn))
        sys.stdout.flush()
    # S3 ring beside the sleeve and S4 hub annulus: plan sections, free radial length between r 36 and 43 that holds r 39.5
    S = crop((glass, get("M-FW01"), get("M-H01"), get("M-F02"), get("M-F01"), get("M-H02"), get("M-C01")), 30, 47, -4, 9)
    for z in (-3.0, 2.0, 4.0, 5.0, 6.0, 7.0, 8.0):
        tot = 0.0; n = 24; lo_r = []; hi_r = []
        for i in range(n):
            deg = 360.0 * i / n + 7.5
            iv = intervals_r(S, deg, z, 30.0, 47.0)
            # free interval containing r 39.5 (or the widest free interval between 35 and 43)
            pts = [30.0]
            frees = []
            cur = 30.0
            for a, b in iv:
                if a > cur:
                    frees.append((cur, a))
                cur = max(cur, b)
            if cur < 47.0:
                frees.append((cur, 47.0))
            fr = [f for f in frees if f[0] < 41.0 and f[1] > 38.0]
            if fr:
                f = max(fr, key=lambda f: f[1] - f[0])
                tot += (f[1] ** 2 - f[0] ** 2) * math.pi / n
                lo_r.append(f[0]); hi_r.append(f[1])
        print("S3/S4 plan z %5.1f: free ring holding r 38-41: %.0f mm2 (r %.2f..%.2f to %.2f..%.2f)" % (
            z, tot, min(lo_r) if lo_r else 0, max(lo_r) if lo_r else 0, min(hi_r) if hi_r else 0, max(hi_r) if hi_r else 0))
        sys.stdout.flush()
    # S5 seam: least distance lower drum to drum top outside r 54, z 14..26
    try:
        from lib import min_distance, ring
        reg = ring(54.0, 66.0, 12.0, 28.0)
        a = get("M-FW01").intersect(reg); b = get("M-T01").intersect(reg)
        print("S5 seam: least distance drum to drum top (r 54-66, z 12-28) %.3f" % min_distance(a, b))
        for deg in (0, 60, 100, 170, 260):
            # radial line at several z: free radial gap
            pass
    except Exception as ex:
        print("S5 failed", ex)
    # S5b seam opening: vertical gap at r 61.0, 61.4 between lower drum and drum top
    S = crop((get("M-FW01"), get("M-T01")), 57, 62, 10, 30)
    for R in (58.0, 60.0, 61.0):
        gg = [gap_z_at(S, R * math.cos(math.radians(a)), R * math.sin(math.radians(a)), 10, 30, 20.5) for a in range(5, 360, 20)]
        print("S5b seam vertical gap at r %.1f (holding z 20.5): min %.3f max %.3f" % (R, min(gg), max(gg)))
    # S6 wheel eye: plan section of shroud at its inner lip; radial free from 0 at z 13.5..15
    for k in ("M-FW02b", "M-FW02"):
        sh = get(k)
        if sh is None:
            continue
        bb = sh.BoundingBox()
        print("S6 %s box z %.2f..%.2f r %.2f" % (k, bb.zmin, bb.zmax, bb.xmax))
    sh = get("M-FW02b") if get("M-FW02b") is not None else get("M-FW02")
    for z in (12.0, 12.5, 13.0, 13.5, 14.0, 14.5):
        iv = intervals_r([sh], 7.0, z, 0.0, 50.0)
        print("S6 shroud/wheel material along r at z %.1f: %s" % (z, [(round(a, 2), round(b, 2)) for a, b in iv][:6]))
    # S7 chimney and grid: plan open area inside r 34 at several z
    S = crop((get("M-C01"), get("M-C10"), get("M-C11")), 0, 34.5, -13, 9)
    for z in (-8.0, 0.0, 3.0, 4.0, 5.0, 8.0):
        tot = 0.0; n = 36
        for i in range(n):
            deg = 360.0 * i / n + 3.0
            iv = intervals_r(S, deg, z, 0.0, 34.0)
            f = 34.0 ** 2 * math.pi / n
            for a, b in iv:
                a = max(a, 0); b = min(b, 34.0)
                if b > a:
                    f -= (b * b - a * a) * math.pi / n
            tot += f
        print("S7 plan z %5.1f: open inside r 34.0: %.0f mm2" % (z, tot))
        sys.stdout.flush()
    print("done %.0f s" % (time.time() - t0))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "printed")
