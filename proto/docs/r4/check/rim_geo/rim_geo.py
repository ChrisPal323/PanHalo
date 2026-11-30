"""Geometry audit of the parts that work package "rim" changed or added in round r4 (read-only: changes no model file).

    cd proto/cad/p1 && python3 ../../docs/r4/check/rim_geo/rim_geo.py build parts holes screws access roundtrip

    build      build lid_rim (r4) with lid_glass, and lid_rim.build_r3_reference(); keep each part as BREP in the scratch cache
    parts      per part: valid, bodies, faces, smallest wall / gap by rays (review/geom_tools.analyse_solid, as review/lid_selfcheck.py),
               knife edges, sliver edges and faces (< 0.05), sharp inside corners (all; the vertical ones a cutter cannot make),
               r4 and r3 side by side; every finding with (r, angle, z) and its angle from the nearest screw axis (15 + 30k deg)
    holes      every hole (concave cylinder r <= 8) of M-D02 and M-D05, and which part passes through it (empty = goes nowhere)
    screws     BP-17: each of the 12 solids against the catalogue solid (bought/fasteners.py) at its place; axis against the
               seat ring's hole, its countersink cone and the top ring's blind hole; head seat; tip against the hole's end;
               common volume with every other part
    access     machined parts: face points no cutter reaches (review/audit_geometry.run_access method)
    roundtrip  STEP written and read back: valid, bodies, volume, faces, bounding box
The numbers go to out/*.json next to this file; the report is proto/docs/r4/rim_geometry_audit.md.
"""
import json
import math
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", "..", ".."))
PKG = os.path.join(ROOT, "proto", "cad", "p1")
sys.path.insert(0, PKG)
sys.path.insert(0, os.path.join(PKG, "review"))
OUT = os.path.join(HERE, "out")
CACHE = os.environ.get("RIM_GEO_CACHE", "/tmp/rim_geo_cache")          # BREP and STEP files (not in git)
os.makedirs(OUT, exist_ok=True)
os.makedirs(CACHE, exist_ok=True)

import cadquery as cq  # noqa: E402
import numpy as np  # noqa: E402

import geom_tools as G  # noqa: E402

RULE = {"CNC_AL": (0.8, 1.0), "GLASS": (2.8, 0.0)}      # fits.PROCESS min_wall, min_gap (inside one part)


def rza(p):
    x, y, z = p
    a = math.degrees(math.atan2(y, x)) % 360.0
    k = round((a - 15.0) / 30.0)
    return dict(r=round(math.hypot(x, y), 3), ang=round(a, 3), z=round(z, 3), d_screw=round(a - (15.0 + 30.0 * k), 3))


def save(name, obj):
    json.dump(obj, open(os.path.join(OUT, name), "w"), indent=1, default=float)


# --------------------------------------------------------------------------------------------------------------- build
def run_build():
    os.chdir(PKG)
    import lid_rim
    import lid_glass
    t = time.time()
    glass = lid_glass.build()[0][0]
    parts, D = lid_rim.build(glass=glass.shape)
    r3 = lid_rim.build_r3_reference(glass=glass.shape)
    idx = []
    for tag, ps in (("r4", [glass] + parts), ("r3", r3)):
        for p in ps:
            fn = os.path.join(CACHE, "%s_%s_%s.brep" % (tag, p.pn, p.name))
            p.shape.exportBrep(fn)
            idx.append(dict(tag=tag, pn=p.pn, name=p.name, process=p.process, bought=bool(p.bought), file=fn, title=p.title,
                            material=p.material, asm_step=p.asm_step, qty=getattr(p, "qty", 1)))
    json.dump(dict(parts=idx, z=D["z"], built=time.strftime("%H:%M")), open(os.path.join(CACHE, "index.json"), "w"), indent=1)
    print("built and cached %d parts in %.0f s" % (len(idx), time.time() - t))


def load(tag=None):
    I = json.load(open(os.path.join(CACHE, "index.json")))
    out = []
    for r in I["parts"]:
        if tag and r["tag"] != tag:
            continue
        r = dict(r)
        r["shape"] = cq.Shape.importBrep(r["file"])
        out.append(r)
    return out, I["z"]


def by(rows, tag, pn):
    for r in rows:
        if r["tag"] == tag and r["pn"] == pn:
            return r
    raise KeyError((tag, pn))


