"""Geometry audit of the parts that work package "cartridge" (replacement filter cartridge, chimney lead-in, basket hook band,
cartridge tools) changed or added in round r4. Read-only: changes no model file. Adapted from check/joint_geo/joint_geo.py.

    cd proto/cad/p1
    python3 ../../docs/r4/check/cart_geo/cart_geo.py build                          r4 parts of the package and its neighbours
    python3 ../../docs/r4/check/cart_geo/cart_geo.py build --pkg <r3 copy> --tag r3   the same modules from the r3 hand-off
    python3 ../../docs/r4/check/cart_geo/cart_geo.py changed parts holes fasteners access text roundtrip sections pictures

    build      build the modules and keep every part as BREP in $CART_GEO_CACHE (default /tmp/cart_geo_cache)
    changed    r3 against r4, part by part: symmetric-difference volume (and where it lies), faces, volume
    parts      per changed or new part: valid, bodies, shells, smallest wall / gap by rays (review/geom_tools.analyse_solid, the r3
               method of review/lid_selfcheck.py), knife edges, sliver edges and faces (< 0.05), sharp inside corners
    holes      every hole (concave cylinder r <= 8) of the changed made parts, and which part sits in it (empty = goes nowhere)
    fasteners  the package's bought parts: is any of them a screw, washer or insert (catalogue bought/fasteners.py)
    access     machined parts: face points no cutter reaches (the method of review/audit_geometry.run_access)
    text       M-C01: the engraved LOCK and its arrow on the slot floor: reading direction, depth, lands
    roundtrip  STEP written and read back: valid, bodies, volume, faces, bounding box
Numbers go to out/*.json next to this file; the report is proto/docs/r4/cart_geometry_audit.md.
"""
import json
import math
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", "..", ".."))
PKG = os.path.join(ROOT, "proto", "cad", "p1")
OUT = os.path.join(HERE, "out")
CACHE = os.environ.get("CART_GEO_CACHE", "/tmp/cart_geo_cache")
os.makedirs(OUT, exist_ok=True)
os.makedirs(CACHE, exist_ok=True)

PACKAGE = ["lid_cartridge", "lid_basket", "lid_tools"]
NEIGHBOURS = ["lid_hub_nut", "lid_glass"]
RULE = {"MJF": (1.0, 0.5), "CNC_AL": (0.8, 1.0), "CNC_STEEL": (0.8, 1.0), "CNC_PLASTIC": (1.5, 1.0), "SHEET": (0.5, 1.0),
        "RESIN": (0.45, 0.5), "FDM_TPU": (0.6, 0.5), "FDM": (0.8, 0.5), "CUT": (0.0, 0.5), "BOUGHT": (0.0, 0.0)}
# fits.PROCESS min_wall, min_gap; FDM is not a key of fits.PROCESS (home print, 0.4 nozzle: 2 lines 0.8, est.); CUT: hand-cut sheet


def rza(p):
    x, y, z = p
    return dict(r=round(math.hypot(x, y), 3), ang=round(math.degrees(math.atan2(y, x)) % 360.0, 2), z=round(z, 3))


def save(name, obj):
    json.dump(obj, open(os.path.join(OUT, name), "w"), indent=1, default=float)


# --------------------------------------------------------------------------------------------------------------- build
def run_build(pkg, tag, modules):
    sys.path.insert(0, pkg)
    os.chdir(pkg)
    import assembly
    idx_path = os.path.join(CACHE, "index.json")
    idx = json.load(open(idx_path)) if os.path.exists(idx_path) else dict(parts=[])
    idx["parts"] = [r for r in idx["parts"] if not (r["tag"] == tag and r["module"] in modules)]
    for m in modules:
        for attempt in range(5):
            try:
                t = time.time()
                ps, D, _ = assembly.build(verbose=False, only=[m])
                break
            except Exception as e:  # noqa  (a neighbour's owner may be mid-edit)
                print("  %s %s: build failed (%s), retry in 60 s" % (tag, m, e), flush=True)
                time.sleep(60)
        else:
            print("  %s %s: NOT BUILT" % (tag, m))
            continue
        Dm = D.get(m) if isinstance(D.get(m), dict) else {}
        frames = Dm.get("part_frame", {})
        ps = list(ps) + list((Dm.get("variants") or {}).values())          # lid_tools: the tools come as variants
        for k, p in enumerate(ps):
            fn = os.path.join(CACHE, "%s_%s_%s_%d.brep" % (tag, p.pn.replace("(", "").replace(")", ""), p.name, k))
            p.shape.exportBrep(fn)
            idx["parts"].append(dict(tag=tag, module=m, pn=p.pn, name=p.name, process=p.process, bought=bool(p.bought), file=fn,
                                     title=p.title, material=p.material, asm_step=getattr(p, "asm_step", ""),
                                     own_frame=("%s:%s" % (p.pn, p.name)) in frames))
        print("  %s %-14s %2d parts %5.1f s" % (tag, m, len(ps), time.time() - t), flush=True)
    json.dump(idx, open(idx_path, "w"), indent=1)


