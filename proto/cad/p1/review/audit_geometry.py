"""PanHalo P1 - geometry audit of every made part and of the exported STEP files (read-only: changes no model file).

    python3 review/audit_geometry.py [--cache DIR] [parts] [holes] [pairs] [outside] [text] [pictures] [asm]

    parts    1+2: each made part from the package and from its exported STEP (valid, one body, same volume, sliver edges and
             faces under 0.05, knife edges, wall thickness and free gaps by ray casting, sharp inside corners)
    pairs    4: every pair of parts whose boxes overlap: common volume (designed overlaps are named in the report)
    outside  4: steps and gaps on the outside of the head, neck, drum and rim, measured on the solids round the axis
    holes    3: every hole of every made part and which part passes through it (an empty hole is a candidate orphan)
    text     3: reading direction of the two LOCK texts, by the letters' geometry
    access   2: machined parts: face points no cutter reaches from above, below, along the normal or radially
    pictures the close-ups the report cites (review/audit_geometry_png/)
    asm      5: names and colours in out/P1_assembly_r2.step as a CAD viewer reads them (XCAF)

--cache DIR reads the parts from BREP files written by an earlier run (DIR/index.json); without it the package is built
(assembly.build, about 1 min). Results go to review/audit_out/*.json; the report is review/AUDIT_geometry.md (written by hand
from these numbers).
"""
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
sys.path.insert(0, PKG)
sys.path.insert(0, HERE)

import cadquery as cq  # noqa: E402

import geom_tools as G  # noqa: E402

OUT = os.path.join(HERE, "audit_out")
STEPDIR = os.path.join(PKG, "out", "step")


def made(r):
    return r["pn"].startswith("M-") and not r["pn"].startswith("M-E")


def load_parts(cache):
    """Rows (dict) with the shapes: 'shape' (assembled place), 'pf' (own frame, when the STEP is written in it), 'env'."""
    if cache:
        rows = json.load(open(os.path.join(cache, "index.json")))
        for r in rows:
            r["shape"] = cq.Shape.importBrep(os.path.join(cache, r["brep"]))
            r["pfs"] = cq.Shape.importBrep(os.path.join(cache, r["pf"])) if r.get("pf") else None
        return rows
    os.chdir(PKG)
    import assembly
    import export
    parts, derived, _ = assembly.build(verbose=False)
    pf, extra = {}, []
    for m, D in derived.items():
        pf.update((D or {}).get("part_frame", {}))
        for v in (D or {}).get("hat_variants", {}).values():
            extra.append(v)
        for v in (D or {}).get("variants", {}).values():
            extra.append(v)
    rows = []
    for i, p in enumerate(parts + extra):
        k = assembly.key(p)
        rows.append(dict(i=i, pn=p.pn, name=p.name, variant=p.variant, title=p.title, group=p.group, process=p.process,
                         material=p.material, bought=p.bought, rules=p.rules, in_assembly=i < len(parts), step=export.fname(p),
                         qty=p.qty, asm_with=p.asm_with, shape=p.shape, pfs=pf.get(k)))
    return rows


def step_shape(fn):
    w = cq.importers.importStep(os.path.join(STEPDIR, fn))
    v = w.vals()
    return v[0] if len(v) == 1 else cq.Compound.makeCompound(v)


def summarise(R, rule_wall, rule_gap):
    walls = sorted((w for w in R["walls"] if w["opp"] < -0.8), key=lambda w: w["t"])
    gaps = sorted(R["gaps"], key=lambda g: g["g"])
    return dict(
        nfaces=R["nfaces"], nedges=R["nedges"],
        small_edges=sorted(R["small_edges"], key=lambda x: x["length"]),
        sliver_faces=R["sliver_faces"],
        knife=sorted(R["knife"], key=lambda x: x["angle"]),
        inside_sharp=R["inside_sharp"],
        wall_min=walls[0] if walls else None,
        walls_under_rule=[w for w in walls if w["t"] < rule_wall - 1e-6][:400],
        gap_min=gaps[0] if gaps else None,
        gaps_under=[g for g in gaps if g["g"] < rule_gap - 1e-6][:400],
        walls_lowest=walls[:40], gaps_lowest=gaps[:40])


RULE = {  # (wall, smallest slot or hole inside one part) by process [R1 6.1-6.4, R9 0; fits.PROCESS]
    "MJF": (1.0, 1.0), "CNC_AL": (0.8, 1.0), "CNC_PLASTIC": (1.5, 1.0), "CNC_STEEL": (0.8, 1.0), "SHEET": (0.5, 1.0),
    "GLASS": (2.8, 0.0),
}


