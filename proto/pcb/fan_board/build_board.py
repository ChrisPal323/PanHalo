"""M-E02 fan board: build the board from the schematic's netlist and placement.py.
    kpython build_board.py place     -> outline, parts, reports/board_dump.json, reports/placement.png
    kpython build_board.py route     -> copper (fb_route.py), fills
    kpython build_board.py finish    -> silkscreen labels, footprint silk clean-up
Everything the founder orders comes from these scripts; nothing is edited by hand."""
import json, math, os, sys
import pcbnew
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
sys.path.insert(0, HERE)
from kicadgen import kipcb  # noqa: E402
from kicadgen.kipcb import BoardBuilder, mm, pt  # noqa: E402
import placement as PL  # noqa: E402
from shapely.geometry import Point, Polygon, box, LineString  # noqa: E402
from shapely.ops import unary_union  # noqa: E402
from shapely import affinity  # noqa: E402

kipcb.PROJECT_LIBS["fb"] = os.path.join(HERE, "lib", "fb.pretty")
NAME = "P1_M-E02_fan-board"
PCB = os.path.join(HERE, NAME + ".kicad_pcb")
CX, CY = PL.CX, PL.CY


def K(x, y):
    return CX + x, CY - y


def B(p):
    return pcbnew.ToMM(p.x) - CX, CY - pcbnew.ToMM(p.y)


# ------------------------------------------------------------------ outline: circle, lead slot, notches
SLOT = (8.0, -2.4, 17.0, 2.8)
NOTCHES = {   # name: polygon in the board frame (cut from the circle); corner radius by buffer
    "N2": [(24.0 * math.cos(math.radians(a)), 24.0 * math.sin(math.radians(a))) for a in (231.0, 239.0)] +
          [(27.0 * math.cos(math.radians(a)), 27.0 * math.sin(math.radians(a))) for a in (240.5, 229.5)],
}


def board_shape():
    from geom import disc
    shape = disc(PL.R_BOARD)
    cut = [box(*SLOT)] + [Polygon(p) for p in NOTCHES.values()] + [Polygon(p) for p in getattr(PL, "EXTRA_NOTCHES", {}).values()]
    for c in cut:
        shape = shape.difference(c.buffer(0.5, join_style=1).buffer(-0.5, join_style=1) if c.area > 4 else c)
    return shape.buffer(-0.0001).buffer(0.0001)


def outline_path():
    """The outline as a closed walk of ('arc', start, mid, end) and ('line', start, end) pieces in the board frame:
    circle r 25 with notches N4 (left), N2 (235 deg) and N3 (front-right); the lead slot is a separate inner rectangle."""
    R = PL.R_BOARD
    pol = lambda a, r=R: (r * math.cos(math.radians(a)), r * math.sin(math.radians(a)))
    a4u = 180 - math.degrees(math.asin(2.8 / R)); a4l = 180 + math.degrees(math.asin(2.8 / R))
    a3a = math.degrees(math.atan2(-math.sqrt(R * R - 11.4 ** 2), 11.4)) % 360
    a3b = math.degrees(math.atan2(-math.sqrt(R * R - 19.2 ** 2), 19.2)) % 360
    segs = []
    def arc(a0, a1):
        segs.append(("arc", pol(a0), pol((a0 + a1) / 2), pol(a1)))
    arc(a4l, 231.0)
    segs.append(("line", pol(231.0), pol(231.0, 23.5))); segs.append(("line", pol(231.0, 23.5), pol(239.0, 23.5)))
    segs.append(("line", pol(239.0, 23.5), pol(239.0)))
    arc(239.0, a3a)
    p0 = pol(a3a); p3 = pol(a3b)
    segs += [("line", p0, (11.4, -15.4)), ("line", (11.4, -15.4), (19.2, -15.4)), ("line", (19.2, -15.4), p3)]
    arc(a3b, 360.0); arc(0.0, 90.0); arc(90.0, a4u)
    segs += [("line", pol(a4u), (-24.0, 2.8)), ("line", (-24.0, 2.8), (-24.0, -2.8)), ("line", (-24.0, -2.8), pol(a4l))]
    x0, y0, x1, y1 = SLOT
    inner = [("line", (x0, y0), (x1, y0)), ("line", (x1, y0), (x1, y1)), ("line", (x1, y1), (x0, y1)), ("line", (x0, y1), (x0, y0))]
    return segs, inner


def board_shape():
    from shapely.geometry import Polygon as Pg
    segs, inner = outline_path()
    pts = []
    for s in segs:
        if s[0] == "line":
            pts.append(s[1])
        else:
            (x0, y0), (xm, ym), (x1, y1) = s[1], s[2], s[3]
            a0, am, a1 = (math.atan2(y, x) for x, y in (s[1], s[2], s[3]))
            if a1 < a0: a1 += 2 * math.pi
            for k in range(24):
                t = a0 + (a1 - a0) * k / 24
                pts.append((PL.R_BOARD * math.cos(t), PL.R_BOARD * math.sin(t)))
    shape = Pg(pts).buffer(0)
    return shape.difference(box(*SLOT))