def load(tag=None, pns=None):
    import cadquery as cq
    I = json.load(open(os.path.join(CACHE, "index.json")))
    out = []
    for r in I["parts"]:
        if tag and r["tag"] != tag:
            continue
        if pns and r["pn"] not in pns and "%s:%s" % (r["pn"], r["name"]) not in pns:
            continue
        r = dict(r)
        r["shape"] = cq.Shape.importBrep(r["file"])
        out.append(r)
    return out


def key(r):
    return "%s:%s" % (r["pn"], r["name"])


# --------------------------------------------------------------------------------------------------------------- changed
def run_changed():
    r3 = {key(r): r for r in load("r3")}
    r4 = {key(r): r for r in load("r4") if r["module"] in PACKAGE}
    out = []
    for k in sorted(set(r3) | set(r4)):
        a, b = r3.get(k), r4.get(k)
        row = dict(part=k, module=(b or a)["module"], in_r3=a is not None, in_r4=b is not None)
        if a and b:
            sa, sb = a["shape"], b["shape"]
            where = None
            try:
                lost, gained = sa.cut(sb), sb.cut(sa)
                d = lost.Volume() + gained.Volume()
                where = {}
                for nm, x in (("lost", lost), ("gained", gained)):
                    if x.Volume() > 1e-3:
                        bb = x.BoundingBox()
                        rr = [math.hypot(v.X, v.Y) for v in x.Vertices()] or [0.0]
                        where[nm] = dict(mm3=round(x.Volume(), 3), z=(round(bb.zmin, 2), round(bb.zmax, 2)), r=(round(min(rr), 2), round(max(rr), 2)))
            except Exception as e:  # noqa
                d = "error %s" % e
            row.update(vol_r3=round(sa.Volume(), 3), vol_r4=round(sb.Volume(), 3), faces_r3=len(sa.Faces()), faces_r4=len(sb.Faces()),
                       solids_r3=len(sa.Solids()), solids_r4=len(sb.Solids()), symdiff_mm3=round(d, 4) if isinstance(d, float) else d,
                       title_changed=a["title"] != b["title"], material_changed=a["material"] != b["material"], where=where)
            row["changed"] = (not isinstance(d, float)) or d > 1e-3 or row["faces_r3"] != row["faces_r4"]
        else:
            row["changed"] = True
        out.append(row)
        print("  %-34s %-12s r3 %-5s r4 %-5s %s" % (k, row["module"], row["in_r3"], row["in_r4"],
              ("symdiff %s mm3, faces %d -> %d, vol %.1f -> %.1f, title changed %s %s" % (row["symdiff_mm3"], row["faces_r3"], row["faces_r4"],
               row["vol_r3"], row["vol_r4"], row["title_changed"], row["where"])) if a and b else ("NEW" if b else "DELETED")), flush=True)
    save("changed.json", out)


# --------------------------------------------------------------------------------------------------------------- parts
CHANGED = ["M-C01:cap", "M-K01:basket", "M-C10:cartridge-frame", "M-C11:cartridge-top-grid", "G11:cartridge-lip", "BP-05:pleat-pack",
           "BP-06:carbon-honeycomb", "BP-06:carbon-cloth-discs", "M-X01:disc-guide", "M-X02c:press-holding-comb", "M-X08:lip-template",
           "M-X09:potting-stand"]
LOOSE = {"BP-06:carbon-cloth-discs": 2}