def run_parts(rows):
    res = {}
    for r in rows:
        if not made(r):
            continue
        t = time.time()
        s = r["shape"]
        ref = r["pfs"] if r["pfs"] is not None else s
        out = dict(pn=r["pn"], name=r["name"], process=r["process"], in_assembly=r["in_assembly"], qty=r.get("qty", 1),
                   valid=s.isValid(), solids=len(s.Solids()), volume=s.Volume(), own_frame=r["pfs"] is not None,
                   ref_volume=ref.Volume(), ref_solids=len(ref.Solids()), step=r["step"])
        try:
            st = step_shape(r["step"])
            out.update(step_valid=st.isValid(), step_solids=len(st.Solids()), step_volume=st.Volume(),
                       step_dV_pct=100.0 * (st.Volume() - ref.Volume()) / ref.Volume())
            bs, bt = st.BoundingBox(), ref.BoundingBox()
            out["step_bbox_shift"] = max(abs(bs.xmin - bt.xmin), abs(bs.ymin - bt.ymin), abs(bs.zmin - bt.zmin),
                                         abs(bs.xmax - bt.xmax), abs(bs.ymax - bt.ymax), abs(bs.zmax - bt.zmax))
        except Exception as ex:  # noqa
            out.update(step_error=str(ex))
        bodies = []
        for so in s.Solids():
            b = so.BoundingBox()
            bodies.append(dict(volume=so.Volume(), bbox=(b.xmin, b.xmax, b.ymin, b.ymax, b.zmin, b.zmax)))
        out["bodies"] = bodies
        rw, rg = RULE.get(r["process"], (1.0, 1.0))
        R = G.analyse_solid(s, n=5)
        out.update(summarise(R, rw, rg))
        out["rule_wall"], out["rule_gap"] = rw, rg
        out["seconds"] = time.time() - t
        res["%s:%s" % (r["pn"], r["name"])] = out
        print("  %-8s %-20s valid %s solids %d STEP %s/%s dV %.4f%%  wall %.3f gap %.3f knife %d slivers %d/%d sharp-in %d  %.1f s" % (
            r["pn"], r["name"], out["valid"], out["solids"], out.get("step_valid"), out.get("step_solids"), out.get("step_dV_pct", float("nan")),
            out["wall_min"]["t"] if out["wall_min"] else -1, out["gap_min"]["g"] if out["gap_min"] else -1, len(out["knife"]),
            len(out["small_edges"]), len(out["sliver_faces"]), len(out["inside_sharp"]), out["seconds"]), flush=True)
    return res


def run_pairs(rows):
    from lib import bb_overlap
    P = [r for r in rows if r["in_assembly"] and not r["pn"].startswith("KO-")]
    bbs = [r["shape"].BoundingBox() for r in P]
    out = []
    for i in range(len(P)):
        for j in range(i + 1, len(P)):
            if not bb_overlap(bbs[i], bbs[j]):
                continue
            a, b = P[i]["shape"], P[j]["shape"]
            try:
                v = a.intersect(b).Volume()
            except Exception:  # noqa
                v = float("nan")
            if v != v or v > 1e-4:
                c = a.intersect(b).BoundingBox() if v == v else None
                out.append(dict(a="%s:%s" % (P[i]["pn"], P[i]["name"]), b="%s:%s" % (P[j]["pn"], P[j]["name"]), volume=v,
                                bbox=(c.xmin, c.xmax, c.ymin, c.ymax, c.zmin, c.zmax) if c else None))
                print("  %-28s %-28s %.4f mm3" % (out[-1]["a"], out[-1]["b"], v), flush=True)
    return out


def run_holes(rows):
    """3: every hole (concave cylinder r <= 8) of every made part in the lid, and which other part passes through it."""
    from lib import bb_overlap
    from cadquery import Vector as V
    P = [r for r in rows if r["in_assembly"] and not r["pn"].startswith("KO-")]
    bbs = [r["shape"].BoundingBox() for r in P]
    out = {}
    for k, r in enumerate(P):
        if not made(r):
            continue
        H = G.holes(r["shape"])
        res = []
        for h in H:
            L = max(h["length"], 0.2)
            o = V(*h["o"]) + V(*h["dir"]) * h["t"][0]
            core = cq.Solid.makeCylinder(0.7 * h["r"], L, o, V(*h["dir"]))
            cb = core.BoundingBox()
            occ = []
            for j, q in enumerate(P):
                if j == k or not bb_overlap(cb, bbs[j]):
                    continue
                try:
                    v = core.intersect(q["shape"]).Volume()
                except Exception:  # noqa
                    v = -1
                if v > 0.005 or v < 0:
                    occ.append("%s:%s" % (q["pn"], q["name"]))
            h["occupants"] = occ
            res.append(h)
        out["%s:%s" % (r["pn"], r["name"])] = res
        print("  %-8s %-20s %3d holes, %3d with nothing in them" % (r["pn"], r["name"], len(res), sum(1 for h in res if not h["occupants"])), flush=True)
    return out