def outline(bb):
    b = bb.board
    segs, inner = outline_path()
    for s in segs + inner:
        if s[0] == "line":
            sh = pcbnew.PCB_SHAPE(b, pcbnew.SHAPE_T_SEGMENT)
            sh.SetStart(pt(*K(*s[1]))); sh.SetEnd(pt(*K(*s[2])))
        else:
            sh = pcbnew.PCB_SHAPE(b, pcbnew.SHAPE_T_ARC)
            sh.SetArcGeometry(pt(*K(*s[1])), pt(*K(*s[2])), pt(*K(*s[3])))
        sh.SetLayer(pcbnew.Edge_Cuts); sh.SetWidth(mm(0.1))
        b.Add(sh)
    r = PL.R_BOARD
    # origin = the outline box's real bottom-left corner: notch N4 (|y| < 2.8) cuts the circle's leftmost point away
    x_left = (r * r - 2.8 * 2.8) ** 0.5
    b.GetDesignSettings().SetAuxOrigin(pt(CX - x_left, CY + r))
    bb.outline = (CX - r, CY - r, CX + r, CY + r)


def courtyard_poly(fp):
    side = "B" if fp.GetLayer() == pcbnew.B_Cu else "F"
    cy = fp.GetCourtyard(pcbnew.B_CrtYd if side == "B" else pcbnew.F_CrtYd)
    if not cy.OutlineCount():
        pp = []
        for p in fp.Pads():
            poly = pcbnew.SHAPE_POLY_SET()
            p.TransformShapeToPolygon(poly, pcbnew.B_Cu if side == "B" else pcbnew.F_Cu, 0, mm(0.005), pcbnew.ERROR_INSIDE)
            if poly.OutlineCount():
                o = poly.Outline(0)
                pp.append(Polygon([B(o.CPoint(i)) for i in range(o.PointCount())]).buffer(0.15))
        return unary_union(pp).convex_hull if pp else None
    polys = []
    for i in range(cy.OutlineCount()):
        o = cy.Outline(i)
        polys.append(Polygon([B(o.CPoint(k)) for k in range(o.PointCount())]).buffer(0))
    return unary_union(polys)


def forbidden(face):
    import geom
    g = []
    for ref in PL.HOLES:
        x, y = PL.FIXED[ref][:2]
        g.append(Point(x, y).buffer(3.8 if face == "F" else 3.6))
    g.append(box(*SLOT).buffer(0.4))
    for p in getattr(PL, "KEEPOUT_" + face, []):
        g.append(p)
    if face == "B":
        g.append(Point(0, 0).buffer(15.3))                     # hat boss / thermal pad area
        for lo, hi in geom.PILASTERS:
            g.append(sector(23.9, 27, lo, hi))
        g.append(geom.rot(box(19.5 - 3.7 - 0.4, -10.4, 19.5 + 3.7 + 0.4, 10.4), 75))   # thermostat can
    return unary_union(g)


