"""Geometry audit of the parts that work package "joint" (twist-lock, fresh-air inlet, drum columns, collar inserts) changed or
added in round r4. Read-only: changes no model file.

    cd proto/cad/p1
    python3 ../../docs/r4/check/joint_geo/joint_geo.py build                       r4 parts of the package and its neighbours
    python3 ../../docs/r4/check/joint_geo/joint_geo.py build --pkg <r3 copy> --tag r3   the same modules from the r3 hand-off
    python3 ../../docs/r4/check/joint_geo/joint_geo.py changed parts holes fasteners access text roundtrip

    build      build the modules and keep every part as BREP in $JOINT_GEO_CACHE (default /tmp/joint_geo_cache)
    changed    r3 against r4, part by part: symmetric-difference volume, faces, volume (which parts really changed)
    parts      per changed made part: valid, bodies, shells, smallest wall / gap by rays (review/geom_tools.analyse_solid,
               as review/lid_selfcheck.py and puck_selfcheck.py), knife edges, sliver edges and faces (< 0.05), sharp inside
               corners (all; the vertical ones a cutter cannot make), each with (r, angle, z)
    holes      every hole (concave cylinder r <= 8) of the changed made parts, and which part sits in it (empty = goes nowhere)
    fasteners  BP-16 screws, BP-70 inserts: each solid against the catalogue solid (bought/fasteners.py) at its place, its axis
               against its hole, depth, engagement, tip; BP-72 plungers (not in the catalogue) against their holes
    access     machined parts: face points no cutter reaches (the method of review/audit_geometry.run_access)
    text       M-T01: the raised LOCK and its arrow, the index triangle: reading direction, joined to the skin or floating
    roundtrip  STEP written and read back: valid, bodies, volume, faces, bounding box
Numbers go to out/*.json next to this file; the report is proto/docs/r4/joint_geometry_audit.md.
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
CACHE = os.environ.get("JOINT_GEO_CACHE", "/tmp/joint_geo_cache")
os.makedirs(OUT, exist_ok=True)
os.makedirs(CACHE, exist_ok=True)

PACKAGE = ["lid_hub_nut", "puck_drum", "puck_top", "lid_tools"]
NEIGHBOURS = ["lid_glass", "lid_cartridge", "puck_fan", "puck_head"]
RULE = {"MJF": (1.0, 0.5), "CNC_AL": (0.8, 1.0), "CNC_STEEL": (0.8, 1.0), "CNC_PLASTIC": (1.5, 1.0), "SHEET": (0.5, 1.0),
        "RESIN": (0.45, 0.5), "FDM_TPU": (0.6, 0.5), "FDM": (0.8, 0.5)}     # fits.PROCESS min_wall, min_gap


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
            try:
                d = sa.cut(sb).Volume() + sb.cut(sa).Volume()
            except Exception as e:  # noqa
                d = "error %s" % e
            row.update(vol_r3=round(sa.Volume(), 3), vol_r4=round(sb.Volume(), 3), faces_r3=len(sa.Faces()), faces_r4=len(sb.Faces()),
                       solids_r3=len(sa.Solids()), solids_r4=len(sb.Solids()), symdiff_mm3=round(d, 4) if isinstance(d, float) else d,
                       title_changed=a["title"] != b["title"], material_changed=a["material"] != b["material"])
            row["changed"] = (not isinstance(d, float)) or d > 1e-3 or row["faces_r3"] != row["faces_r4"]
        else:
            row["changed"] = True
        out.append(row)
        print("  %-34s %-12s r3 %-5s r4 %-5s %s" % (k, row["module"], row["in_r3"], row["in_r4"],
              ("symdiff %s mm3, faces %d -> %d, vol %.1f -> %.1f, title changed %s" % (row["symdiff_mm3"], row["faces_r3"], row["faces_r4"],
               row["vol_r3"], row["vol_r4"], row["title_changed"])) if a and b else ("NEW" if b else "DELETED")), flush=True)
    save("changed.json", out)


# --------------------------------------------------------------------------------------------------------------- parts
CHANGED_MADE = ["M-H01", "G1", "M-FW01", "M-F02", "M-T01", "M-F04", "M-S01", "M-X06a"]
BOUGHT = ["BP-16:column-screws", "BP-70:column-inserts", "BP-70:collar-inserts", "BP-72:ball-plungers"]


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
    want = [x for x in os.environ.get("JG_ONLY", "").split(",") if x]
    path = os.path.join(OUT, "parts.json")
    res = json.load(open(path)) if os.path.exists(path) else {}
    for r in load("r4"):
        if r["module"] not in PACKAGE or r["pn"] not in CHANGED_MADE or (want and r["pn"] not in want):
            continue
        res[key(r)] = analyse(r)
        save("parts.json", res)
    for r in load("r4"):
        if key(r) in BOUGHT:
            s = r["shape"]
            res[key(r)] = dict(pn=r["pn"], name=r["name"], valid=bool(s.isValid()), solids=len(s.Solids()),
                               valid_each=[bool(x.isValid()) for x in s.Solids()], faces=len(s.Faces()), volume=s.Volume(),
                               title=r["title"], material=r["material"])
            print("  %-7s %-16s %d solids, each valid %s" % (r["pn"], r["name"], len(s.Solids()), all(res[key(r)]["valid_each"])))
    save("parts.json", res)


# --------------------------------------------------------------------------------------------------------------- holes
def run_holes():
    import cadquery as cq
    from cadquery import Vector as V
    import geom_tools as G
    rows = load("r4")
    out = {}
    for r in rows:
        if r["module"] not in PACKAGE or r["pn"] not in CHANGED_MADE or r["pn"] in ("G1", "M-X06a"):
            continue
        res = []
        for h in G.holes(r["shape"]):
            L = max(h["length"], 0.2)
            o = V(*h["o"]) + V(*h["dir"]) * h["t"][0]
            core = cq.Solid.makeCylinder(0.7 * h["r"], L, o, V(*h["dir"]))
            occ = []
            bb = core.BoundingBox()
            for q in rows:
                if q is r or q["module"] in ("lid_tools", "lid_cartridge"):     # tools are not placed in the assembly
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
def cyl_axes(shape, kinds=("cyl",)):
    import numpy as np
    from OCP.BRepAdaptor import BRepAdaptor_Surface
    from OCP.GeomAbs import GeomAbs_Cylinder, GeomAbs_Cone
    out = []
    for f in shape.Faces():
        S = BRepAdaptor_Surface(f.wrapped)
        t = S.GetType()
        if t == GeomAbs_Cylinder and "cyl" in kinds:
            g, rad, kd = S.Cylinder(), S.Cylinder().Radius(), "cyl"
        elif t == GeomAbs_Cone and "cone" in kinds:
            g, rad, kd = S.Cone(), S.Cone().RefRadius(), "cone"
        else:
            continue
        ax = g.Axis()
        o, d = ax.Location(), ax.Direction()
        bb = f.BoundingBox()
        out.append(dict(o=np.array([o.X(), o.Y(), o.Z()]), d=np.array([d.X(), d.Y(), d.Z()]), r=rad, kind=kd, z=(bb.zmin, bb.zmax)))
    return out


def nearest_axis(axes, xy, r, tol=1e-3):
    import numpy as np
    best = None
    for a in axes:
        if abs(a["r"] - r) > tol or abs(abs(a["d"][2]) - 1) > 1e-6:
            continue
        dd = float(np.linalg.norm(a["o"][:2] - xy))
        if best is None or dd < best[0]:
            best = (dd, a)
    return best


def run_fasteners():
    import numpy as np
    import bought.fasteners as F
    rows = load("r4")
    by = {key(r): r for r in rows}
    T01, FW01 = by["M-T01:drum-top"]["shape"], by["M-FW01:lower-drum"]["shape"]
    S01 = by["M-S01:column-sleeve"]["shape"]
    ax_T01, ax_FW01, ax_S01 = cyl_axes(T01), cyl_axes(FW01), cyl_axes(S01)
    others = [q for q in rows]
    out = {}

    def common(s, skip):
        c = {}
        for q in others:
            if key(q) in skip or q["module"] == "lid_tools":          # tools are not placed in the assembly
                continue
            try:
                v = s.intersect(q["shape"]).Volume()
            except Exception:  # noqa
                continue
            if v > 1e-4:
                c[key(q)] = round(v, 3)
        return c

    # BP-16 column screws (91292A112) up through the sleeve into the column insert
    pn = "91292A112"
    f = F.get(pn)
    ins = [s for s in by["BP-70:column-inserts"]["shape"].Solids()]
    res = []
    for s in by["BP-16:column-screws"]["shape"].Solids():
        bb = s.BoundingBox()
        sh = [a for a in cyl_axes(s) if abs(a["r"] - 1.5) < 1e-6][0]
        xy, tilt = sh["o"][:2], math.degrees(math.acos(min(1.0, abs(sh["d"][2]))))
        zf = bb.zmin + f.head_h
        ref = F.solid(pn, xy[0], xy[1], zf, up=True)
        dv = s.cut(ref).Volume() + ref.cut(s).Volume()
        pocket = nearest_axis(ax_FW01, xy, 3.5)
        hole53 = nearest_axis(ax_FW01, xy, 2.65)
        ins_hole = nearest_axis(ax_T01, xy, 2.0)
        ext = nearest_axis(ax_T01, xy, 1.7)
        sl_bore = nearest_axis(ax_S01, xy, 1.6)
        mine = [i for i in ins if np.linalg.norm(np.array([(i.BoundingBox().xmin + i.BoundingBox().xmax) / 2, (i.BoundingBox().ymin + i.BoundingBox().ymax) / 2]) - xy) < 1.0]
        ib = mine[0].BoundingBox() if mine else None
        tip = bb.zmax
        res.append(dict(at=rza((xy[0], xy[1], zf)), tilt_deg=round(tilt, 4), catalogue_diff_mm3=round(dv, 4), head_z=(round(bb.zmin, 3), round(zf, 3)), tip_z=round(tip, 3),
                        off_pocket=round(pocket[0], 4) if pocket else None, pocket_z=[round(z, 3) for z in pocket[1]["z"]] if pocket else None,
                        off_hole53=round(hole53[0], 4) if hole53 else None, off_sleeve_bore=round(sl_bore[0], 4) if sl_bore else None,
                        off_insert_hole=round(ins_hole[0], 4) if ins_hole else None, insert_hole_z=[round(z, 3) for z in ins_hole[1]["z"]] if ins_hole else None,
                        ext_hole_z=[round(z, 3) for z in ext[1]["z"]] if ext else None,
                        insert_z=(round(ib.zmin, 3), round(ib.zmax, 3)) if ib else None,
                        engaged_in_insert=round(min(tip, ib.zmax) - max(zf, ib.zmin), 3) if ib else None,
                        tip_past_insert=round(tip - ib.zmax, 3) if ib else None,
                        common=common(s, {"BP-16:column-screws"})))
    out["BP-16:column-screws"] = dict(pn=pn, title=by["BP-16:column-screws"]["title"], material=by["BP-16:column-screws"]["material"], each=res)

    # BP-70 inserts: column (open end at z 17.0, body up) and collar (open end at z 37.0, body down)
    ipn = "94459A130"
    fi = F.get(ipn)
    for k, up in (("BP-70:column-inserts", True), ("BP-70:collar-inserts", False)):
        res = []
        for s in by[k]["shape"].Solids():
            bb = s.BoundingBox()
            xy = np.array([(bb.xmin + bb.xmax) / 2, (bb.ymin + bb.ymax) / 2])
            z_open = bb.zmin if up else bb.zmax
            ref = F.insert_solid(ipn, xy[0], xy[1], z_open, up=up)
            dv = s.cut(ref).Volume() + ref.cut(s).Volume()
            hole = nearest_axis(ax_T01, xy, fi.hole_d / 2)
            hz = hole[1]["z"] if hole else None
            res.append(dict(at=rza((xy[0], xy[1], z_open)), catalogue_diff_mm3=round(dv, 4), z=(round(bb.zmin, 3), round(bb.zmax, 3)),
                            off_hole=round(hole[0], 4) if hole else None, hole_z=[round(z, 3) for z in hz] if hz else None,
                            hole_depth=round(hz[1] - hz[0], 3) if hz else None,
                            spare_depth=round((hz[1] - bb.zmax) if up else (bb.zmin - hz[0]), 3) if hz else None,
                            melt_in_mm3=round(s.intersect(T01).Volume(), 3), common=common(s, {k, "M-T01:drum-top"})))
        out[k] = dict(pn=ipn, title=by[k]["title"], material=by[k]["material"], each=res)

    # the head's screws into the collar inserts (neighbour: puck_head), if built
    cols = [s for s in by["BP-70:collar-inserts"]["shape"].Solids()]
    hs = []
    for q in rows:
        if q["module"] != "puck_head" or not q["bought"]:
            continue
        for s in q["shape"].Solids():
            for c in cols:
                try:
                    v = s.intersect(c).Volume()
                except Exception:  # noqa
                    continue
                if v > 1e-3:
                    sb, cb = s.BoundingBox(), c.BoundingBox()
                    sh = [a for a in cyl_axes(s) if abs(a["r"] - 1.5) < 1e-6]
                    cxy = np.array([(cb.xmin + cb.xmax) / 2, (cb.ymin + cb.ymax) / 2])
                    off = float(np.linalg.norm(sh[0]["o"][:2] - cxy)) if sh else None
                    hs.append(dict(part=key(q), title=q["title"][:90], at=rza((cxy[0], cxy[1], cb.zmax)), common_mm3=round(v, 3), off_axis=round(off, 4) if off is not None else None,
                                   screw_z=(round(sb.zmin, 3), round(sb.zmax, 3)), insert_z=(round(cb.zmin, 3), round(cb.zmax, 3)),
                                   engaged=round(min(sb.zmax, cb.zmax) - max(sb.zmin, cb.zmin), 3), tip_below_insert=round(cb.zmin - sb.zmin, 3),
                                   tip_to_hole_floor=round(sb.zmin - 32.0, 3), tip_in_T01_mm3=round(s.intersect(T01).Volume(), 3)))
    out["head screws in collar inserts"] = hs

    # BP-72 plungers (not in the catalogue) in the boss holes of M-FW01
    res = []
    for s in by["BP-72:ball-plungers"]["shape"].Solids():
        bb = s.BoundingBox()
        xy = np.array([(bb.xmin + bb.xmax) / 2, (bb.ymin + bb.ymax) / 2])
        hole = nearest_axis(ax_FW01, xy, 1.75)
        body = [a for a in cyl_axes(s) if abs(a["r"] - 2.0) < 1e-6]
        boff = float(np.linalg.norm(body[0]["o"][:2] - xy)) if body else None
        res.append(dict(at=rza((xy[0], xy[1], bb.zmin)), z=(round(bb.zmin, 3), round(bb.zmax, 3)), off_hole=round(hole[0], 4) if hole else None,
                        hole_z=[round(z, 3) for z in hole[1]["z"]] if hole else None, body_off_centre=boff,
                        common=common(s, {"BP-72:ball-plungers"})))
    out["BP-72:ball-plungers"] = dict(title=by["BP-72:ball-plungers"]["title"], each=res)
    for k, v in out.items():
        print(k)
        for e in (v["each"] if isinstance(v, dict) else v):
            print("   ", e)
    save("fasteners.json", out)


# --------------------------------------------------------------------------------------------------------------- access
def run_access():
    import numpy as np
    import geom_tools as G
    out = {}
    for r in load("r4"):
        if r["module"] not in PACKAGE or r["pn"] not in CHANGED_MADE or r["process"] not in ("CNC_AL", "CNC_STEEL", "CNC_PLASTIC"):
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
    """M-T01: the engraved LOCK, its arrow and the index triangle. Letter floors: faces facing up, under the crown by the depth,
    in the text's band. O = the floor with two wires. Reading direction for the cook at -y (right = +x, up = +y); the L's area
    centre against its box centre tells turned / mirrored (r3 audit method). Floors' depth and the skin left under them by rays."""
    import numpy as np
    import geom_tools as G
    T01 = [r for r in load("r4") if key(r) == "M-T01:drum-top"][0]["shape"]
    RC = 57.5 ** 2 / (2 * 0.5)

    def top_z(r):
        return 27.0 - r * r / (2 * RC)

    def floors(a0, a1, r0, r1):
        out = []
        for f in T01.Faces():
            c = f.Center()
            r, a = math.hypot(c.x, c.y), math.degrees(math.atan2(c.y, c.x)) % 360
            if r0 < r < r1 and a0 < a < a1 and f.normalAt(c).z > 0.95 and c.z < top_z(r) - 0.2:
                out.append(dict(face=f, a=a, r=r, z=c.z, depth=top_z(r) - c.z, wires=len(f.Wires()), area=f.Area()))
        return sorted(out, key=lambda d: d["a"])

    def l_offset(f):
        vs, ts = f.tessellate(0.01)
        V_ = np.array([(q.x, q.y) for q in vs])
        tri = V_[np.array(ts)]
        e1, e2 = tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]
        ar = 0.5 * np.abs(e1[:, 0] * e2[:, 1] - e1[:, 1] * e2[:, 0])
        cen = (tri.mean(1) * ar[:, None]).sum(0) / ar.sum()
        return cen - 0.5 * (V_.min(0) + V_.max(0)), cen

    out = {}
    L = floors(255, 285, 42.0, 50.5)
    A = floors(255, 285, 50.5, 54.0)
    rec = dict(n_floor_faces=len(L), letters=[dict(a=round(d["a"], 2), r=round(d["r"], 2), z=round(d["z"], 3), depth=round(d["depth"], 3), wires=d["wires"],
                                                   area=round(d["area"], 3)) for d in L],
               arrow=[dict(a=round(d["a"], 2), r=round(d["r"], 2), depth=round(d["depth"], 3), area=round(d["area"], 3)) for d in A])
    if len(L) == 4:
        io = [i for i, d in enumerate(L) if d["wires"] == 2]
        xs = [math.cos(math.radians(d["a"])) * d["r"] for d in L]
        order = sorted(range(4), key=lambda i: xs[i])                  # left to right for the cook (+x)
        o_pos = order.index(io[0]) if len(io) == 1 else None
        Lf = L[order[0]]["face"]
        off, cen = l_offset(Lf)
        rec.update(left_to_right_angles=[round(L[i]["a"], 2) for i in order], O_is_second_from_left=(o_pos == 1),
                   L_centroid_off_right_up=(round(float(off[0]), 3), round(float(off[1]), 3)),
                   verdict=("reads LOCK left to right for the cook, upright" if o_pos == 1 and off[0] < 0 and off[1] < 0 else
                            "turned 180 deg" if o_pos == 2 and off[0] > 0 and off[1] > 0 else "mirrored or unclear"))
    if A:
        head = max(A, key=lambda d: d["area"])
        tail = [d for d in A if d is not head]
        rec["arrow_head_at_deg"] = round(head["a"], 2)
        rec["arrow_points"] = "clockwise (decreasing angle)" if tail and head["a"] < min(d["a"] for d in tail) + 1e-6 or (not tail and head["a"] < 270) else "check"
    # skin left under the floors (ray down from each floor face's centre)
    ray = G.Rays(T01)
    rem = []
    for d in L + A:
        c = d["face"].Center()
        h = ray.first((c.x, c.y, c.z - 0.01), (0, 0, -1.0), 10.0, 1e-4)
        rem.append(round(h + 0.01, 3) if h is not None else None)
    rec["skin_under_floors"] = rem
    out["LOCK"] = rec
    # index triangle at 60 deg
    I = floors(50, 70, 50.0, 58.0)
    ir = [dict(a=round(d["a"], 2), r=round(d["r"], 2), depth=round(d["depth"], 3), area=round(d["area"], 3), wires=d["wires"]) for d in I]
    under = []
    for d in I:
        c = d["face"].Center()
        h = ray.first((c.x, c.y, c.z - 0.01), (0, 0, -1.0), 10.0, 1e-4)
        under.append(round(h + 0.01, 3) if h is not None else None)
    out["index"] = dict(floors=ir, skin_under=under)
    # loose pieces: shells and solids
    out["solids"], out["shells"] = len(T01.Solids()), [len(s.Shells()) for s in T01.Solids()]
    print(json.dumps(out, indent=1, default=float))
    save("text.json", out)


