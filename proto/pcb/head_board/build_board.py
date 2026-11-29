"""M-E01 r2: build the board from the schematic's netlist and placement.py (kpython build_board.py [stage]).
Stages: place (outline, parts, dump for the checks and the plot); route (adds copper; see routing.py).
Everything the founder orders comes from this script and routing.py; nothing is edited by hand."""
import json
import math
import os
import sys

import pcbnew

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
sys.path.insert(0, HERE)
from kicadgen import kipcb  # noqa: E402
from kicadgen.kipcb import BoardBuilder, mm, pt  # noqa: E402
import placement as PL  # noqa: E402

kipcb.PROJECT_LIBS["e1r2"] = os.path.join(HERE, "lib", "e1r2.pretty")
NAME = "P1_M-E01_head-board"
PCB = os.path.join(HERE, NAME + ".kicad_pcb")
CX, CY = PL.CX, PL.CY


def K(x, y):
    return CX + x, CY - y


def B(p):
    """KiCad internal point -> board frame (mm)."""
    return pcbnew.ToMM(p.x) - CX, CY - pcbnew.ToMM(p.y)


def outline(bb):
    b = bb.board
    r = PL.R_BOARD
    c = pcbnew.PCB_SHAPE(b, pcbnew.SHAPE_T_CIRCLE)
    c.SetCenter(pt(*K(0, 0)))
    c.SetEnd(pt(*K(r, 0)))
    c.SetLayer(pcbnew.Edge_Cuts)
    c.SetWidth(mm(0.1))
    b.Add(c)
    # three slots 3.4 wide, r 23.1 to 26.5, for the button cap's tabs; corners rounded 0.5 (router bit)
    for a in PL.SLOT_ANGLES:
        rr, w, h, cr = 24.8, 3.4, 3.4, 0.5
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))

        def P(u, v):  # u radial, v tangential, about the slot centre
            return K(rr * ca + u * ca - v * sa, rr * sa + u * sa + v * ca)
        hu, hv = h / 2, w / 2
        pts = []
        segs = [((hu - cr, -hv), (hu - cr, hv), None)]
        corners = [(hu - cr, hv - cr, 0), (-hu + cr, hv - cr, 90), (-hu + cr, -hv + cr, 180), (hu - cr, -hv + cr, 270)]
        # build as 4 lines + 4 arcs
        poly = []
        for (cu, cv, start) in corners:
            for k in range(0, 91, 15):
                t = math.radians(start + k)
                poly.append((cu + cr * math.cos(t), cv + cr * math.sin(t)))
        for i in range(len(poly)):
            s = pcbnew.PCB_SHAPE(b, pcbnew.SHAPE_T_SEGMENT)
            s.SetStart(pt(*P(*poly[i])))
            s.SetEnd(pt(*P(*poly[(i + 1) % len(poly)])))
            s.SetLayer(pcbnew.Edge_Cuts)
            s.SetWidth(mm(0.1))
            b.Add(s)
    # drill/place origin at the bottom-left corner of the outline's box
    b.GetDesignSettings().SetAuxOrigin(pt(CX - r, CY + r))
    bb.outline = (CX - r, CY - r, CX + r, CY + r)


def courtyard_poly(fp):
    from shapely.geometry import Polygon
    side = "B" if fp.GetLayer() == pcbnew.B_Cu else "F"
    cy = fp.GetCourtyard(pcbnew.B_CrtYd if side == "B" else pcbnew.F_CrtYd)
    if not cy.OutlineCount():
        return None
    o = cy.Outline(0)
    return Polygon([B(o.CPoint(i)) for i in range(o.PointCount())])


def forbidden(face):
    """Areas no floating part may touch on this face (board frame, shapely)."""
    from shapely.geometry import Point, Polygon, box
    from shapely.ops import unary_union
    g = [Polygon(p) for p in PL.RESERVED[face]]
    for (px, py) in PL.POSTS:
        g.append(Point(px, py).buffer(3.7 if face == "F" else 4.1))
    for a in PL.SLOT_ANGLES:
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        g.append(Polygon([(r * ca - v * sa, r * sa + v * ca) for r, v in ((22.8, -2.0), (26.8, -2.0), (26.8, 2.0), (22.8, 2.0))]))
    g.append(box(-14.3, -40, -5.5, -21.9))          # antenna area and its keep-out extension
    if face == "B":
        g.append(box(-40, -21.9, 40, 21.9))        # the pack
    return unary_union(g)