def _first(ray, P, D, tmax=1e3):
    h = ray.hits(P, D, tmax, 1e-6)
    return h[0] if h else None


def run_outside(rows):
    """4: steps and gaps on the outside of the head, neck, drum and rim, measured by rays on the solids every 2 deg."""
    import math
    import numpy as np
    by = {"%s:%s" % (r["pn"], r["name"]): r["shape"] for r in rows if r["in_assembly"]}
    R = {k: G.Rays(by[k]) for k in ("M-G01:head-shell", "M-G02:top-ring", "M-G03:button-cap", "M-T01:drum-top", "M-FW01:lower-drum",
                                     "M-D02:seat-ring", "M-D05:top-ring", "M-D01:glass-dome", "M-H01:hub", "M-H02:clamp-nut", "BP-17:rim-screws")}
    angs = [2.0 * i for i in range(180)]

    def r_out(key, th, z, R0=400.0):
        c, s_ = math.cos(math.radians(th)), math.sin(math.radians(th))
        t = _first(R[key], (R0 * c, R0 * s_, z), (-c, -s_, 0.0), R0)
        return None if t is None else R0 - t

    def r_in(key, th, z):
        c, s_ = math.cos(math.radians(th)), math.sin(math.radians(th))
        t = _first(R[key], (0.0, 0.0, z), (c, s_, 0.0), 400.0)
        return t

    def r_last(key, th, z):
        c, s_ = math.cos(math.radians(th)), math.sin(math.radians(th))
        h = R[key].hits((0.0, 0.0, z), (c, s_, 0.0), 400.0, 1e-6)
        return h[-1] if h else None

    def z_down(key, th, r, z0=200.0):
        c, s_ = math.cos(math.radians(th)), math.sin(math.radians(th))
        t = _first(R[key], (r * c, r * s_, z0), (0, 0, -1.0), 400.0)
        return None if t is None else z0 - t

    def z_up(key, th, r, z0=-200.0):
        c, s_ = math.cos(math.radians(th)), math.sin(math.radians(th))
        t = _first(R[key], (r * c, r * s_, z0), (0, 0, 1.0), 400.0)
        return None if t is None else z0 + t

    out = {}

    def stat(name, vals, note):
        v = [x for x in vals if x is not None]
        out[name] = dict(n=len(vals), missing=len(vals) - len(v), min=min(v) if v else None, max=max(v) if v else None,
                         spread=(max(v) - min(v)) if v else None, note=note,
                         worst_at=[angs[i] for i, x in enumerate(vals) if x is not None and v and abs(x - min(v)) < 1e-6][:5])
        print("  %-58s min %8s max %8s spread %8s missing %d" % (name, "%.3f" % out[name]["min"] if v else "-", "%.3f" % out[name]["max"] if v else "-",
                                                              "%.3f" % out[name]["spread"] if v else "-", out[name]["missing"]), flush=True)

    # head: top ring outer edge vs shell wall (flush), shadow line height, button cap gap and step
    stat("head: shell wall r_out at z 52.5", [r_out("M-G01:head-shell", a, 52.5) for a in angs], "r 40 expected")
    stat("head: top ring r_out at z 53.5", [r_out("M-G02:top-ring", a, 53.5) for a in angs], "r 40 expected (flush with the shell)")
    stat("head: shadow line (ring underside - shell top) at r 39.7",
         [(lambda a_, b_: None if a_ is None or b_ is None else a_ - b_)(z_up("M-G02:top-ring", a, 39.7, 0.0), z_down("M-G01:head-shell", a, 39.7, 53.0)) for a in angs],
         "0.3 expected; a missing value is the USB notch")
    stat("head: button cap to ring bore, radial gap at z 54.2",
         [(lambda a_, b_: None if a_ is None or b_ is None else a_ - b_)(r_in("M-G02:top-ring", a, 54.2), r_last("M-G03:button-cap", a, 54.2)) for a in angs],
         "0.6 expected all round")
    stat("head: cap top z (r 20)", [z_down("M-G03:button-cap", a, 20.0) for a in angs], "54.4")
    stat("head: ring top z (r 32)", [z_down("M-G02:top-ring", a, 32.0) for a in angs], "54.6")
    stat("head: shell underside z at r 38", [z_up("M-G01:head-shell", a, 38.0, 0.0) for a in angs], "37.0")
    # neck and collar
    stat("neck: collar r_out at z 36.0", [r_out("M-T01:drum-top", a, 36.0) for a in angs], "35.0")
    stat("neck: collar underside z at r 34.0", [z_up("M-T01:drum-top", a, 34.0, 28.0) for a in angs], "cone, about 34.7; bosses lower")
    stat("neck: neck r_out at z 30.0", [r_out("M-T01:drum-top", a, 30.0, 34.9) for a in angs], "28.0")
    stat("neck: head underside to collar top at r 34 (gap)",
         [(lambda a_, b_: None if a_ is None or b_ is None else a_ - b_)(z_up("M-G01:head-shell", a, 34.0, 20.0), z_down("M-T01:drum-top", a, 34.0, 40.0)) for a in angs],
         "the head floor sits on the collar (0 expected) or a shadow line")
    # finger room under the head (the space between the drum skin and the head / collar), at r 30, 33, 36, 39
    for rr in (29.0, 31.0, 33.0, 36.0, 39.0):
        stat("finger room: height at r %.0f (obstruction above - skin)" % rr,
             [(lambda a_, b_: None if a_ is None or b_ is None else a_ - b_)(
                 min([x for x in (z_up("M-T01:drum-top", a, rr, 27.5), z_up("M-G01:head-shell", a, rr, 27.5)) if x is not None] or [None]) if any(
                     x is not None for x in (z_up("M-T01:drum-top", a, rr, 27.5), z_up("M-G01:head-shell", a, rr, 27.5))) else None,
                 z_down("M-T01:drum-top", a, rr, 27.4)) for a in angs], "10.14 item 3: >= 8 high on the grip sides")
    # drum: drum top edge vs lower drum skirt, seam gap
    stat("drum: top r_out at z 24.0", [r_out("M-T01:drum-top", a, 24.0) for a in angs], "61.5")
    stat("drum: lower drum r_out at z 15.0", [r_out("M-FW01:lower-drum", a, 15.0) for a in angs], "61.5 (flush with the top)")
    stat("drum: seam opening at r 61.3 (top underside - lower drum top)",
         [(lambda a_, b_: None if a_ is None or b_ is None else a_ - b_)(z_up("M-T01:drum-top", a, 61.3, 19.0), z_down("M-FW01:lower-drum", a, 61.3, 19.0)) for a in angs],
         "the exhaust seam: even all round except at the four columns")
    stat("drum: lower drum bottom z at r 59", [z_up("M-FW01:lower-drum", a, 59.0, -10.0) for a in angs], "0.3 (skirt foot)")
    # rim
    stat("rim: top ring r_out at its mid height", [r_out("M-D05:top-ring", a, z_down("M-D05:top-ring", 0.0, 150.0) - 1.0) for a in angs], "152.0")
    zt = z_down("M-D05:top-ring", 0.0, 150.0)
    stat("rim: top ring top z at r 150", [z_down("M-D05:top-ring", a, 150.0) for a in angs], "")
    stat("rim: gap under the top ring at r 151 (ring underside - seat ring top)",
         [(lambda a_, b_: None if a_ is None or b_ is None else a_ - b_)(z_up("M-D05:top-ring", a, 151.0, -80.0), z_down("M-D02:seat-ring", a, 151.0, zt - 2.5)) for a in angs],
         "the visible slot between the plate and the seat ring (posts at 30 deg)")
    stat("rim: seat ring r_out at z -70.5", [r_out("M-D02:seat-ring", a, -70.5) for a in angs], "")
    stat("rim: glass to top ring bore gap (z top ring underside + 0.3)",
         [(lambda a_, b_: None if a_ is None or b_ is None else a_ - b_)(r_in("M-D05:top-ring", a, zt - 0.5), r_last("M-D01:glass-dome", a, zt - 0.5)) for a in angs],
         "bore 278.0 vs the glass edge")
    return out