def cluster(items, val):
    g = {}
    for it in items:
        q = it["loc"]
        k = (round(q["r"], 1), round(q["z"], 1))
        if k not in g:
            g[k] = dict(it, n=1, angs=[q["ang"]])
        else:
            g[k]["n"] += 1
            g[k]["angs"].append(q["ang"])
            if it[val] < g[k][val]:
                n, angs = g[k]["n"], g[k]["angs"]
                g[k] = dict(it, n=n, angs=angs)
    for v in g.values():
        v["angs"] = sorted(set(round(x) for x in v["angs"]))[:12]
    return sorted(g.values(), key=lambda x: x[val])


def analyse(r, n=5):
    import geom_tools as G
    t = time.time()
    s = r["shape"]
    rw, rg = RULE.get(r["process"], (0.0, 0.0))
    R = G.analyse_solid(s, n=n)
    walls = sorted((w for w in R["walls"] if w["opp"] < -0.8), key=lambda w: w["t"])
    gaps = sorted(R["gaps"], key=lambda g: g["g"])
    sharp = R["inside_sharp"]
    vert = [x for x in sharp if x["tz"] > 0.9 and x["angle"] > 200.0]
    o = dict(pn=r["pn"], name=r["name"], process=r["process"], valid=bool(s.isValid()), solids=len(s.Solids()),
             shells=[len(x.Shells()) for x in s.Solids()], volume=s.Volume(), faces=R["nfaces"], edges=R["nedges"], rule_wall=rw, rule_gap=rg,
             wall_min=walls[0]["t"] if walls else None, wall_min_loc=rza(walls[0]["at"]) if walls else None,
             walls_low=cluster([dict(t=round(w["t"], 4), loc=rza(w["at"]), type=w["type"]) for w in walls if w["t"] < rw + 0.3], "t")[:25],
             gap_min=gaps[0]["g"] if gaps else None, gap_min_loc=rza(gaps[0]["at"]) if gaps else None,
             gaps_low=cluster([dict(g=round(g["g"], 4), loc=rza(g["at"]), type=g["type"]) for g in gaps if g["g"] < max(rg, 0.5) + 0.5], "g")[:25],
             knife=cluster([dict(angle=round(k["angle"], 2), length=round(k["length"], 4), loc=rza(k["at"]), kind=k["kind"]) for k in R["knife"]], "angle"),
             small_edges=cluster([dict(length=round(e["length"], 5), loc=rza(e["at"])) for e in R["small_edges"]], "length"),
             sliver_faces=cluster([dict(width=round(f["width"], 5), area=round(f["area"], 6), type=f["type"], loc=rza(f["at"])) for f in R["sliver_faces"]], "width"),
             n_knife=len(R["knife"]), n_small_edges=len(R["small_edges"]), n_sliver_faces=len(R["sliver_faces"]),
             inside_sharp=len(sharp), inside_sharp_vertical=len(vert),
             vert=cluster([dict(angle=round(x["angle"], 1), length=round(x["length"], 3), loc=rza(x["at"]), faces=x["faces"]) for x in vert], "length"),
             seconds=round(time.time() - t, 1))
    print("  %-7s %-16s valid %s solids %d shells %s faces %d  wall %s (rule %.2f)  gap %s  knife %d  slivers e%d/f%d  sharp-in %d (vert %d)  %.0f s" % (
        o["pn"], o["name"], o["valid"], o["solids"], sorted(set(o["shells"])), o["faces"], "%.3f" % o["wall_min"] if o["wall_min"] is not None else "-", rw,
        "%.3f" % o["gap_min"] if o["gap_min"] is not None else "-", o["n_knife"], o["n_small_edges"], o["n_sliver_faces"],
        len(sharp), len(vert), o["seconds"]), flush=True)
    return o


def run_parts():
    want = [x for x in os.environ.get("CG_ONLY", "").split(",") if x]
    path = os.path.join(OUT, "parts.json")
    res = json.load(open(path)) if os.path.exists(path) else {}
    for r in load("r4"):
        if r["module"] not in PACKAGE or key(r) not in CHANGED or (want and key(r) not in want):
            continue
        res[key(r)] = analyse(r, n=3 if r["pn"] == "BP-05" else 5)
        res[key(r)]["valid_each"] = [bool(x.isValid()) for x in r["shape"].Solids()]
        res[key(r)]["stated_pieces"] = LOOSE.get(key(r), 1)
        save("parts.json", res)
    save("parts.json", res)