def pack_floats(bb):
    from shapely.geometry import Point
    from shapely import affinity
    from shapely.ops import unary_union
    occ = {"F": [], "B": []}
    for ref, fp in bb.fps.items():
        if ref in PL.FIXED:
            c = courtyard_poly(fp)
            if c is not None:
                occ["B" if fp.GetLayer() == pcbnew.B_Cu else "F"].append(c)
    occ = {k: unary_union(v) for k, v in occ.items()}
    bad = {k: forbidden(k) for k in "FB"}
    disk = Point(0, 0).buffer(PL.TOP_R_MAX, 128)
    log = []
    for ref, face, anchor in PL.FLOAT:
        fp = bb.fps[ref]
        if isinstance(anchor, tuple) and isinstance(anchor[0], str):
            aref, apad = anchor
            pads = [p for p in bb.fps[aref].Pads() if p.GetNumber() == apad]
            ax, ay = B(pads[0].GetPosition())
        else:
            ax, ay = anchor
        shapes = {}
        for rot in (0, 90):
            bb.place(ref, *K(0, 0), rot=rot, side=face)
            shapes[rot] = courtyard_poly(fp)
        done = False
        for k in range(0, 80):
            d = k * 0.25
            n = max(1, int(2 * math.pi * d / 0.25))
            for j in range(n):
                th = 2 * math.pi * j / n
                x, y = ax + d * math.cos(th), ay + d * math.sin(th)
                for rot in (0, 90):
                    c = affinity.translate(shapes[rot], x, y)
                    if face == "F" and not disk.contains(c):
                        continue
                    if c.buffer(0.03).intersection(occ[face]).area > 1e-9 or c.intersects(bad[face]):
                        continue
                    bb.place(ref, *K(round(x, 2), round(y, 2)), rot=rot, side=face)
                    occ[face] = occ[face].union(c)
                    log.append(f"{ref} at ({x:.2f}, {y:.2f}) rot {rot}, {d:.2f} from its anchor")
                    done = True
                    break
                if done:
                    break
            if done:
                break
        if not done:
            raise SystemExit(f"no place found for {ref}")
    return log


def build_place():
    bb = BoardBuilder(PCB, NAME + ".kicad_sch", title="PanHalo P1 head board M-E01", rev="2", date="2026-11-28",
                      company="PanHalo", thickness=1.0, layers=4)
    bb.load_netlist(os.path.join(HERE, NAME + ".net"))
    floats = {f[0] for f in PL.FLOAT}
    missing = [r for r in bb.fps if r not in PL.FIXED and r not in floats]
    if missing:
        raise SystemExit(f"no placement for {missing}")
    for ref, (x, y, rot, side) in PL.FIXED.items():
        if ref not in bb.fps:
            raise SystemExit(f"placement for unknown part {ref}")
        bb.place(ref, *K(x, y), rot=rot, side=side)
    log = pack_floats(bb)
    for ref in ("R24",):                     # not fitted (schematic DNP): same attributes on the footprint
        bb.fps[ref].SetDNP(True)
        bb.fps[ref].SetExcludedFromBOM(True)
        bb.fps[ref].SetExcludedFromPosFiles(True)
    open(os.path.join(HERE, "reports", "placement_floats.txt"), "w").write("\n".join(log) + "\n")
    outline(bb)
    return bb


def dump(bb, path):
    out = {"parts": {}, "slots": PL.SLOT_ANGLES}
    for ref, fp in bb.fps.items():
        side = "B" if fp.GetLayer() == pcbnew.B_Cu else "F"
        cy = fp.GetCourtyard(pcbnew.B_CrtYd if side == "B" else pcbnew.F_CrtYd)
        crt = []
        if cy.OutlineCount():
            o = cy.Outline(0)
            crt = [B(o.CPoint(i)) for i in range(o.PointCount())]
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
        fab = []
        for g in fp.GraphicalItems():
            if g.GetLayer() == (pcbnew.B_Fab if side == "B" else pcbnew.F_Fab) and g.GetClass() != "PCB_TEXT":
                bbx = g.GetBoundingBox()
                fab += [B(pcbnew.VECTOR2I(bbx.GetLeft(), bbx.GetTop())), B(pcbnew.VECTOR2I(bbx.GetRight(), bbx.GetBottom()))]
        out["parts"][ref] = {"side": side, "xy": B(fp.GetPosition()), "rot": fp.GetOrientationDegrees(), "fab": fab,
                             "value": fp.GetValue(), "fpid": fp.GetFPIDAsString(), "crt": crt, "pads": pads}
    json.dump(out, open(path, "w"), indent=0)


LABELS = [  # (text, x, y, face, rotation): connectors on the underside are labelled on the underside
    ("J1 PACK PH", 15.7, -33.0, "B", 0), ("+", 17.9, -19.6, "B", 0),
    ("J2 PACK", -15.5, 31.6, "B", 0), ("+", -21.0, 24.15, "B", 0), ("-", -21.0, 28.15, "B", 0),
    ("J3 FAN", 15.5, 31.6, "B", 0), ("+", 21.9, 28.15, "B", 0), ("-", 21.9, 24.15, "B", 0),
    ("J5 HEAD CABLE", 4.0, -20.6, "B", 0), ("1", 11.8, -32.6, "B", 0),
    ("J4 USB", 0.0, 29.2, "B", 0), ("ONE PACK ONLY", -6.0, -14.0, "B", 0), ("BZ1", -17.3, -30.0, "B", 0),
    ("BOOT", -15.0, 5.8, "B", 0), ("G", -12.4, 5.8, "B", 0), ("EN", -9.8, 5.8, "B", 0), ("G", -7.2, 5.8, "B", 0),
    ("U1 ESP32-C3", -2.6, -20.4, "B", 0),
    ("PanHalo P1 M-E01 rev 2", 0.0, -9.0, "B", 0), ("2026-11-28", 0.0, -11.0, "B", 0), ("M-E01 rev 2", 0.0, -4.4, "F", 0),
    ("2026-11-28", 0.0, -6.2, "F", 0),
]
TP_TEXT = {"TP1": "GND", "TP2": "GND", "TP3": "VBAT", "TP4": "VSYS", "TP5": "3V3", "TP6": "VBUS", "TP7": "3V3SW",
           "TP8": "VBSW", "TP9": "FANEN", "TP10": "SDA", "TP11": "SCL", "TP12": "SPD", "TP13": "FG", "TP14": "EN",
           "TP15": "IO9"}