# --------------------------------------------------------------------------------------------------------------- parts
def cluster30(items, key):
    """Group findings that repeat in the 12 sectors: by (r, z, angle from the screw) rounded."""
    g = {}
    for it in items:
        q = it["loc"]
        k = (round(q["r"], 1), round(q["z"], 1), round(q["d_screw"], 1))
        if k not in g:
            g[k] = dict(it, n=1)
        else:
            g[k]["n"] += 1
            if it[key] < g[k][key]:
                g[k].update(it, n=g[k]["n"])
    return sorted(g.values(), key=lambda x: x[key])


def analyse(r):
    t = time.time()
    s = r["shape"]
    rw, rg = RULE.get(r["process"], (0.0, 0.0))
    R = G.analyse_solid(s, n=5)
    walls = sorted((w for w in R["walls"] if w["opp"] < -0.8), key=lambda w: w["t"])
    gaps = sorted(R["gaps"], key=lambda g: g["g"])
    sharp = R["inside_sharp"]
    vert = [x for x in sharp if x["tz"] > 0.9 and x["angle"] > 200.0]
    o = dict(tag=r["tag"], pn=r["pn"], name=r["name"], process=r["process"], valid=bool(s.isValid()), solids=len(s.Solids()),
             volume=s.Volume(), faces=R["nfaces"], edges=R["nedges"], rule_wall=rw, rule_gap=rg,
             wall_min=walls[0]["t"] if walls else None, wall_min_loc=rza(walls[0]["at"]) if walls else None,
             walls_low=cluster30([dict(t=round(w["t"], 4), loc=rza(w["at"]), type=w["type"]) for w in walls if w["t"] < max(rw, 0.8) + 0.4], "t")[:25],
             gap_min=gaps[0]["g"] if gaps else None, gap_min_loc=rza(gaps[0]["at"]) if gaps else None,
             gaps_low=cluster30([dict(g=round(g["g"], 4), loc=rza(g["at"]), type=g["type"]) for g in gaps if g["g"] < max(rg, 1.0) + 0.5], "g")[:25],
             knife=cluster30([dict(angle=round(k["angle"], 2), length=round(k["length"], 4), loc=rza(k["at"]), kind=k["kind"]) for k in R["knife"]], "angle"),
             small_edges=cluster30([dict(length=round(e["length"], 5), loc=rza(e["at"])) for e in R["small_edges"]], "length"),
             sliver_faces=cluster30([dict(width=round(f["width"], 5), area=round(f["area"], 6), type=f["type"], loc=rza(f["at"])) for f in R["sliver_faces"]], "width"),
             inside_sharp=len(sharp), inside_sharp_vertical=len(vert),
             vert=cluster30([dict(angle=round(x["angle"], 1), length=round(x["length"], 3), loc=rza(x["at"]), faces=x["faces"]) for x in vert], "length"),
             sharp_all=cluster30([dict(angle=round(x["angle"], 1), length=round(x["length"], 3), loc=rza(x["at"]), faces=x["faces"], tz=round(x["tz"], 2)) for x in sharp], "length")[:60],
             seconds=round(time.time() - t, 1))
    print("  %s %-6s %-14s valid %s solids %d faces %d  wall %s  gap %s  knife %d  slivers e%d/f%d  sharp-in %d (vert %d)  %.0f s" % (
        o["tag"], o["pn"], o["name"], o["valid"], o["solids"], o["faces"], "%.3f" % o["wall_min"] if o["wall_min"] is not None else "-",
        "%.3f" % o["gap_min"] if o["gap_min"] is not None else "-", len(R["knife"]), len(R["small_edges"]), len(R["sliver_faces"]),
        len(sharp), len(vert), o["seconds"]), flush=True)
    return o


def run_parts(want):
    rows, _ = load()
    res = {}
    path = os.path.join(OUT, "parts.json")
    if os.path.exists(path):
        res = json.load(open(path))
    for r in rows:
        key = "%s:%s" % (r["tag"], r["pn"])
        if want and r["pn"] not in want and key not in want:
            continue
        if r["pn"] == "BP-17":           # bought: 12 loose catalogue solids; checked in 'screws'
            s = r["shape"]
            res[key] = dict(tag=r["tag"], pn=r["pn"], name=r["name"], valid=bool(s.isValid()), solids=len(s.Solids()),
                            valid_each=[bool(x.isValid()) for x in s.Solids()], faces=len(s.Faces()), volume=s.Volume())
            print("  %s BP-17 %d solids valid %s" % (r["tag"], len(s.Solids()), res[key]["valid"]))
        else:
            res[key] = analyse(r)
        save("parts.json", res)