def run_text(rows):
    """3: reading direction of the two texts, by geometry. Letter faces (raised tops or engraved floors facing +z) are
    found near the text; 'O' is the face with two wires; the order of the letters along the arc and the place of the
    L glyph's area centre in its box give the reading direction and whether the text is turned or mirrored."""
    import math
    import numpy as np
    by = {"%s:%s" % (r["pn"], r["name"]): r for r in rows if r["in_assembly"]}

    def letters(shape, a0, a1, r0, r1, zmin=None, zmax=None):
        out = []
        for f in shape.Faces():
            c = f.Center()
            r, a = math.hypot(c.x, c.y), math.degrees(math.atan2(c.y, c.x)) % 360
            if r0 < r < r1 and a0 < a < a1 and f.normalAt(c).z > 0.95 and f.Area() < 5.0 and (zmin is None or c.z > zmin(r)) and (zmax is None or c.z < zmax(r)):
                out.append(dict(face=f, a=a, r=r, z=c.z, wires=len(f.Wires()), area=f.Area()))
        return sorted(out, key=lambda d: d["a"])

    def l_offset(f):
        vs, ts = f.tessellate(0.01)
        V = np.array([(q.x, q.y) for q in vs])
        tri = V[np.array(ts)]
        e1, e2 = tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]
        ar = 0.5 * np.abs(e1[:, 0] * e2[:, 1] - e1[:, 1] * e2[:, 0])
        cen = (tri.mean(1) * ar[:, None]).sum(0) / ar.sum()
        return cen - 0.5 * (V.min(0) + V.max(0))

    out = {}
    RC = 57.5 ** 2 / (2 * 0.5)
    for key, shape, args, viewer in (
            ("M-T01 raised LOCK (drum top, 252 deg)", by["M-T01:drum-top"]["shape"], (225, 285, 40, 49, lambda r: 27.0 - r * r / (2 * RC) + 0.15),
             ("the cook at -y, looking down: right = +x, up = +y", np.array([1.0, 0.0]), np.array([0.0, 1.0]))),
            ("M-C01 engraved LOCK (cap, own frame, 180 deg)", by["M-C01:cap"]["pfs"], (170, 190, 55, 61, None, lambda r: -13.5 - 4.4 * (r - 42.0) / 32.0 - 0.15),
             ("a person at the cap's 180 deg side, outside the lid, looking down: right = -y, up = +x", np.array([0.0, -1.0]), np.array([1.0, 0.0])))):
        L = letters(shape, *args)
        i_o = [i for i, d in enumerate(L) if d["wires"] == 2]
        rec = dict(letters=[dict(a=round(d["a"], 2), r=round(d["r"], 2), wires=d["wires"], area=round(d["area"], 2)) for d in L])
        if len(L) == 4 and len(i_o) == 1:
            io = i_o[0]
            # LOCK: O is the 2nd letter. If O is 2nd in increasing angle, the text reads with increasing angle.
            reads_ccw = (io == 1)
            iL = 0 if reads_ccw else 3
            off = l_offset(L[iL]["face"])
            name, right, up = viewer
            du, dv = float(off @ right), float(off @ up)
            p0 = np.array([math.cos(math.radians(L[iL]["a"])), math.sin(math.radians(L[iL]["a"]))])
            p1 = np.array([math.cos(math.radians(L[3 - iL]["a"])), math.sin(math.radians(L[3 - iL]["a"]))])
            reading = float((p1 - p0) @ right)
            verdict = ("reads the right way round" if reading > 0 and du < 0 and dv < 0 else
                       "turned 180 deg (upside down)" if reading < 0 and du > 0 and dv > 0 else
                       "mirrored" if (reading > 0) != (du < 0) else "unclear")
            rec.update(reads_with_increasing_angle=reads_ccw, L_at=round(L[iL]["a"], 2), K_at=round(L[3 - iL]["a"], 2), viewer=name,
                       L_centroid_offset_right_up=(round(du, 3), round(dv, 3)), L_to_K_along_right=round(reading, 4), verdict=verdict)
        out[key] = rec
        print("  %s: %s" % (key, rec.get("verdict", "letters not found: %d" % len(L))), flush=True)
    return out