def finish(pcb_path):
    """Silkscreen: hide references, place labels, then move footprint silk that DRC finds over pads or other silk to
    the fabrication layer (it stays in the assembly drawing), up to three rounds."""
    import subprocess
    import silk
    b = pcbnew.LoadBoard(pcb_path)
    labels = list(LABELS)
    for ref, txt in TP_TEXT.items():
        x, y = PL.FIXED[ref][:2]
        r = math.hypot(x, y)
        labels.append((txt, x * (r - 3.1) / r, y * (r - 3.1) / r, "F", 0))
    log = silk.run(b, labels)
    pcbnew.SaveBoard(pcb_path, b)
    txt = open(pcb_path).read()          # J1's 5.5 mm envelope model, as in the library copy
    txt = txt.replace("${KIPRJMOD}/../lib/3d/JST_PH_S2B-PH-SM4-TB_1x02-1MP_P2.00mm_Horizontal.step",
                      "${KIPRJMOD}/lib/3d/JST_PH_S2B-PH-SM4-TB_env5.5.step")
    open(pcb_path, "w").write(txt)
    for rnd in range(3):
        out = os.path.join(HERE, "reports", "drc_silk.json")
        subprocess.run(["kicad-cli", "pcb", "drc", "--format", "json", "--severity-all", "-o", out, pcb_path],
                       capture_output=True)
        d = json.load(open(out))
        b = pcbnew.LoadBoard(pcb_path)
        moved = 0
        for v in d["violations"]:
            if v["type"] not in ("silk_overlap", "silk_over_copper", "silk_edge_clearance", "text_height", "text_thickness"):
                continue
            for it in v["items"]:
                item = b.GetItem(pcbnew.KIID(it["uuid"]))
                if item is None or item.GetLayer() not in (pcbnew.F_SilkS, pcbnew.B_SilkS):
                    continue
                if item.GetParentFootprint() is not None:
                    item.SetLayer(pcbnew.F_Fab if item.GetLayer() == pcbnew.F_SilkS else pcbnew.B_Fab)
                    moved += 1
                    log.append(f"round {rnd}: footprint silk of {item.GetParentFootprint().GetReference()} moved to Fab ({v['type']})")
        pcbnew.SaveBoard(pcb_path, b)
        if not moved:
            break
    open(os.path.join(HERE, "reports", "silk_log.txt"), "w").write("\n".join(log) + "\n")
    print(f"silk: {len(log)} log lines; " + "; ".join(l for l in log if "NOT PLACED" in l))


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "maze":           # finish what Freerouting left, on the routed board
        import routing
        routing.maze_stage(PCB, HERE)
        sys.exit(0)
    if len(sys.argv) > 1 and sys.argv[1] == "fixup":          # scripted fixes on the routed board (routing.fixups)
        import routing
        routing.fixup_stage(PCB, HERE)
        sys.exit(0)
    if len(sys.argv) > 1 and sys.argv[1] == "final":          # last scripted fixes after the grid router
        import routing
        routing.final_stage(PCB, HERE)
        sys.exit(0)
    if len(sys.argv) > 1 and sys.argv[1] == "antenna_top":    # run-8 board only (rule now in routing.rule_areas)
        import routing
        routing.add_top_antenna_pour_keepout(PCB)
        sys.exit(0)
    if len(sys.argv) > 1 and sys.argv[1] == "finish":
        finish(PCB)
        sys.exit(0)
    stage = sys.argv[1] if len(sys.argv) > 1 else "place"
    bb = build_place()
    os.makedirs(os.path.join(HERE, "reports"), exist_ok=True)
    if stage == "place":
        bb.save()
        dump(bb, os.path.join(HERE, "reports", "board_dump.json"))
        print("placed", len(bb.fps), "parts; dump written")
    elif stage == "route":
        import routing
        routing.run(bb, HERE, int(os.environ.get("E1_PASSES", "40")))
    elif stage == "precheck":                    # scripted copper only, for a DRC before the long router run
        import routing
        c = routing.Ctx(bb)
        routing.rule_areas(c)
        print("\n".join(routing.power_copper(c)))
        print("\n".join(routing.fanout_planes(c)))
        bb.save()