# --------------------------------------------------------------------------------------------------------------- holes
def run_holes():
    from lib import bb_overlap
    from cadquery import Vector as V
    rows, _ = load("r4")
    out = {}
    for r in rows:
        if r["pn"] not in ("M-D02", "M-D05"):
            continue
        res = []
        for h in G.holes(r["shape"]):
            L = max(h["length"], 0.2)
            o = V(*h["o"]) + V(*h["dir"]) * h["t"][0]
            core = cq.Solid.makeCylinder(0.7 * h["r"], L, o, V(*h["dir"]))
            occ = []
            for q in rows:
                if q is r or not bb_overlap(core.BoundingBox(), q["shape"].BoundingBox()):
                    continue
                v = core.intersect(q["shape"]).Volume()
                if v > 0.005:
                    occ.append("%s %.2f mm3" % (q["pn"], v))
            c = h["centre"]
            res.append(dict(r=round(h["r"], 4), length=round(h["length"], 3), axis=rza(c), dir=[round(x, 4) for x in h["dir"]],
                            span=round(h["span"], 1), occupants=occ))
        out[r["pn"]] = res
        groups = {}
        for h in res:
            k = (h["r"], round(h["axis"]["r"], 2), round(h["length"], 2), round(h["axis"]["d_screw"], 2), tuple(abs(x) for x in h["dir"]), bool(h["occupants"]))
            groups.setdefault(k, []).append(h)
        print("%s: %d holes" % (r["pn"], len(res)))
        for k, v in sorted(groups.items()):
            print("   r %.3f at r %.2f, length %.2f, %+.2f deg from the screw, dir %s: %d x, occupied %s (%s)" % (
                k[0], k[1], k[2], k[3], k[4], len(v), k[5], v[0]["occupants"][:2]))
    save("holes.json", out)


# --------------------------------------------------------------------------------------------------------------- screws
def axis_of(face):
    from OCP.BRepAdaptor import BRepAdaptor_Surface
    S = BRepAdaptor_Surface(face.wrapped)
    t = S.GetType()
    from OCP.GeomAbs import GeomAbs_Cylinder, GeomAbs_Cone
    if t == GeomAbs_Cylinder:
        g, rad = S.Cylinder(), S.Cylinder().Radius()
    elif t == GeomAbs_Cone:
        g, rad = S.Cone(), S.Cone().RefRadius()
    else:
        return None
    ax = g.Axis() if hasattr(g, "Axis") else g.Position().Axis()
    o, d = ax.Location(), ax.Direction()
    return np.array([o.X(), o.Y(), o.Z()]), np.array([d.X(), d.Y(), d.Z()]), rad, ("cyl" if t == GeomAbs_Cylinder else "cone")


def axes(shape, kinds=("cyl", "cone")):
    out = []
    for f in shape.Faces():
        a = axis_of(f)
        if a is not None and a[3] in kinds:
            bb = f.BoundingBox()
            out.append(dict(o=a[0], d=a[1], r=a[2], kind=a[3], z=(bb.zmin, bb.zmax)))
    return out