# --------------------------------------------------------------------------------------------------------------- holes
def run_holes():
    import cadquery as cq
    from cadquery import Vector as V
    import geom_tools as G
    rows = load("r4")
    placed = [q for q in rows if q["module"] != "lid_tools"]          # the tools are not placed in the assembly
    out = {}
    for r in rows:
        if r["module"] not in PACKAGE or key(r) not in CHANGED or r["pn"].startswith(("BP-", "G")):
            continue
        if key(r) in os.environ.get("CG_SKIP", "").split(","):
            continue                       # e.g. M-K01: its r3-to-r4 difference is only material gained in the band (stage changed)
        res = []
        for h in G.holes(r["shape"]):
            L = max(h["length"], 0.2)
            o = V(*h["o"]) + V(*h["dir"]) * h["t"][0]
            core = cq.Solid.makeCylinder(0.7 * h["r"], L, o, V(*h["dir"]))
            occ = []
            bb = core.BoundingBox()
            pool = placed if r["module"] != "lid_tools" else []
            for q in pool:
                if q is r:
                    continue
                qb = q["shape"].BoundingBox()
                if qb.xmin > bb.xmax or qb.xmax < bb.xmin or qb.ymin > bb.ymax or qb.ymax < bb.ymin or qb.zmin > bb.zmax or qb.zmax < bb.zmin:
                    continue
                try:
                    v = core.intersect(q["shape"]).Volume()
                except Exception:  # noqa
                    continue
                if v > 0.005:
                    occ.append("%s:%s %.2f" % (q["pn"], q["name"], v))
            res.append(dict(d=round(2 * h["r"], 3), length=round(h["length"], 3), at=rza(h["centre"]), dir=[round(x, 3) for x in h["dir"]],
                            span=round(h["span"], 1), occupants=occ))
        out[key(r)] = res
        groups = {}
        for h in res:
            k = (h["d"], round(h["at"]["r"], 1), round(h["at"]["z"], 1), round(h["length"], 2), bool(h["occupants"]), round(h["span"]))
            groups.setdefault(k, []).append(h)
        print("%s: %d holes" % (key(r), len(res)))
        for k, v in sorted(groups.items()):
            print("   dia %.3f at r %.1f z %.1f, length %.2f, span %d deg: %d x at %s; occupied %s %s" % (
                k[0], k[1], k[2], k[3], k[5], len(v), [h["at"]["ang"] for h in v][:6], k[4], v[0]["occupants"][:3]), flush=True)
    save("holes.json", out)


# --------------------------------------------------------------------------------------------------------------- fasteners
def run_fasteners():
    """The package draws no screw, washer or insert (so the catalogue test has nothing to test): list every bought or cut part
    of the three modules and look for a McMaster number of the catalogue in its title or material, or a catalogue-like solid."""
    import re
    import bought.fasteners as F
    cat = set(F.CATALOG) | set(F.INSERTS) | set(F.WASHERS)
    out = []
    for r in load("r4"):
        if r["module"] not in PACKAGE:
            continue
        txt = (r["title"] or "") + " " + (r["material"] or "")
        mm = sorted(set(re.findall(r"\b9\d{4}A\d{2,3}\b|\b8\d{4}A\d{2,3}\b", txt)))
        word = bool(re.search(r"screw|bolt|insert|washer|nut\b", txt, re.I))
        out.append(dict(part=key(r), module=r["module"], process=r["process"], bought=r["bought"], mcmaster=mm, in_catalogue=[m for m in mm if m in cat],
                        fastener_words=word, solids=len(r["shape"].Solids())))
        if mm or word or r["bought"]:
            print("  %-34s %-13s %-7s bought %-5s McMaster %s words %s" % (key(r), r["module"], r["process"], r["bought"], mm, word))
    save("fasteners.json", dict(catalogue_size=len(cat), parts=out))