def run_asm():
    """5: the assembly STEP as a CAD viewer reads it (XCAF): instance and product names, colours and transparency."""
    from OCP.IFSelect import IFSelect_RetDone
    from OCP.Quantity import Quantity_ColorRGBA
    from OCP.STEPCAFControl import STEPCAFControl_Reader
    from OCP.TCollection import TCollection_ExtendedString
    from OCP.TDataStd import TDataStd_Name
    from OCP.TDF import TDF_Label, TDF_LabelSequence
    from OCP.TDocStd import TDocStd_Document
    from OCP.XCAFDoc import XCAFDoc_ColorTool, XCAFDoc_ColorType, XCAFDoc_DocumentTool
    path = os.path.join(PKG, "out", "P1_assembly_r2.step")
    doc = TDocStd_Document(TCollection_ExtendedString("XmlOcaf"))
    rd = STEPCAFControl_Reader()
    rd.SetColorMode(True)
    rd.SetNameMode(True)
    assert rd.ReadFile(path) == IFSelect_RetDone
    rd.Transfer(doc)
    ST = XCAFDoc_DocumentTool.ShapeTool_s(doc.Main())

    def name(l):
        n = TDataStd_Name()
        return n.Get().ToExtString() if l.FindAttribute(TDataStd_Name.GetID_s(), n) else ""

    def col(l):
        for ct in (XCAFDoc_ColorType.XCAFDoc_ColorSurf, XCAFDoc_ColorType.XCAFDoc_ColorGen):
            c = Quantity_ColorRGBA()
            if XCAFDoc_ColorTool.GetColor_s(l, ct, c):
                rgb = c.GetRGB()
                srgb = [rgb.Red(), rgb.Green(), rgb.Blue()]
                # Quantity_Color holds linear RGB; the file holds sRGB
                srgb = [12.92 * x if x <= 0.0031308 else 1.055 * x ** (1 / 2.4) - 0.055 for x in srgb]
                return [round(x, 3) for x in srgb] + [round(c.Alpha(), 3)]
        subs = TDF_LabelSequence()
        ST.GetSubShapes_s(l, subs)
        for i in range(subs.Length()):
            v = col(subs.Value(i + 1))
            if v:
                return v + ["(on its solids)"]
        return None

    rows = []

    def walk(l, depth):
        ref = TDF_Label()
        if ST.IsReference_s(l):
            ST.GetReferredShape_s(l, ref)
            rows.append(dict(depth=depth, instance=name(l), product=name(ref), colour=col(ref) or col(l)))
            comps = TDF_LabelSequence()
            if ST.IsAssembly_s(ref):
                ST.GetComponents_s(ref, comps)
                for i in range(comps.Length()):
                    walk(comps.Value(i + 1), depth + 1)
        else:
            rows.append(dict(depth=depth, instance="", product=name(l), colour=col(l)))
            comps = TDF_LabelSequence()
            ST.GetComponents_s(l, comps)
            for i in range(comps.Length()):
                walk(comps.Value(i + 1), depth + 1)
    free = TDF_LabelSequence()
    ST.GetFreeShapes(free)
    for i in range(free.Length()):
        walk(free.Value(i + 1), 0)
    for r in rows:
        print("  %s%-34s %-34s %s" % ("  " * r["depth"], r["instance"], r["product"], r["colour"]))
    return rows