def run_screws():
    import bought.fasteners as F
    from cadquery import Vector as V
    rows, Z = load("r4")
    scr = by(rows, "r4", "BP-17")
    seat, top = by(rows, "r4", "M-D02")["shape"], by(rows, "r4", "M-D05")["shape"]
    others = [q for q in rows if q["pn"] != "BP-17"]
    pn = "92125A128"
    f = F.get(pn)
    res = []
    seat_ax = axes(seat)
    top_ax = axes(top)
    for s in scr["shape"].Solids():
        bb = s.BoundingBox()
        c = np.array([(bb.xmin + bb.xmax) / 2, (bb.ymin + bb.ymax) / 2])
        # the screw's own axis: its shank cylinder r 1.5
        sa = [a for a in axes(s, ("cyl",)) if abs(a["r"] - 1.5) < 1e-6]
        o, d = sa[0]["o"], sa[0]["d"]
        xy = o[:2] - d[:2] * (o[2] / d[2]) if abs(d[2]) > 1e-9 else o[:2]
        tilt = math.degrees(math.acos(min(1.0, abs(d[2]))))
        ref = F.solid(pn, xy[0], xy[1], bb.zmin, up=True)
        dv = s.cut(ref).Volume() + ref.cut(s).Volume()

        def near(lst, r, kind):
            best = None
            for a in lst:
                if a["kind"] != kind or abs(a["r"] - r) > 1e-3 or abs(abs(a["d"][2]) - 1) > 1e-6:
                    continue
                dd = np.linalg.norm(a["o"][:2] - xy)
                if best is None or dd < best[0]:
                    best = (dd, a)
            return best
        hole = near(seat_ax, 1.7, "cyl")
        csk = None
        for a in seat_ax:
            if a["kind"] == "cone":
                dd = np.linalg.norm(a["o"][:2] - xy)
                if dd < 1.0 and (csk is None or dd < csk[0]):
                    csk = (dd, a)
        drill = near(top_ax, 1.25, "cyl")
        common = {}
        for q in others:
            v = s.intersect(q["shape"]).Volume()
            if v > 1e-6:
                common[q["pn"]] = round(v, 3)
        # head: distance from the head's cone to the countersink cone (a ring of points on the head's conical face)
        head_gap = seat.distance(s) if hasattr(seat, "distance") else None
        # engagement: screw length inside the top ring's material envelope = the overlap of the shank with the plate + boss
        # as a length: common volume / (annulus 3.0 over the 2.5 drill)
        ov = common.get("M-D05", 0.0)
        eng_len = ov / (math.pi * (1.5 ** 2 - 1.25 ** 2))
        dz_drill = drill[1]["z"] if drill else None
        a_deg = math.degrees(math.atan2(xy[1], xy[0])) % 360
        res.append(dict(ang=round(a_deg, 4), r=round(float(np.linalg.norm(xy)), 4), tilt_deg=round(tilt, 5),
                        catalogue_diff_mm3=round(dv, 5), head_top_z=round(bb.zmin, 4), tip_z=round(bb.zmax, 4),
                        hole_off=round(hole[0], 5) if hole else None, csk_off=round(csk[0], 5) if csk else None,
                        drill_off=round(drill[0], 5) if drill else None, drill_z=[round(x, 4) for x in dz_drill] if dz_drill else None,
                        common=common, seat_ring_distance=round(seat.distance(s), 5), engaged_len_by_volume=round(eng_len, 3)))
    # the blind hole's ends (drill full diameter, point) and the tip of each screw
    print("BP-17: %d solids; catalogue %s, %s" % (len(res), pn, F.title(pn, len(res))))
    for x in res:
        print("  %7.2f deg r %.3f tilt %.4f  cat diff %.4f mm3  head z %.3f tip z %.3f  off hole/csk/drill %.4f/%s/%s  drill z %s  common %s  "
              "seat dist %.4f  engaged(vol) %.2f" % (x["ang"], x["r"], x["tilt_deg"], x["catalogue_diff_mm3"], x["head_top_z"], x["tip_z"],
                                                     x["hole_off"], x["csk_off"], x["drill_off"], x["drill_z"], x["common"],
                                                     x["seat_ring_distance"], x["engaged_len_by_volume"]))
    save("screws.json", dict(pn=pn, catalogue=dict(d=f.d, length=f.length, head_d=f.head_d, head_h=f.head_h, key=f.key,
                                                    socket_depth=f.socket_depth), z=Z, screws=res))


# --------------------------------------------------------------------------------------------------------------- access
def run_access():
    rows, _ = load("r4")
    out = {}
    for r in rows:
        if r["process"] != "CNC_AL":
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
        out[r["pn"]] = bad
        print("  %s %s: %d face points no cutter reaches" % (r["pn"], r["name"], len(bad)))
        for b in bad[:20]:
            print("     ", b)
    save("access.json", out)