# --------------------------------------------------------------------------------------------------------------- pictures
GREY, DARK, BLUE, ORANGE, GREEN = (0.72, 0.72, 0.74, 1), (0.35, 0.35, 0.38, 1), (0.45, 0.6, 0.85, 1), (0.95, 0.6, 0.25, 1), (0.5, 0.8, 0.5, 1)


def clip(shape, at, half):
    """The shape inside a box of +-half (mm) round at = (r, deg, z)."""
    from lib import box
    r, a, z = at
    x, y = r * math.cos(math.radians(a)), r * math.sin(math.radians(a))
    return shape.intersect(box(x - half, x + half, y - half, y + half, z - half, z + half))


PICS = [
    # name, parts (key, colour), centre (r, deg, z), clip half, elev, azim offset from the radial view, half_w, title
    ("jg_01_hub_lug_flake", [("M-H01:hub", GREY)], (54.7, 100.8, 5.3), 5.0, 25, 0, 4.0, "M-H01 hub, key block at 90 deg, lug's counter-clockwise end (r 54.7, 101 deg, z 5.35), seen from outside"),
    ("jg_02_hub_lug_flake_below", [("M-H01:hub", GREY)], (54.7, 100.8, 5.3), 5.0, -35, 0, 4.0, "M-H01 hub, the same place from outside below (lug underside z 5.3)"),
    ("jg_03_hub_tongue_crack", [("M-H01:hub", GREY)], (51.65, 216.0, 1.1), 4.0, 40, 0, 3.0, "M-H01 hub, block at 205 deg: tongue end against the post foot (r 51.65, 216 deg, z 1.0)"),
    ("jg_04_hub_crack_320", [("M-H01:hub", GREY)], (51.63, 320.0, 1.2), 4.0, 40, 0, 3.0, "M-H01 hub, block at 330 deg: clockwise post flank foot (r 51.6, 320 deg, z 1.1)"),
    ("jg_05_pilot_rim_knife", [("M-F02:pilot-sleeve", GREY)], (38.6, 8.0, 9.8), 3.0, 75, 0, 2.5, "M-F02 pilot sleeve from above: the flat at 0 deg (left) runs out on the rim r 38.7-39.1 (0.4 wall) in a 10.9 deg knife edge at 11 deg"),
    ("jg_06_drum_catch", [("M-FW01:lower-drum", GREY), ("M-F02:pilot-sleeve", BLUE)], (38.8, 60.0, 8.2), 4.0, -30, 0, 3.5, "M-FW01 catch at 60 deg (grey, 0.60 thick, z 7.85-8.45) under the pilot sleeve's flange (blue), from inside below"),
    ("jg_07_drum_crack_78", [("M-FW01:lower-drum", GREY)], (59.2, 78.2, 5.0), 4.0, 20, 180, 3.0, "M-FW01 key opening at 78 deg: 0.05 crack at the thick wall's lead-in (r 59.2, z 5.0), from inside"),
    ("jg_08_drum_stub_cone", [("M-FW01:lower-drum", GREY)], (55.8, 124.6, 13.7), 4.0, 10, 180, 3.0, "M-FW01 column stub at 125 deg: 0.07 crack between the stub's cone and the wall (r 55.8, z 13.7), from inside"),
    ("jg_09_lock_from_cook", [("M-T01:drum-top", GREY)], (48.0, 270.0, 26.5), 9.0, 60, 0, 9.0, "M-T01 engraved LOCK and arrow, seen by the cook from the -y side"),
    ("jg_10_index_mark", [("M-T01:drum-top", GREY)], (55.5, 60.0, 26.5), 5.0, 60, 0, 4.0, "M-T01 index triangle at 60 deg (r 57.0 tip), from outside above"),
    ("jg_11_neck_r28_edge", [("M-T01:drum-top", GREY)], (28.0, 218.5, 30.3), 4.0, 0, 180, 3.0, "M-T01 at r 28, 218 deg, z 30.35: small edge 0.004 under the neck foot, from the axis side"),
]