def run_pictures(rows):
    """Close-ups cited in the report (review/audit_geometry_png/): r-z sections and flat-shaded views (no ray tracing)."""
    import math
    from renders_simple import draw
    from cadquery import Vector as V
    P = os.path.join(HERE, "audit_geometry_png")
    os.makedirs(P, exist_ok=True)
    by = {"%s:%s" % (r["pn"], r["name"]): r["shape"] for r in rows if r["in_assembly"]}
    blk, al, alb, nut, red = (0.2, 0.2, 0.22, 1), (0.6, 0.62, 0.66, 1), (0.55, 0.56, 0.6, 1), (0.5, 0.5, 0.9, 1), (0.75, 0.25, 0.18, 1)
    a = math.degrees(math.atan2(26.5, -16.0))
    sec = G.section_png
    sec([(by["M-T01:drum-top"], blk, "M-T01"), (by["BP-18:collar-nuts"], nut, "BP-18 collar nut"), (by["M-G01:head-shell"], (0.4, 0.4, 0.4, 1), "M-G01")],
        a, (24, 38, 30, 39), os.path.join(P, "T01_collar_boss_section.png"), "M-T01 collar nut boss, section through the boss centre (%.1f deg)" % a)
    sec([(by["M-T01:drum-top"], blk, "M-T01")], a + 6, (24, 38, 30, 39), os.path.join(P, "T01_collar_boss_section_6deg.png"), "M-T01 collar boss, section 6 deg off the boss centre")
    sec([(by["M-H01:hub"], al, "M-H01")], 30, (41.6, 43.4, 2.0, 3.9), os.path.join(P, "H01_r42_zoom_30deg.png"), "M-H01 hub top at 30 deg (a rib end, zoom)")
    sec([(by["M-H01:hub"], al, "M-H01")], 0, (41.6, 43.4, 2.0, 3.9), os.path.join(P, "H01_r42_zoom_0deg.png"), "M-H01 hub top at 0 deg (between ribs, zoom)")
    sec([(by["M-C02:nozzle-ring"], (0.3, 0.3, 0.3, 1), "M-C02")], 170, (72, 77, -19, -15), os.path.join(P, "C02_rib_section.png"), "M-C02 nozzle ring at 170 deg")
    sec([(by["M-FW01:lower-drum"], blk, "M-FW01"), (by["M-F02:inlet-sleeve"], (0.3, 0.3, 0.5, 1), "M-F02")], 60, (34, 42, 7, 12),
        os.path.join(P, "FW01_snap_hook_section.png"), "M-FW01 snap hook for the inlet sleeve, 60 deg")
    sec([(by["M-FW03:hub-cup"], al, "M-FW03")], 0, (0, 6, 13, 16), os.path.join(P, "FW03_bore_section.png"), "M-FW03 hub cup bore, 0 deg")
    sec([(by["M-T02:hat"], al, "M-T02"), (by["BP-16:fan-board-screws"], nut, "BP-16 screw")], 255, (16, 26, 24, 32), os.path.join(P, "T02_post_section.png"),
        "M-T02 hat post at 255 deg: blind M3 hole floor")
    sec([(by["M-G01:head-shell"], blk, "M-G01")], math.degrees(math.atan2(18.25, -13.5)), (14, 34, 36.5, 45), os.path.join(P, "G01_rib_section.png"),
        "M-G01 pocket rib at x -13.5, y 18.25: floats 0.51 over the recess floor")
    sec([(by["M-FW02:wheel"], blk, "M-FW02")], 28.8, (27, 33, 13, 19), os.path.join(P, "FW02_blade_lip_section.png"), "M-FW02 wheel: blade at the shroud lip (28.8 deg)")
    sec([(by["M-H02:clamp-nut"], blk, "M-H02")], 52.0, (33, 39, -13, -6), os.path.join(P, "H02_slot_section.png"), "M-H02 nut: bayonet L-slot at 52 deg")
    sec([(by["M-C01:cap"], blk, "M-C01")], 35.0, (66, 76, -28, -18), os.path.join(P, "C01_key_section.png"), "M-C01 cap at a key (35 deg)")
    sec([(by["M-C04:filter-frame"], al, "M-C04")], 31.0, (62, 71, -33, -27), os.path.join(P, "C04_bar_end_section.png"), "M-C04 frame: comb bar end at the wall (31 deg)")
    sec([(by["M-D02:seat-ring"], al, "M-D02 seat ring"), (by["M-D05:top-ring"], alb, "M-D05 top ring"), (by["M-D01:glass-dome"], (0.6, 0.8, 0.95, 1), "M-D01 glass"),
         (by["S3:edge-tube"], red, "S3 tube"), (by["S2:seat-gasket"], (0.9, 0.5, 0.4, 1), "S2"), (by["S1:pan-silicone"], (0.7, 0.2, 0.1, 1), "S1"),
         (by["BP-17:rim-screws"], (0.6, 0.61, 0.63, 1), "BP-17")], 15.0, (120, 168, -76, -55), os.path.join(P, "rim_section_15deg.png"),
        "Rim section at 15 deg (through a post and screw)", size=(9, 4.5))
    win = cq.Solid.makeBox(40, 40, 10, V(-36, 8, 30.5))
    draw([(by["M-T01:drum-top"].intersect(win), (0.30, 0.30, 0.33, 1)), (by["BP-18:collar-nuts"].intersect(win), (0.8, 0.8, 0.82, 1))],
         os.path.join(P, "T01_collar_boss_closeup.png"), -25, 121.1,
         "M-T01 collar boss at 121 deg, seen from outside and below (head removed): hex pocket open at the bottom with the nut in it", size=(8, 5), dpi=120)
    win2 = cq.Solid.makeBox(30, 16, 4, V(-27, -54, 25))
    draw([(by["M-T01:drum-top"].intersect(win2), (0.30, 0.30, 0.33, 1))], os.path.join(P, "T01_LOCK_from_cook.png"), 60, -90,
         "M-T01 raised LOCK and arrow at 252 deg, seen from the cook's side (-y, from above): the text is upside down", size=(8, 5), dpi=120)
    draw([(by["M-G01:head-shell"], (0.25, 0.25, 0.27, 1)), (by["M-G02:top-ring"], (0.9, 0.9, 0.88, 1)), (by["M-G03:button-cap"], (0.3, 0.3, 0.32, 1)),
          (by["M-E01:head-board"], (0.1, 0.45, 0.2, 1))], os.path.join(P, "G01_USB_notch_back.png"), 8, 90,
         "Head from the back (+y): the USB-C notch in the shell wall, 13.7 wide x 7.6 tall, open to the ring's shadow line", size=(8, 4), dpi=120)
    print("  pictures in", P)