# --------------------------------------------------------------------------------------------------------------- access
def run_access():
    import numpy as np
    import geom_tools as G
    out = {}
    for r in load("r4"):
        if r["module"] not in PACKAGE or key(r) not in CHANGED or r["process"] not in ("CNC_AL", "CNC_STEEL", "CNC_PLASTIC"):
            continue
        s = r["shape"]
        ray = G.Rays(s)
        bad = []
        for k, f in enumerate(G.faces_of(s)):
            for P, N, uv in G.face_samples(f, 3, 0.15):
                Q = P + 0.02 * N
                rad = np.array([Q[0], Q[1], 0.0])
                dirs = [(0, 0, 1.0), (0, 0, -1.0), tuple(N)]
                if np.linalg.norm(rad) > 1e-6:
                    dirs += [tuple(rad / np.linalg.norm(rad)), tuple(-rad / np.linalg.norm(rad))]
                if any(not ray.hits(tuple(Q), d, 1e3, 1e-4) for d in dirs):
                    continue
                bad.append(dict(loc=rza(P), n=[round(float(x), 3) for x in N], type=G.surf_type(f)))
        out[key(r)] = bad
        print("  %s: %d face points no cutter reaches" % (key(r), len(bad)))
        for b in bad[:20]:
            print("     ", b)
    save("access.json", out)



# --------------------------------------------------------------------------------------------------------------- text
def run_text():
    """M-C01: the engraved LOCK and its arrow on the slot-floor cone (r 63.4 to 66.9, from the cap's 183 deg, turned with the nut).
    Letter floors: faces facing up, 0.2 or more under the slot floor, in the band. O = the floor with two wires. Reading frame at
    each letter: u = +theta (counter-clockwise seen from above), v = towards the axis (letter tops; params cart_lock_text). The
    letters must follow L, O, C, K along +theta and the L's area centre must lie at -u and -v of its box centre (upright, not
    mirrored); the arrow's head (the largest floor of the arrow) must lie at the largest theta (points the way the text reads)."""
    import numpy as np
    import geom_tools as G
    cap = [r for r in load("r4") if key(r) == "M-C01:cap"][0]["shape"]
    ray = G.Rays(cap)

    def floor_z(r, a):                     # slot floor by a ray from above at the same radius, away from the text
        zs = []
        for da in (60.0, 100.0, 140.0, -60.0, -100.0):
            x, y = r * math.cos(math.radians(a + da)), r * math.sin(math.radians(a + da))
            h = ray.first((x, y, 40.0), (0, 0, -1.0), 200.0, 1e-4)
            if h is not None:
                zs.append(40.0 - h)
        return float(np.median(zs)) if zs else None

    fl = []
    for f in cap.Faces():
        c = f.Center()
        r, a = math.hypot(c.x, c.y), math.degrees(math.atan2(c.y, c.x)) % 360
        if not (62.5 < r < 67.8):
            continue
        try:
            nz = f.normalAt(c).z
        except Exception:  # noqa
            continue
        if nz < 0.95:
            continue
        z0 = floor_z(r, a)
        if z0 is None or c.z > z0 - 0.2:
            continue
        fl.append(dict(face=f, a=a, r=r, z=c.z, depth=z0 - c.z, wires=len(f.Wires()), area=f.Area()))
    # group into the text run: floors within 30 deg of each other
    fl.sort(key=lambda d: d["a"])
    print("  %d engraving floors in r 62.5-67.8: angles %s" % (len(fl), [round(d["a"], 1) for d in fl]))
    out = dict(floors=[dict(a=round(d["a"], 2), r=round(d["r"], 2), z=round(d["z"], 3), depth=round(d["depth"], 3), wires=d["wires"], area=round(d["area"], 3)) for d in fl])

    def frame(a):
        t = np.array([-math.sin(math.radians(a)), math.cos(math.radians(a))])
        v = -np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
        return t, v

    def offs(f, a):
        vs, ts = f.tessellate(0.01)
        V_ = np.array([(q.x, q.y) for q in vs])
        tri = V_[np.array(ts)]
        e1, e2 = tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]
        ar = 0.5 * np.abs(e1[:, 0] * e2[:, 1] - e1[:, 1] * e2[:, 0])
        cen = (tri.mean(1) * ar[:, None]).sum(0) / ar.sum()
        t, v = frame(a)
        U, W = V_ @ t, V_ @ v
        cu, cw = cen @ t, cen @ v
        return cu - 0.5 * (U.min() + U.max()), cw - 0.5 * (W.min() + W.max()), U.max() - U.min(), W.max() - W.min()

    det = []
    for d in fl:
        du, dv, wu, wv = offs(d["face"], d["a"])
        det.append(dict(a=round(d["a"], 2), wires=d["wires"], area=round(d["area"], 3), du=round(float(du), 3), dv=round(float(dv), 3),
                        width_u=round(float(wu), 3), height_v=round(float(wv), 3)))
    out["detail"] = det
    print(json.dumps(det, indent=0))
    save("text.json", out)