def sector(r0, r1, a0, a1, n=24):
    pts = [(r1 * math.cos(math.radians(a0 + (a1 - a0) * i / n)), r1 * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
    pts += [(r0 * math.cos(math.radians(a1 - (a1 - a0) * i / n)), r0 * math.sin(math.radians(a1 - (a1 - a0) * i / n))) for i in range(n + 1)]
    return Polygon(pts)


def pack_floats(bb):
    occ = {"F": [], "B": []}
    for ref, fp in bb.fps.items():
        if ref in PL.FIXED:
            c = courtyard_poly(fp)
            if c is not None:
                occ["B" if fp.GetLayer() == pcbnew.B_Cu else "F"].append(c)
    occ = {k: unary_union(v) for k, v in occ.items()}
    bad = {k: forbidden(k) for k in "FB"}
    disk = board_shape().buffer(-0.35)
    log = []
    for item in PL.FLOAT:
        ref, face, anchor = item[:3]
        region = item[3] if len(item) > 3 else None
        fp = bb.fps[ref]
        if isinstance(anchor, tuple) and isinstance(anchor[0], str):
            aref, apad = anchor
            pads = [p for p in bb.fps[aref].Pads() if p.GetNumber() == apad]
            ax, ay = B(pads[0].GetPosition())
        else:
            ax, ay = anchor
        shapes = {}
        rad = round(math.degrees(math.atan2(ay, ax)) / 5) * 5
        rots = (0, 90, 180, 270)
        for rot in rots:
            bb.place(ref, *K(0, 0), rot=rot, side=face)
            shapes[rot] = courtyard_poly(fp)
        done = False
        steps = [k * 0.1 for k in range(0, 40)] + [4.0 + k * 0.25 for k in range(0, 100)]
        for d in steps:
            n = max(1, int(2 * math.pi * d / 0.12))
            for j in range(n):
                th = 2 * math.pi * j / n
                x, y = ax + d * math.cos(th), ay + d * math.sin(th)
                for rot in rots:
                    c = affinity.translate(shapes[rot], x, y)
                    if not disk.contains(c):
                        continue
                    if region is not None and not region.contains(c):
                        continue
                    if c.buffer(0.02).intersection(occ[face]).area > 1e-9 or c.intersects(bad[face]):
                        continue
                    bb.place(ref, *K(round(x, 2), round(y, 2)), rot=rot, side=face)
                    occ[face] = occ[face].union(c)
                    log.append(f"{ref} {face} at ({x:.2f}, {y:.2f}) rot {rot}, {d:.2f} from its anchor")
                    done = True
                    break
                if done:
                    break
            if done:
                break
        if not done:
            log.append(f"NO PLACE for {ref}")
            print("NO PLACE for", ref)
    return log


def build_place():
    bb = BoardBuilder(PCB, NAME + ".kicad_sch", title="PanHalo P1 fan board M-E02", rev="1", date="2026-11-28",
                      company="PanHalo", thickness=1.0, layers=4)
    bb.load_netlist(os.path.join(HERE, NAME + ".net"))
    floats = {f[0] for f in PL.FLOAT}
    for ref, (x, y, rot, side) in PL.FIXED.items():
        bb.place(ref, *K(x, y), rot=rot, side=side)
    missing = [r for r in bb.fps if r not in PL.FIXED and r not in floats]
    log = pack_floats(bb)
    for ref in ("D1",):
        if ref in bb.fps:
            bb.fps[ref].SetDNP(True); bb.fps[ref].SetExcludedFromBOM(True); bb.fps[ref].SetExcludedFromPosFiles(True)
    open(os.path.join(HERE, "reports", "placement_floats.txt"), "w").write("\n".join(log) + "\n")
    outline(bb)
    if missing:
        print("NOT PLACED (no entry):", " ".join(sorted(missing)))
    return bb


def dump(bb, path):
    out = {"parts": {}}
    for ref, fp in bb.fps.items():
        side = "B" if fp.GetLayer() == pcbnew.B_Cu else "F"
        crt = courtyard_poly(fp)
        pads = []
        for p in fp.Pads():
            poly = pcbnew.SHAPE_POLY_SET()
            p.TransformShapeToPolygon(poly, pcbnew.B_Cu if side == "B" else pcbnew.F_Cu, 0, mm(0.005), pcbnew.ERROR_INSIDE)
            pts = []
            if poly.OutlineCount():
                o = poly.Outline(0)
                pts = [B(o.CPoint(i)) for i in range(o.PointCount())]
            pads.append({"num": p.GetNumber(), "net": p.GetNetname(), "xy": B(p.GetPosition()), "poly": pts,
                         "tht": p.GetAttribute() in (pcbnew.PAD_ATTRIB_PTH, pcbnew.PAD_ATTRIB_NPTH)})
        out["parts"][ref] = {"side": side, "xy": B(fp.GetPosition()), "rot": fp.GetOrientationDegrees(),
                             "value": fp.GetValue(), "fpid": fp.GetFPIDAsString(),
                             "crt": list(crt.exterior.coords) if crt is not None and crt.geom_type == "Polygon" else [],
                             "pads": pads}
    sh = board_shape()
    out["outline"] = [list(sh.exterior.coords)] + [list(i.coords) for i in sh.interiors]
    json.dump(out, open(path, "w"), indent=0)


if __name__ == "__main__":
    stage = sys.argv[1] if len(sys.argv) > 1 else "place"
    os.makedirs(os.path.join(HERE, "reports"), exist_ok=True)
    if stage == "finish":
        import fb_route
        fb_route.finish(PCB)
        sys.exit(0)
    if stage == "patch":
        import fb_route
        fb_route.patch(PCB, HERE)
        sys.exit(0)
    if stage == "gnd":
        import fb_route
        fb_route.gnd(PCB, HERE)
        sys.exit(0)
    if stage == "maze2":
        import fb_route
        fb_route.maze2(PCB, HERE, int(os.environ.get("PANHALO_FB_BUDGET", "400")))
        sys.exit(0)
    if stage == "repair":
        import fb_route
        fb_route.repair(PCB, HERE)
        sys.exit(0)
    bb = build_place()
    if stage == "place":
        bb.save()
        dump(bb, os.path.join(HERE, "reports", "board_dump.json"))
        print("placed", len(bb.fps), "parts; dump written")
    elif stage == "precheck":
        import fb_route
        c = fb_route.Ctx(bb)
        c.b.SetLayerType(fb_route.I1, pcbnew.LT_POWER)
        print("\n".join(fb_route.power_copper(c)))
        bb.save()
        dump(bb, os.path.join(HERE, "reports", "board_dump.json"))
    elif stage == "route":
        import fb_route
        fb_route.run(bb, HERE, int(os.environ.get("PANHALO_FB_PASSES", "40")))