def run_access(rows):
    """2: machined parts: face points a cutter cannot reach. A point is reachable if a ray from it (0.02 off the face) runs
    free to the outside along +z or -z (milling from above or below), or along its own normal, or radially outward
    or inward (lathe: turning or boring tool; side cutter). Points reachable in none of these ways are listed (an undercut, or a pocket behind a wall)."""
    import math
    import numpy as np
    out = {}
    for r in rows:
        if not (made(r) and r["in_assembly"] and r["process"] in ("CNC_AL", "CNC_PLASTIC", "CNC_STEEL")):
            continue
        s = r["shape"]
        ray = G.Rays(s)
        bad = []
        F = G.faces_of(s)
        for k, f in enumerate(F):
            for P, N, uv in G.face_samples(f, 3, 0.15):
                Q = P + 0.02 * N
                rad = np.array([Q[0], Q[1], 0.0])
                dirs = [(0, 0, 1.0), (0, 0, -1.0), tuple(N)]
                if np.linalg.norm(rad) > 1e-6:
                    dirs.append(tuple(rad / np.linalg.norm(rad)))
                    dirs.append(tuple(-rad / np.linalg.norm(rad)))          # a boring or grooving tool from the axis side
                if any(not ray.hits(tuple(Q), d, 1e3, 1e-4) for d in dirs):
                    continue
                bad.append(dict(face=k, at=tuple(float(x) for x in P), n=tuple(float(x) for x in N), type=G.surf_type(f)))
        # cluster
        cl = []
        for b in bad:
            for c in cl:
                if math.dist(c["at"], b["at"]) < 3.0:
                    c["n_pts"] += 1
                    break
            else:
                d = dict(b)
                d["n_pts"] = 1
                cl.append(d)
        out["%s:%s" % (r["pn"], r["name"])] = cl
        print("  %-8s %-20s %4d points no cutter reaches, in %d places" % (r["pn"], r["name"], len(bad), len(cl)), flush=True)
        for c in cl[:12]:
            a = c["at"]
            print("      r %.2f z %.2f ang %.0f  %s n(%.2f %.2f %.2f) x%d" % (math.hypot(a[0], a[1]), a[2], math.degrees(math.atan2(a[1], a[0])) % 360,
                                                                      c["type"], *c["n"], c["n_pts"]), flush=True)
    return out