def run_pictures():
    import renders_simple as R
    from review.r4_tools import picture
    want = [x for x in os.environ.get("JG_ONLY", "").split(",") if x]
    by = {key(r): r for r in load("r4")}
    pd = os.path.join(HERE, "png")
    os.makedirs(pd, exist_ok=True)
    for name, ks, (r, a, z), half, elev, daz, hw, title in PICS:
        if want and name not in want:
            continue
        its = []
        for k, col in ks:
            s = clip(by[k]["shape"], (r, a, z), half)
            if s.Volume() > 1e-6:
                its.append((s, col))
        x, y = r * math.cos(math.radians(a)), r * math.sin(math.radians(a))
        az = (a + daz) % 360.0                      # renders_simple azim: the view from that side
        picture(its, os.path.join(pd, name + ".png"), elev=elev, azim=az, title=title, centre=(x, y, z), half_w=hw, tol=0.005, ang=0.05)
        print("  %s" % name, flush=True)


def run_sections():
    import geom_tools as G
    by = {key(r): r for r in load("r4")}
    pd = os.path.join(HERE, "png")
    S = [("jg_s1_hub_101deg", [("M-H01:hub", DARK), ("M-FW01:lower-drum", ORANGE)], 100.85, (50.0, 61.0, 0.0, 9.5), "Section at 100.85 deg: hub (dark) lug end and drum (orange), locked"),
         ("jg_s2_hub_216deg", [("M-H01:hub", DARK)], 215.65, (46.0, 56.0, -1.0, 6.0), "Section of the hub at 215.65 deg: tongue end, post foot, R3.0 round"),
         ("jg_s3_pilot_60deg", [("M-F02:pilot-sleeve", BLUE), ("M-FW01:lower-drum", ORANGE), ("M-H01:hub", DARK)], 60.0, (33.0, 42.0, 0.0, 11.0), "Section at 60 deg (a catch): pilot sleeve (blue), drum (orange), hub (dark)"),
         ("jg_s4_pilot_0deg", [("M-F02:pilot-sleeve", BLUE), ("M-FW01:lower-drum", ORANGE), ("M-H01:hub", DARK)], 0.0, (33.0, 42.0, 0.0, 11.0), "Section at 0 deg (a flat): pilot sleeve (blue), drum (orange), hub (dark)"),
         ("jg_s5_column_40deg", [("M-T01:drum-top", GREY), ("M-FW01:lower-drum", ORANGE), ("M-S01:column-sleeve", BLUE), ("BP-16:column-screws", DARK), ("BP-70:column-inserts", GREEN)], 40.0, (44.0, 60.0, 9.0, 25.0), "Section at 40 deg through a column: drum top (grey), drum (orange), sleeve (blue), screw (dark), insert (green)"),
         ("jg_s6_collar_insert", [("M-T01:drum-top", GREY), ("BP-70:collar-inserts", GREEN)], 58.88, (24.0, 38.0, 28.0, 39.0), "Section at 58.9 deg through a collar insert: drum top (grey), insert (green)")]
    want = [x for x in os.environ.get("JG_ONLY", "").split(",") if x]
    for name, ks, deg, win, title in S:
        if want and name not in want:
            continue
        G.section_png([(by[k]["shape"], col, k) for k, col in ks], deg, win, os.path.join(pd, name + ".png"), title)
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