# --------------------------------------------------------------------------------------------------------------- roundtrip
def run_roundtrip():
    rows, _ = load("r4")
    d = os.path.join(CACHE, "step")
    os.makedirs(d, exist_ok=True)
    out = []
    for r in rows:
        s = r["shape"]
        fn = os.path.join(d, "%s_%s.step" % (r["pn"], r["name"]))
        cq.exporters.export(cq.Workplane("XY").add(s), fn)
        back = cq.importers.importStep(fn).val()
        sol = back.Solids()
        b0, b1 = s.BoundingBox(), back.BoundingBox()
        bbd = max(abs(b0.xmin - b1.xmin), abs(b0.xmax - b1.xmax), abs(b0.ymin - b1.ymin), abs(b0.ymax - b1.ymax), abs(b0.zmin - b1.zmin), abs(b0.zmax - b1.zmax))
        v0, v1 = s.Volume(), sum(x.Volume() for x in sol)
        row = dict(pn=r["pn"], name=r["name"], solids_model=len(s.Solids()), solids_step=len(sol),
                   valid_step=bool(back.isValid() and all(x.isValid() for x in sol)), vol_model=round(v0, 3), vol_step=round(v1, 3),
                   vol_rel=round((v1 - v0) / v0, 7), faces_model=len(s.Faces()), faces_step=len(back.Faces()), bbox_max_diff=round(bbd, 5),
                   step_kb=round(os.path.getsize(fn) / 1024.0, 1))
        out.append(row)
        print("  %-6s %-14s solids %d/%d valid %s vol %.3f -> %.3f (%.5f %%) faces %d -> %d bbox %.5f %s kB" % (
            row["pn"], row["name"], row["solids_model"], row["solids_step"], row["valid_step"], v0, v1, 100 * row["vol_rel"],
            row["faces_model"], row["faces_step"], bbd, row["step_kb"]), flush=True)
    save("roundtrip.json", out)


# --------------------------------------------------------------------------------------------------------------- fine / faces
def run_fine():
    """Rays from a 12 x 12 grid on every face (the parts run uses 5 x 5): walls and gaps under 1.2 mm, grouped by sector place."""
    rows, _ = load("r4")
    out = {}
    for r in rows:
        if r["process"] != "CNC_AL":
            continue
        t = time.time()
        R = G.analyse_solid(r["shape"], n=12)
        walls = sorted((w for w in R["walls"] if w["opp"] < -0.8), key=lambda w: w["t"])
        gaps = sorted(R["gaps"], key=lambda g: g["g"])
        o = dict(wall_min=walls[0]["t"], wall_min_loc=rza(walls[0]["at"]), gap_min=gaps[0]["g"] if gaps else None,
                 gap_min_loc=rza(gaps[0]["at"]) if gaps else None, n_rays=len(R["walls"]) + len(R["gaps"]),
                 walls_low=cluster30([dict(t=round(w["t"], 4), loc=rza(w["at"]), type=w["type"]) for w in walls if w["t"] < 1.2], "t")[:30],
                 gaps_low=cluster30([dict(g=round(g["g"], 4), loc=rza(g["at"]), type=g["type"]) for g in gaps if g["g"] < 1.5], "g")[:30],
                 knife=len(R["knife"]), small_edges=len(R["small_edges"]), sliver_faces=len(R["sliver_faces"]))
        out[r["pn"]] = o
        print("  %s: wall %.4f at %s; gap %s at %s; %d samples; knife %d slivers %d/%d  %.0f s" % (
            r["pn"], o["wall_min"], o["wall_min_loc"], o["gap_min"], o["gap_min_loc"], o["n_rays"], o["knife"], o["small_edges"],
            o["sliver_faces"], time.time() - t), flush=True)
        for w in o["walls_low"][:12]:
            print("     wall", w)
        for g in o["gaps_low"][:8]:
            print("     gap ", g)
    save("fine.json", out)