def main(argv):
    cache = None
    if "--cache" in argv:
        cache = argv[argv.index("--cache") + 1]
        argv = [a for a in argv if a not in ("--cache", cache)]
    what = argv or ["parts", "pairs"]
    os.makedirs(OUT, exist_ok=True)
    if what == ["asm"]:
        json.dump(run_asm(), open(os.path.join(OUT, "asm.json"), "w"), indent=1, default=str)
        return
    rows = load_parts(cache)
    if "asm" in what:
        json.dump(run_asm(), open(os.path.join(OUT, "asm.json"), "w"), indent=1, default=str)
    if "parts" in what:
        res = run_parts(rows)
        json.dump(res, open(os.path.join(OUT, "parts.json"), "w"), indent=1, default=float)
    if "holes" in what:
        res = run_holes(rows)
        json.dump(res, open(os.path.join(OUT, "holes.json"), "w"), indent=1, default=float)
    if "outside" in what:
        res = run_outside(rows)
        json.dump(res, open(os.path.join(OUT, "outside.json"), "w"), indent=1, default=float)
    if "access" in what:
        res = run_access(rows)
        json.dump(res, open(os.path.join(OUT, "access.json"), "w"), indent=1, default=float)
    if "pictures" in what:
        run_pictures(rows)
    if "text" in what:
        res = run_text(rows)
        json.dump(res, open(os.path.join(OUT, "text.json"), "w"), indent=1, default=float)
    if "pairs" in what:
        res = run_pairs(rows)
        json.dump(res, open(os.path.join(OUT, "pairs.json"), "w"), indent=1, default=float)


if __name__ == "__main__":
    main(sys.argv[1:])
