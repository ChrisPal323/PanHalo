"""Geometry audit of the parts that work package "head" (head base, latch bolt, cap, button, light tray, window segments, USB
cover, spreader plate, sponge disc, head fasteners) changed or added in round r4. Read-only: changes no model file. Adapted
from check/cart_geo/cart_geo.py (itself from joint_geo.py), same measuring tools as the r3 audits (review/geom_tools.py).

    cd proto/cad/p1
    python3 ../../docs/r4/check/head_geo/head_geo.py build                          r4 modules of the package and its neighbours
    python3 ../../docs/r4/check/head_geo/head_geo.py build --pkg <r3 copy> --tag r3   the same modules at the r3 hand-off (15ff3c4)
    python3 ../../docs/r4/check/head_geo/head_geo.py changed parts holes fasteners access roundtrip sections pictures

    build      build the modules and keep every part as BREP in $HEAD_GEO_CACHE (default /tmp/head_geo_cache)
    changed    r3 against r4, part by part: symmetric-difference volume (and where it lies), faces, volume
    parts      per changed or new part: valid, bodies, shells, smallest wall / gap by rays (review/geom_tools.analyse_solid, the r3
               method of review/puck_selfcheck.py), knife edges, sliver edges and faces (< 0.05), sharp inside corners
    holes      every hole (concave cylinder r <= 8) of the changed made parts, and which part sits in it (empty = goes nowhere)
    fasteners  the head's screws, washers and inserts against the catalogue bought/fasteners.py: solid, axis, depth, engagement
    access     machined parts: face points no cutter reaches (the method of review/audit_geometry.run_access)
    roundtrip  STEP written and read back: valid, bodies, volume, faces, bounding box
Numbers go to out/*.json next to this file; the report is proto/docs/r4/head_geometry_audit.md.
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
CACHE = os.environ.get("HEAD_GEO_CACHE", "/tmp/head_geo_cache")
os.makedirs(OUT, exist_ok=True)
os.makedirs(CACHE, exist_ok=True)

PACKAGE = ["puck_head", "harness", "boards"]
NEIGHBOURS = ["puck_top", "puck_fan"]
RULE = {"MJF": (1.0, 0.5), "CNC_AL": (0.8, 1.0), "CNC_STEEL": (0.8, 1.0), "CNC_PLASTIC": (1.5, 1.0), "SHEET": (0.5, 1.0),
        "RESIN": (0.45, 0.5), "FDM_TPU": (0.6, 0.5), "FDM": (0.8, 0.5), "FDM_PETG": (0.8, 0.5), "CUT": (0.0, 0.5), "BOUGHT": (0.0, 0.0)}
# replaced at run time by fits.PROCESS where the key exists (see rule()); FDM_PETG, FDM_TPU are not keys of fits.PROCESS:
# home print, 0.4 nozzle, two lines 0.8 (PETG) and the r3 audit's 0.6 for TPU (est.)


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
        ps = list(ps) + list((Dm.get("variants") or {}).values())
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
CHANGED = ["M-G01:head-base", "M-G09:latch-bolt", "M-G02:head-cap", "M-G03:button", "M-G06:light-tray", "M-G08:window-segments",
           "M-G07:usb-cover", "M-G05:spreader-plate", "BP-56:sponge-disc", "BP-57:head-silicone-ring", "M-S02:floor-spacer",
           "BP-57:floor-washers", "M-G07:usb-cover-open"]
LOOSE = {"M-G08:window-segments": 3, "BP-57:head-silicone-ring": 2, "M-S02:floor-spacer": 4, "BP-57:floor-washers": 4}


def rule(proc):
    try:
        import fits
        q = fits.PROCESS[proc]
        w = getattr(q, "min_wall", None) if not isinstance(q, dict) else q.get("min_wall")
        g = getattr(q, "min_gap", None) if not isinstance(q, dict) else q.get("min_gap")
        if w is not None and g is not None:
            return float(w), float(g)
    except Exception:  # noqa
        pass
    return RULE.get(proc, (0.0, 0.0))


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
    rw, rg = rule(r["process"])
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
    want = [x for x in os.environ.get("HG_ONLY", "").split(",") if x]
    path = os.path.join(OUT, "parts.json")
    res = json.load(open(path)) if os.path.exists(path) else {}
    for r in load("r4"):
        if r["module"] not in PACKAGE or key(r) not in CHANGED or (want and key(r) not in want):
            continue
        res[key(r)] = analyse(r, n=5)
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
    placed = [q for q in rows if q["name"] != "usb-cover-open"]       # the open cover is a picture variant
    out = {}
    for r in rows:
        if r["module"] not in PACKAGE or key(r) not in CHANGED or r["pn"].startswith(("BP-",)):
            continue
        if key(r) in os.environ.get("HG_SKIP", "").split(","):
            continue                       # e.g. M-K01: its r3-to-r4 difference is only material gained in the band (stage changed)
        res = []
        for h in G.holes(r["shape"]):
            L = max(h["length"], 0.2)
            o = V(*h["o"]) + V(*h["dir"]) * h["t"][0]
            core = cq.Solid.makeCylinder(0.7 * h["r"], L, o, V(*h["dir"]))
            occ = []
            bb = core.BoundingBox()
            pool = placed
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
def cyl_axes(shape):
    import numpy as np
    from OCP.BRepAdaptor import BRepAdaptor_Surface
    from OCP.GeomAbs import GeomAbs_Cylinder, GeomAbs_Cone
    out = []
    for f in shape.Faces():
        S = BRepAdaptor_Surface(f.wrapped)
        t = S.GetType()
        if t == GeomAbs_Cylinder:
            g, rad, kd = S.Cylinder(), S.Cylinder().Radius(), "cyl"
        elif t == GeomAbs_Cone:
            g, rad, kd = S.Cone(), S.Cone().RefRadius(), "cone"
        else:
            continue
        ax = g.Axis()
        o, d = ax.Location(), ax.Direction()
        bb = f.BoundingBox()
        out.append(dict(o=np.array([o.X(), o.Y(), o.Z()]), d=np.array([d.X(), d.Y(), d.Z()]), r=rad, kind=kd, z=(bb.zmin, bb.zmax)))
    return out


def run_fasteners():
    """Every screw, washer and insert the head draws (BP-16, BP-71, BP-59): the solid against the catalogue's solid built at the
    same place (symmetric-difference volume), the axis against the holes of every part it passes (vertical cylinders or cones
    whose axis lies within 0.5 of the fastener's), the thread's engagement in its insert and how far its tip runs past the
    insert's far end, and the common volume with every other placed part (an overlap other than the knurl's melt-in is a fault)."""
    import numpy as np
    import bought.fasteners as F
    rows = [q for q in load("r4") if q["name"] != "usb-cover-open"]
    by = {key(r): r for r in rows}
    axes = {key(q): cyl_axes(q["shape"]) for q in rows if not q["bought"] or q["pn"].startswith("E-")}

    def common(s, skip):
        c = {}
        sb = s.BoundingBox()
        for q in rows:
            if key(q) in skip:
                continue
            qb = q["shape"].BoundingBox()
            if qb.xmin > sb.xmax or qb.xmax < sb.xmin or qb.ymin > sb.ymax or qb.ymax < sb.ymin or qb.zmin > sb.zmax or qb.zmax < sb.zmin:
                continue
            try:
                v = s.intersect(q["shape"]).Volume()
            except Exception:  # noqa
                continue
            if v > 1e-4:
                c[key(q)] = round(v, 4)
        return c

    def coax(xy, z0, z1):
        res = []
        for k, ax in axes.items():
            best = {}
            for a in ax:
                if abs(abs(a["d"][2]) - 1) > 1e-6 or a["z"][1] < z0 - 0.01 or a["z"][0] > z1 + 0.01:
                    continue
                dd = float(np.linalg.norm(a["o"][:2] - xy))
                if dd > 0.5:
                    continue
                kk = (a["kind"], round(a["r"], 3))
                if kk not in best or dd < best[kk][0]:
                    best[kk] = (dd, a["z"])
            for (kd, rr), (dd, zz) in sorted(best.items()):
                res.append(dict(part=k, kind=kd, d=round(2 * rr, 3), off=round(dd, 4), z=(round(zz[0], 3), round(zz[1], 3))))
        return res

    def centre(s):
        b = s.BoundingBox()
        return np.array([(b.xmin + b.xmax) / 2, (b.ymin + b.ymax) / 2]), b

    def screw_rows(k, pn, inserts_key, skip):
        f = F.get(pn)
        ins = [x for x in by[inserts_key]["shape"].Solids()] if inserts_key in by else []
        out = []
        for s in by[k]["shape"].Solids():
            xy, b = centre(s)
            if b.zlen < 2.0:                                   # a washer
                ref = None
                for wpn in F.WASHERS:
                    i_, o_, t_, *_ = F.WASHERS[wpn]
                    if abs(b.xlen - o_) < 0.01 and abs(b.zlen - t_) < 0.01:
                        ref = F.washer_solid(wpn, xy[0], xy[1], b.zmin)
                        dv = s.cut(ref).Volume() + ref.cut(s).Volume()
                        out.append(dict(kind="washer", pn=wpn, at=rza((xy[0], xy[1], b.zmin)), catalogue_diff_mm3=round(dv, 5), z=(round(b.zmin, 3), round(b.zmax, 3)),
                                        common=common(s, skip)))
                continue
            sh = [a for a in cyl_axes(s) if abs(a["r"] - f.d / 2) < 1e-6]
            tilt = math.degrees(math.acos(min(1.0, abs(sh[0]["d"][2])))) if sh else None
            axy = sh[0]["o"][:2] if sh else xy
            z_face = b.zmax - (f.head_h if f.kind != "flat" else 0.0)
            ref = F.solid(pn, axy[0], axy[1], z_face, up=False)
            dv = s.cut(ref).Volume() + ref.cut(s).Volume()
            tip = b.zmin
            mine = [i for i in ins if np.linalg.norm(centre(i)[0] - axy) < 1.0]
            row = dict(kind="screw", pn=pn, at=rza((axy[0], axy[1], z_face)), tilt_deg=round(tilt, 4) if tilt is not None else None,
                       catalogue_diff_mm3=round(dv, 5), head_top=round(b.zmax, 3), bearing_face=round(z_face, 3), tip=round(tip, 3),
                       coaxial=coax(axy, tip, b.zmax), common=common(s, skip))
            if mine:
                ib = mine[0].BoundingBox()
                row.update(insert_z=(round(ib.zmin, 3), round(ib.zmax, 3)), insert_off=round(float(np.linalg.norm(centre(mine[0])[0] - axy)), 4),
                           engaged=round(min(z_face, ib.zmax) - max(tip, ib.zmin), 3), tip_past_insert_end=round(ib.zmin - tip, 3))
            out.append(row)
        return out

    def insert_rows(k, pn, host, skip):
        fi = F.INSERTS[pn]
        out = []
        for s in by[k]["shape"].Solids():
            xy, b = centre(s)
            ref = F.insert_solid(pn, xy[0], xy[1], b.zmax, up=False)
            dv = s.cut(ref).Volume() + ref.cut(s).Volume()
            hole = [c for c in coax(xy, b.zmin, b.zmax) if c["part"] == host and c["kind"] == "cyl" and abs(c["d"] - fi.hole_d) < 0.01]
            out.append(dict(kind="insert", pn=pn, at=rza((xy[0], xy[1], b.zmax)), catalogue_diff_mm3=round(dv, 5), z=(round(b.zmin, 3), round(b.zmax, 3)),
                            hole=hole[0] if hole else None, spare_depth=round(b.zmin - hole[0]["z"][0], 3) if hole else None,
                            melt_in_mm3=round(s.intersect(by[host]["shape"]).Volume(), 4) if host in by else None, common=common(s, skip | {host})))
        return out

    import puck_head as PH
    out = {}
    out["BP-16:collar-screws"] = dict(title=by["BP-16:collar-screws"]["title"], material=by["BP-16:collar-screws"]["material"],
                                      each=screw_rows("BP-16:collar-screws", PH.M3_SCREW, "BP-70:collar-inserts", {"BP-16:collar-screws"}))
    out["BP-71:post-inserts"] = dict(title=by["BP-71:post-inserts"]["title"], material=by["BP-71:post-inserts"]["material"],
                                     each=insert_rows("BP-71:post-inserts", PH.M2_INSERT, "M-G01:head-base", {"BP-71:post-inserts"}))
    out["BP-59:tray-screws"] = dict(title=by["BP-59:tray-screws"]["title"], material=by["BP-59:tray-screws"]["material"],
                                    each=screw_rows("BP-59:tray-screws", PH.M2_SCREW, "BP-71:post-inserts", {"BP-59:tray-screws"}))
    for k, v in out.items():
        print("== %s  | %s | %s" % (k, v["title"][:110], v["material"]))
        for e in v["each"]:
            print("   ", json.dumps(e, default=float))
    save("fasteners.json", out)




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
    want = [x for x in os.environ.get("HG_ONLY", "").split(",") if x]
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
    want = [x for x in os.environ.get("HG_ONLY", "").split(",") if x]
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