def run_faces():
    """Shells (a hidden void is a second shell), face types (letters or blends would show as bspline / other), the top
    ring's seen face by rays from above, and the metal over each blind hole's point."""
    from collections import Counter
    from cadquery import Vector as V
    rows, Z = load("r4")
    out = {}
    for r in rows:
        s = r["shape"]
        types = Counter(G.surf_type(f) for f in G.faces_of(s))
        shells = [len(x.Shells()) for x in s.Solids()]
        out[r["pn"]] = dict(shells_per_solid=sorted(set(shells)), face_types=dict(types))
        print("  %-6s %-14s shells per solid %s  face types %s" % (r["pn"], r["name"], sorted(set(shells)), dict(types)))
    top = by(rows, "r4", "M-D05")["shape"]
    ray = G.Rays(top)
    zs = Counter()
    n = 0
    for i in range(720):
        a = math.radians(i * 0.5)
        for rr in np.arange(139.8, 151.6, 0.25):
            P = (rr * math.cos(a), rr * math.sin(a), 0.0)
            h = ray.first(P, (0, 0, -1.0), 200.0)
            n += 1
            zs[round(-h, 3) if h is not None else None] += 1
    out["top_face_rays"] = dict(n=n, z_hit=dict((str(k), v) for k, v in zs.items()))
    print("  M-D05 seen face: %d rays from above between r 139.8 and 151.55, every 0.5 deg: first hit z %s" % (n, dict(zs)))
    # metal over each blind hole: from the drill point up to the top face, along the axis
    pts = []
    for k in range(12):
        a = math.radians(15.0 + 30.0 * k)
        P = (148.15 * math.cos(a), 148.15 * math.sin(a), -70.0)
        h = ray.hits(P, (0, 0, 1.0), 50.0, 1e-6)
        pts.append([round(-70.0 + t, 4) for t in h])
    out["axis_hits_top_ring"] = pts
    print("  M-D05 along each screw axis upward, faces crossed at z: %s" % pts[0], "(all 12 equal: %s)" % all(p == pts[0] for p in pts))
    save("faces.json", out)


# --------------------------------------------------------------------------------------------------------------- pictures
PNG = os.path.join(HERE, "png")
COL = {"M-D02": (0.78, 0.79, 0.81, 1), "M-D05": (0.55, 0.70, 0.90, 1), "BP-17": (0.25, 0.25, 0.28, 1), "S1": (0.80, 0.15, 0.12, 1)}


def _local(shape, box6, ang=15.0):
    """The part turned so that the screw at ang sits on +x (148.15, 0), clipped to box6 (x0, x1, y0, y1, z0, z1)."""
    from cadquery import Vector as V
    from lib import box
    s = shape.rotate(V(0, 0, 0), V(0, 0, 1), -ang)
    x = s.intersect(box(*box6))
    return x if x.Volume() > 1e-6 else None


VIEWS = [  # name, elev, azim, title, centre, half_w, clip box, parts shown, lit from below
    ("01_bay_above", 78, 0, "Seat ring alone at a screw (15 deg, turned to +x), from outside, nearly straight above: stop web (left), bay over the "
     "pad with the dia 3.4 hole, pad step into the pocket (right); outer wall at the bottom hides the hole's outer edge", (148.15, 1.5, -66.0), 9.0, (140, 156, -14, 16, -75, -55), ("M-D02",), False),
    ("02_break_runout", 45, 195, "Seat ring: outer wall's inner top edge at the bay's counter-clockwise end, where the 0.5 x 45 bay break runs into the "
     "0.2 pocket break (seen from inside, gland wall clipped away)", (150.8, 6.65, -61.7), 3.2, (147.6, 156, -6, 16, -75, -55), ("M-D02",), False),
    ("03_stop_web", 60, 200, "Seat ring: stop web 2.5 (bay with pad and hole on the left, pocket's end on the right), seen from inside above; "
     "the dark flat faces in front are the clip at r 147.6, not the part",
     (148.15, -5.0, -62.5), 5.0, (147.6, 156, -16, 8, -75, -55), ("M-D02",), False),
    ("06_boss_below", -55, 20, "Top ring alone from below: stadium boss, root R0.5, end chamfer 0.3, blind hole with lead-in 0.4",
     (148.15, 0.0, -66.0), 6.0, (140, 156, -12, 12, -75, -55), ("M-D05",), True),
    ("07_csk_below", -70, 15, "Seat ring and screw from below (S1 hidden): head 0.20 under the underside in its 6.8 countersink",
     (148.15, 0.0, -71.0), 6.0, (138, 158, -12, 12, -75, -55), ("M-D02", "BP-17"), True),
]