def run_engrave():
    """M-C01: the engraving measured at mid-depth only. The ray method of analyse_solid starts rays 8 % of a face's height from
    its edges; on a vertical engraving wall that meets a SLOPED floor (7.8 deg cone) a ray from near the top edge leaves through the
    slope (a false 'wall' of 0.2) and one from near the bottom edge grazes the groove's floor (a false 'gap' of 0.04). Here every
    vertical wall face in the text band and the three lock lines is sampled on a 7 x 7 grid, and only points between 0.10 and 0.20
    under the slot floor (depth 0.30) are kept: groove width (gap across the air) and land (metal to the next groove)."""
    import numpy as np
    import geom_tools as G
    cap = [r for r in load("r4") if key(r) == "M-C01:cap"][0]["shape"]
    ray = G.Rays(cap)

    def top(x, y):
        r, a = math.hypot(x, y), math.atan2(y, x)
        zs = []
        for da in (1.0, 1.6, 2.2, -1.0, -1.6):
            h = ray.first((r * math.cos(a + da), r * math.sin(a + da), 40.0), (0, 0, -1.0), 200.0, 1e-4)
            if h is not None:
                zs.append(40.0 - h)
        return float(np.median(zs))
    gaps, lands = [], []
    for f in G.faces_of(cap):
        for P, N, uv in G.face_samples(f, 7, 0.02):
            r = math.hypot(P[0], P[1])
            if not (62.8 < r < 67.6) or abs(N[2]) > 0.05:
                continue
            d = top(P[0], P[1]) - P[2]
            if not (0.10 <= d <= 0.20):
                continue
            g = ray.first(tuple(P), tuple(N), 5.0)
            if g is not None:
                gaps.append(dict(g=round(g, 4), loc=rza(P)))
            Q = tuple(np.array(P) - 0.002 * np.array(N))
            w = ray.first(Q, tuple(-np.array(N)), 5.0)
            if w is not None:
                lands.append(dict(t=round(w + 0.002, 4), loc=rza(P)))
    gaps.sort(key=lambda x: x["g"])
    lands.sort(key=lambda x: x["t"])
    out = dict(n_gap_rays=len(gaps), n_land_rays=len(lands), groove_min=gaps[:8], land_min=lands[:12])
    print(json.dumps(out, indent=0))
    save("engrave.json", out)


# --------------------------------------------------------------------------------------------------------------- pictures
GREY, DARK, BLUE, ORANGE, GREEN, CREAM = (0.72, 0.72, 0.74, 1), (0.35, 0.35, 0.38, 1), (0.45, 0.6, 0.85, 1), (0.95, 0.6, 0.25, 1), (0.5, 0.8, 0.5, 1), (0.93, 0.90, 0.80, 1)


def clip(shape, at, half):
    """The shape inside a box of +-half (mm) round at = (r, deg, z)."""
    from lib import box
    r, a, z = at
    x, y = r * math.cos(math.radians(a)), r * math.sin(math.radians(a))
    return shape.intersect(box(x - half, x + half, y - half, y + half, z - half, z + half))


PICS = json.load(open(os.path.join(HERE, "pics.json"))) if os.path.exists(os.path.join(HERE, "pics.json")) else []
SECTIONS = json.load(open(os.path.join(HERE, "sections.json"))) if os.path.exists(os.path.join(HERE, "sections.json")) else []
COL = dict(GREY=GREY, DARK=DARK, BLUE=BLUE, ORANGE=ORANGE, GREEN=GREEN, CREAM=CREAM)


def run_pictures():
    from review.r4_tools import picture
    want = [x for x in os.environ.get("CG_ONLY", "").split(",") if x]
    by = {key(r): r for r in load("r4")}
    pd = os.path.join(HERE, "png")
    os.makedirs(pd, exist_ok=True)
    for name, ks, (r, a, z), half, elev, daz, hw, title in PICS:
        if want and name not in want:
            continue
        its = []
        for k, col in ks:
            s = clip(by[k]["shape"], (r, a, z), half) if half else by[k]["shape"]
            if s.Volume() > 1e-6:
                its.append((s, COL[col]))
        x, y = r * math.cos(math.radians(a)), r * math.sin(math.radians(a))
        az = (a + daz) % 360.0
        picture(its, os.path.join(pd, name + ".png"), elev=elev, azim=az, title=title, centre=(x, y, z), half_w=hw, tol=0.005, ang=0.05, below=elev < 0)
        print("  %s" % name, flush=True)