def planar_section(items, path, title, x0=148.15, win=(-12.0, 14.0, -72.5, -58.5)):
    """Section by the plane x = x0 in the local frame (nearly the screw circle's tangent plane: 0.34 mm off it at 10 mm),
    seen from outside (+x looking to -x is mirrored, so y is plotted to the right as the angle grows)."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Polygon
    from lib import box
    fig, ax = plt.subplots(figsize=(9, 5.2), dpi=130)
    for shape, rgba, label in items:
        sec = shape.intersect(box(x0 - 0.001, x0 + 0.001, win[0] - 1, win[1] + 1, win[2] - 1, win[3] + 1))
        first = True
        for f in sec.Faces():
            bb = f.BoundingBox()
            if bb.xlen > 1e-4 or abs(bb.xmin - (x0 + 0.001)) > 1e-4:     # the cut face on the plane x0 + 0.001 only
                continue
            vs, ts = f.tessellate(0.003, 0.05)
            for t in ts:
                ax.add_patch(Polygon([(vs[i].y, vs[i].z) for i in t], closed=True, facecolor=rgba, edgecolor=rgba, lw=0.15, label=label if first else None))
                first = False
    ax.set_xlim(win[0], win[1]); ax.set_ylim(win[2], win[3]); ax.set_aspect("equal"); ax.grid(True, lw=0.3)
    ax.set_xlabel("mm along the screw circle from the screw axis (+ = counter-clockwise, seen from above)")
    ax.set_ylabel("z (mm)")
    ax.set_title(title, fontsize=8)
    ax.legend(fontsize=7, loc="upper right")
    fig.tight_layout(); fig.savefig(path); plt.close(fig)


def run_pictures(only=()):
    from review.r4_tools import picture
    from geom_tools import section_png
    rows, _ = load("r4")
    os.makedirs(PNG, exist_ok=True)
    for name, elev, azim, title, centre, hw, box6, show, below in VIEWS:
        if only and name not in only:
            continue
        its = []
        for r in rows:
            if r["pn"] in show:
                x = _local(r["shape"], box6)
                if x is not None:
                    its.append((x, COL[r["pn"]]))
        path = os.path.join(PNG, "rg_%s.png" % name)
        picture(its, path, elev, azim, title, centre=centre, half_w=hw, tol=0.004, ang=0.03, below=below)
        print("  wrote", path)
    sel = [(by(rows, "r4", pn)["shape"], COL[pn], lab) for pn, lab in (("M-D02", "M-D02 seat ring"), ("M-D05", "M-D05 top ring"), ("BP-17", "BP-17 92125A128"))]
    if not only or "04_section_screw" in only:
        p = os.path.join(PNG, "rg_04_section_screw.png")
        section_png(sel + [(by(rows, "r4", "S1")["shape"], COL["S1"], "S1")], 15.0, (143.0, 153.5, -73.2, -58.8), p,
                    "Section through a screw axis (15 deg): countersink, hole, pad, boss, blind hole, drill point 0.95 under the seen face")
        print("  wrote", p)
    if not only or "05_tangent_section" in only:
        p = os.path.join(PNG, "rg_05_tangent_section.png")
        loc = [(_local(s, (140, 156, -16, 18, -75, -55)), c, l) for s, c, l in sel]
        planar_section(loc, p, "Cut along the screw circle (plane x = 148.15 with the screw at +x): stop web, bay over the pad, boss 0.23 above the pad, "
                       "screw in hole and blind hole, pad step into the pocket")
        print("  wrote", p)


if __name__ == "__main__":
    a = sys.argv[1:]
    os.chdir(PKG)
    for what in a:
        if what.startswith("--"):
            continue
        t = time.time()
        print("== %s" % what, flush=True)
        if what == "build":
            run_build()
        elif what == "parts":
            run_parts(sum([x.split("=", 1)[1].split(",") for x in a if x.startswith("--only=")], []))
        elif what == "holes":
            run_holes()
        elif what == "screws":
            run_screws()
        elif what == "access":
            run_access()
        elif what == "fine":
            run_fine()
        elif what == "faces":
            run_faces()
        elif what == "pictures":
            run_pictures([x.split("=", 1)[1] for x in a if x.startswith("--view=")])
        elif what == "roundtrip":
            run_roundtrip()
        print("== %s done in %.0f s" % (what, time.time() - t), flush=True)