def run_sections():
    import geom_tools as G
    by = {key(r): r for r in load("r4")}
    pd = os.path.join(HERE, "png")
    want = [x for x in os.environ.get("CG_ONLY", "").split(",") if x]
    for name, ks, deg, win, title in SECTIONS:
        if want and name not in want:
            continue
        if isinstance(deg, list):              # [deg, r]: the plane across the radius r at angle deg, seen from outside (x = tangential)
            from cadquery import Vector as V
            a, rp = deg
            tr = lambda s: s.rotate(V(0, 0, 0), V(0, 0, 1), -a).translate(V(-rp, 0, 0)).rotate(V(0, 0, 0), V(0, 0, 1), 90.0)
            G.section_png([(tr(by[k]["shape"]), COL[col], k) for k, col in ks], 0.0, win, os.path.join(pd, name + ".png"), title)
        else:
            G.section_png([(by[k]["shape"], COL[col], k) for k, col in ks], deg, win, os.path.join(pd, name + ".png"), title)
        print("  %s" % name, flush=True)


# --------------------------------------------------------------------------------------------------------------- roundtrip
def run_roundtrip():
    import cadquery as cq
    d = os.path.join(CACHE, "step")
    os.makedirs(d, exist_ok=True)
    out = []
    for r in load("r4"):
        if r["module"] not in PACKAGE:
            continue
        s = r["shape"]
        fn = os.path.join(d, "%s_%s.step" % (r["pn"].replace("(", "").replace(")", ""), r["name"]))
        cq.exporters.export(cq.Workplane("XY").add(s), fn)
        back = cq.importers.importStep(fn).val()
        sol = back.Solids()
        b0, b1 = s.BoundingBox(), back.BoundingBox()
        bbd = max(abs(b0.xmin - b1.xmin), abs(b0.xmax - b1.xmax), abs(b0.ymin - b1.ymin), abs(b0.ymax - b1.ymax), abs(b0.zmin - b1.zmin), abs(b0.zmax - b1.zmax))
        v0, v1 = s.Volume(), sum(x.Volume() for x in sol)
        row = dict(pn=r["pn"], name=r["name"], solids_model=len(s.Solids()), solids_step=len(sol),
                   valid_step=bool(back.isValid() and all(x.isValid() for x in sol)), vol_model=round(v0, 3), vol_step=round(v1, 3),
                   vol_rel=round((v1 - v0) / v0, 7) if v0 else None, faces_model=len(s.Faces()), faces_step=len(back.Faces()), bbox_max_diff=round(bbd, 5))
        out.append(row)
        print("  %-10s %-18s solids %d/%d valid %s vol %.3f -> %.3f (%.5f %%) faces %d -> %d bbox %.5f" % (
            row["pn"], row["name"], row["solids_model"], row["solids_step"], row["valid_step"], v0, v1, 100 * (row["vol_rel"] or 0),
            row["faces_model"], row["faces_step"], bbd), flush=True)
    save("roundtrip.json", out)


if __name__ == "__main__":
    a = sys.argv[1:]
    pkg, tag = PKG, "r4"
    if "--pkg" in a:
        i = a.index("--pkg")
        pkg = os.path.abspath(a[i + 1])
        a = a[:i] + a[i + 2:]
    if "--tag" in a:
        i = a.index("--tag")
        tag = a[i + 1]
        a = a[:i] + a[i + 2:]
    if a and a[0] == "build":
        mods = a[1].split(",") if len(a) > 1 else PACKAGE + (NEIGHBOURS if tag == "r4" else [])
        run_build(pkg, tag, mods)
        sys.exit(0)
    sys.path.insert(0, PKG)
    sys.path.insert(0, os.path.join(PKG, "review"))
    os.chdir(PKG)
    for stage in a:
        t = time.time()
        print("== %s" % stage, flush=True)
        globals()["run_" + stage]()
        print("== %s done in %.0f s" % (stage, time.time() - t), flush=True)
