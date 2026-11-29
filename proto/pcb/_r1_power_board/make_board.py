"""Power board M-E02 (PanHalo P1), revision C: build power_board.kicad_pcb from the netlist, place the parts,
draw the power paths by script, route the rest with Freerouting, pour ground on both layers.

Run inside the KiCad chroot after make_schematic.py and the netlist export:
    kicad-cli sch export netlist --format kicadsexpr -o power_board.net power_board.kicad_sch
    kpython make_board.py            (PANHALO_STUDY=1: place only, write reports/placement.json, no routing)

Board (proto/cad/p1/INTERFACES.md B1-B3, IF-6): a 50 mm disc with a wire notch 10 x 7 mm at 270 degrees (-y), three
3.2 mm holes at r 21 at 90, 210 and 330 degrees, all parts on the top side (JLC Economic).
Revision C: 4 copper layers (In1 solid GND, In2 GND with power islands), a slot for the motor's three leads (they come
straight up through the plate from the motor hanging under it), mounting screws from the top (part keep-out r 3.75,
board_interfaces.md PB-2).

Coordinates: positions below are in the lid's CAD frame (board centre (0, 0), x right, y towards the back of the
lid, top side up). KiCad's page has Y down, so page = (100 + x, 100 - y). The drill/place origin is the outline's
bottom-left corner (page (75, 125)), which gives INTERFACES' KiCad frame: X = x + 25, Y = y + 25.
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
import pcbnew  # noqa: E402
from kicadgen import kipcb  # noqa: E402

kipcb.PROJECT_LIBS["lib_power"] = os.path.join(HERE, "..", "lib_power", "pwr.pretty")
from kicadgen.kipcb import BoardBuilder, mm, pt  # noqa: E402

CX, CY, R_B = 100.0, 100.0, 25.0
NOTCH_HW, NOTCH_R0, NOTCH_FILLET = 5.0, 18.0, 0.5      # INTERFACES B2: 10 wide, bottom at r 18
STUDY = os.environ.get("PANHALO_STUDY") == "1"


def P(x, y):
    """CAD frame (mm) -> KiCad page (mm)."""
    return (CX + x, CY - y)


# Mounting holes (M3 from below, nylon-insert nut on top): INTERFACES B2/B3, r 21 at 90, 210, 330 degrees
HOLES = {f"H{i+1}": (round(21.0 * math.cos(math.radians(a)), 3), round(21.0 * math.sin(math.radians(a)), 3))
         for i, a in enumerate((90.0, 210.0, 330.0))}
HOLE_COPPER_R = 2.6       # 1.6 radius + 1.0 mm no copper (INTERFACES IF-6)
HOLE_PART_R = 3.75        # rev C (board_interfaces PB-2): pan-head M3 from the TOP into tapped plate holes, nylon washer OD 7
SLOT = ((11.8, -5.5), 3.0, 5.0)   # motor-lead slot: centre (CAD), width (x), length (y): r 10.3-14.6 (board_interfaces PB-1)

ROW_Y = -3.0              # pin row of the plug-in terminals J3 + J2 (their plugs reach the notch)

# ref: (x, y, rotation in degrees), CAD frame
PLACE = {}
PLACE_FILE = os.path.join(HERE, 'placement_c.py')
if os.path.exists(PLACE_FILE):
    exec(open(PLACE_FILE).read())


# ----------------------------------------------------------------------------------------------- helpers
class Copper:
    """Scripted copper on top of a BoardBuilder: locked tracks, vias, zones, rule areas, text. Positions in CAD."""

    def __init__(self, bb):
        self.bb = bb
        self.b = bb.board

    def pad(self, ref, num):
        for p in self.bb.fps[ref].Pads():
            if p.GetNumber() == str(num):
                v = p.GetPosition()
                return (pcbnew.ToMM(v.x) - CX, CY - pcbnew.ToMM(v.y))
        raise KeyError(f"{ref}.{num}")

    def net(self, name):
        return self.bb.nets[name] if name in self.bb.nets else self.bb.nets["/" + name]

    def track(self, net, pts, w, layer=pcbnew.F_Cu):
        pts = [self.pad(*p) if isinstance(p[0], str) else p for p in pts]
        for a, c in zip(pts, pts[1:]):
            t = pcbnew.PCB_TRACK(self.b)
            t.SetStart(pt(*P(*a)))
            t.SetEnd(pt(*P(*c)))
            t.SetWidth(mm(w))
            t.SetLayer(layer)
            t.SetNet(self.net(net))
            t.SetLocked(True)
            self.b.Add(t)

    def via(self, net, x, y=None, size=0.6, drill=0.3):
        if isinstance(x, str):
            x, y = self.pad(x, y)
        v = pcbnew.PCB_VIA(self.b)
        v.SetPosition(pt(*P(x, y)))
        v.SetWidth(mm(size))
        v.SetDrill(mm(drill))
        v.SetViaType(pcbnew.VIATYPE_THROUGH)
        v.SetLayerPair(pcbnew.F_Cu, pcbnew.B_Cu)
        v.SetNet(self.net(net))
        v.SetLocked(True)
        self.b.Add(v)

    def zone(self, net, layer, poly, priority=0, clearance=0.25, min_w=0.25, solid=False, name=""):
        z = pcbnew.ZONE(self.b)
        z.SetLayer(layer)
        z.SetNet(self.net(net))
        z.SetLocalClearance(mm(clearance))
        z.SetMinThickness(mm(min_w))
        z.SetPadConnection(pcbnew.ZONE_CONNECTION_FULL if solid else pcbnew.ZONE_CONNECTION_THT_THERMAL)
        z.SetThermalReliefGap(mm(0.3))
        z.SetThermalReliefSpokeWidth(mm(0.4))
        z.SetAssignedPriority(priority)
        z.SetIslandRemovalMode(pcbnew.ISLAND_REMOVAL_MODE_ALWAYS)
        if name:
            z.SetZoneName(name)
        ol = z.Outline()
        ol.NewOutline()
        for (x, y) in poly:
            ol.Append(mm(CX + x), mm(CY - y))
        self.b.Add(z)
        return z

    def keepout_circle(self, x, y, r, n=32, copper=True):
        z = pcbnew.ZONE(self.b)
        z.SetIsRuleArea(True)
        ls = pcbnew.LSET()
        ls.AddLayer(pcbnew.F_Cu)
        ls.AddLayer(pcbnew.B_Cu)
        z.SetLayerSet(ls)
        z.SetDoNotAllowTracks(copper)
        z.SetDoNotAllowVias(copper)
        z.SetDoNotAllowPads(copper)
        z.SetDoNotAllowCopperPour(copper)
        z.SetDoNotAllowFootprints(False)
        ol = z.Outline()
        ol.NewOutline()
        for i in range(n):
            a = 2 * math.pi * i / n
            ol.Append(mm(CX + x + r * math.cos(a)), mm(CY - (y + r * math.sin(a))))
        self.b.Add(z)

    def text(self, s, x, y, layer=pcbnew.F_SilkS, size=1.0, rot=0, justify=None, thick=0.15):
        t = pcbnew.PCB_TEXT(self.b)
        t.SetText(s)
        t.SetPosition(pt(*P(x, y)))
        t.SetLayer(layer)
        t.SetTextSize(pcbnew.VECTOR2I(mm(size), mm(size)))
        t.SetTextThickness(mm(thick))
        t.SetTextAngleDegrees(rot)
        if justify == "left":
            t.SetHorizJustify(pcbnew.GR_TEXT_H_ALIGN_LEFT)
        elif justify == "right":
            t.SetHorizJustify(pcbnew.GR_TEXT_H_ALIGN_RIGHT)
        if layer == pcbnew.B_SilkS:
            t.SetMirrored(True)
        self.b.Add(t)
        return t

    def silk_line(self, a, b, w=0.15, layer=pcbnew.F_SilkS):
        s = pcbnew.PCB_SHAPE(self.b, pcbnew.SHAPE_T_SEGMENT)
        s.SetStart(pt(*P(*a)))
        s.SetEnd(pt(*P(*b)))
        s.SetLayer(layer)
        s.SetWidth(mm(w))
        self.b.Add(s)


def notch_geometry():
    """Points of the outline in the CAD frame: the notch's two edges meet the circle at y = -sqrt(R^2 - hw^2)."""
    ye = -math.sqrt(R_B ** 2 - NOTCH_HW ** 2)
    return ye


def outline(bb):
    """Edge.Cuts: the long arc from the notch's right edge round the top to its left edge, the two notch sides
    and its bottom, with 0.5 mm fillets in the two inside corners (a router cutter leaves them anyway)."""
    b = bb.board
    ye = notch_geometry()
    f = NOTCH_FILLET

    def add(shape):
        shape.SetLayer(pcbnew.Edge_Cuts)
        shape.SetWidth(mm(0.1))
        b.Add(shape)

    def seg(a, c):
        s = pcbnew.PCB_SHAPE(b, pcbnew.SHAPE_T_SEGMENT)
        s.SetStart(pt(*P(*a)))
        s.SetEnd(pt(*P(*c)))
        add(s)

    def arc(a, m, c):
        s = pcbnew.PCB_SHAPE(b, pcbnew.SHAPE_T_ARC)
        s.SetArcGeometry(pt(*P(*a)), pt(*P(*m)), pt(*P(*c)))
        add(s)

    hw, y0 = NOTCH_HW, -NOTCH_R0
    arc((hw, ye), (0.0, R_B), (-hw, ye))                        # through the top
    # The notch lies below y0 (y more negative). Rev C fix: the fillets were drawn on the wrong side of y0
    # (sides up to y0 + f, a relief cut 0.5 mm INTO the board); they now round the cut's corners inside the notch.
    seg((-hw, ye), (-hw, y0 - f))                               # left side of the notch, up to the fillet
    k = f * (1 - math.cos(math.pi / 4))
    arc((-hw, y0 - f), (-hw + k, y0 - k), (-hw + f, y0))        # left inside fillet (centre (-hw + f, y0 - f))
    seg((-hw + f, y0), (hw - f, y0))                            # notch bottom
    arc((hw - f, y0), (hw - k, y0 - k), (hw, y0 - f))           # right inside fillet
    seg((hw, y0 - f), (hw, ye))                                 # right side of the notch
    # motor-lead slot: a stadium (two half circles joined by straight sides), long axis along y
    (sx, sy), sw, sl = SLOT
    rr = sw / 2
    yt, yb = sy + sl / 2 - rr, sy - sl / 2 + rr
    seg((sx - rr, yb), (sx - rr, yt))
    seg((sx + rr, yb), (sx + rr, yt))
    arc((sx - rr, yt), (sx, yt + rr), (sx + rr, yt))
    arc((sx + rr, yb), (sx, yb - rr), (sx - rr, yb))
    bb.outline = (CX - R_B, CY - R_B, CX + R_B, CY + R_B)
    b.GetDesignSettings().SetAuxOrigin(pt(CX - R_B, CY + R_B))


def board_poly(inset=0.0, n=144):
    """The outline as a polygon in the CAD frame, inset by `inset` mm (for pours)."""
    r = R_B - inset
    hw = NOTCH_HW + inset
    y0 = -NOTCH_R0 + inset                       # the notch grows into the board when the outline is inset
    ye = -math.sqrt(r * r - hw * hw)
    a_start = math.atan2(ye, hw)                 # right notch edge on the circle (about -78 deg)
    a_end = math.atan2(ye, -hw) + 2 * math.pi    # left notch edge (about 258 deg)
    pts = [(r * math.cos(a_start + (a_end - a_start) * i / n), r * math.sin(a_start + (a_end - a_start) * i / n))
           for i in range(n + 1)]
    return pts + [(-hw, y0), (hw, y0)]


def study_dump(bb, path):
    out = {"board": {"r": R_B, "notch_hw": NOTCH_HW, "notch_r0": NOTCH_R0, "hole_part_r": HOLE_PART_R, "slot": SLOT},
           "holes": HOLES, "fps": {}}
    for ref, fp in bb.fps.items():
        cy = fp.GetCourtyard(pcbnew.B_CrtYd if fp.IsFlipped() else pcbnew.F_CrtYd)
        bbx = cy.BBox() if cy.OutlineCount() else fp.GetBoundingBox(False, False)
        pads = [{"num": p.GetNumber(), "net": p.GetNetname(), "x": pcbnew.ToMM(p.GetPosition().x) - CX,
                 "y": CY - pcbnew.ToMM(p.GetPosition().y),
                 "w": pcbnew.ToMM(p.GetBoundingBox().GetWidth()), "h": pcbnew.ToMM(p.GetBoundingBox().GetHeight()),
                 "tht": p.GetAttribute() == pcbnew.PAD_ATTRIB_PTH}
                for p in fp.Pads()]
        out["fps"][ref] = {"placed": ref in PLACE or ref in HOLES, "side": "B" if fp.IsFlipped() else "F",
                           "box": [pcbnew.ToMM(bbx.GetLeft()) - CX, CY - pcbnew.ToMM(bbx.GetBottom()),
                                   pcbnew.ToMM(bbx.GetRight()) - CX, CY - pcbnew.ToMM(bbx.GetTop())],
                           "pads": pads, "value": fp.GetValue(), "rot": fp.GetOrientationDegrees()}
    json.dump(out, open(path, "w"), indent=1)


def place_all(bb):
    for ref, (x, y) in HOLES.items():
        bb.place(ref, *P(x, y), 0)
    park = 0
    for ref in sorted(bb.fps):
        if ref in PLACE:
            x, y, r = PLACE[ref][:3]
            side = PLACE[ref][3] if len(PLACE[ref]) > 3 else "F"
            bb.place(ref, *P(x, y), r, side=side)
        elif ref not in HOLES:
            bb.place(ref, 40 + (park % 12) * 6, 140 + (park // 12) * 6, 0)
            park += 1
    return park


def main():
    bb = BoardBuilder(os.path.join(HERE, "power_board.kicad_pcb"), "power_board.kicad_sch",
                      title="PanHalo P1 power board M-E02", rev="C", date="2026-11-28", company="PanHalo", layers=4)
    bb.load_netlist(os.path.join(HERE, "power_board.net"),
                    extra_fields=("LCSC", "MPN", "Manufacturer", "JLC_Tier", "LCSC_Status", "JLC_Rotation",
                                  "JLC_Offset", "Temp_Rating", "Second_Choice"))
    outline(bb)
    park = place_all(bb)
    if STUDY:
        study_dump(bb, os.path.join(HERE, "reports", "placement.json"))
        print("study: wrote reports/placement.json;", park, "parts parked")
        return
    if park:
        raise SystemExit(f"{park} parts have no position")
    import route_power  # noqa: E402  (the copper stage, kept in its own file)

    def page(x, y):
        return pt(*P(x, y))

    def cad(v):
        return (pcbnew.ToMM(v.x) - CX, CY - pcbnew.ToMM(v.y))

    def pad_xy(ref, num):
        for p_ in bb.fps[ref].Pads():
            if p_.GetNumber() == str(num):
                return cad(p_.GetPosition())
        raise KeyError(f"{ref}.{num}")

    route_power.run(bb, page, cad, pad_xy, HERE, HOLES, SLOT, board_poly)
    silk_stage(bb, page, cad, pad_xy)
    bb.save()
    bb.board.BuildConnectivity()
    print("final unconnected:", bb.board.GetConnectivity().GetUnconnectedCount(False))


def silk_areas():
    """Where labels may go: inside the outline less 0.4 mm, away from the slot, and clear of the three holes
    (r 2.2 on top, r 2.0 on the bottom)."""
    from shapely.geometry import Point, Polygon
    (sx, sy), sw, sl = SLOT
    slot = Polygon([(sx - sw / 2, sy - sl / 2), (sx + sw / 2, sy - sl / 2), (sx + sw / 2, sy + sl / 2),
                    (sx - sw / 2, sy + sl / 2)]).buffer(0.4)
    base = Polygon(board_poly(0.4)).difference(slot)
    top, bot = base, base
    for hx, hy in HOLES.values():
        top = top.difference(Point(hx, hy).buffer(2.2))       # labels may sit under the washer's rim, not the hole
        bot = bot.difference(Point(hx, hy).buffer(2.0))
    return top, bot


def silk_stage(bb, page, cad, pad_xy):
    import silk_power  # noqa: E402
    top, bot = silk_areas()
    silk_power.run(bb, page, cad, pad_xy, HERE, top, bot)


_REMOVED = []


class LoadedBoard:
    """The routed board loaded from disk, with the few BoardBuilder methods the later stages use."""
    def __init__(self, path):
        self.pcb_path = path
        self.board = pcbnew.LoadBoard(path)
        self.fps = {fp.GetReference(): fp for fp in self.board.GetFootprints()}

    def save(self):
        pcbnew.SaveBoard(self.pcb_path, self.board)

    def fill_zones(self):
        self.save()
        self.board = pcbnew.LoadBoard(self.pcb_path)
        pcbnew.ZONE_FILLER(self.board).Fill(self.board.Zones())
        self.fps = {fp.GetReference(): fp for fp in self.board.GetFootprints()}


def post_only():
    """PANHALO_E2_STAGE=post: grid router, ground anchors and labels on the routed board (no re-routing)."""
    import route_power  # noqa: E402
    bb = LoadedBoard(os.path.join(HERE, "power_board.kicad_pcb"))

    def page(x, y):
        return pt(*P(x, y))

    def cad(v):
        return (pcbnew.ToMM(v.x) - CX, CY - pcbnew.ToMM(v.y))
    # placement changes made after the routing (placement_c.py): move the part; the grid router re-joins its pads
    for ref, v in PLACE.items():
        fp = bb.fps.get(ref)
        if fp is None:
            continue
        x, y = cad(fp.GetPosition())
        if math.hypot(x - v[0], y - v[1]) > 0.01:
            fp.SetPosition(page(v[0], v[1]))
            print(f"moved {ref} from ({x:.2f}, {y:.2f}) to ({v[0]}, {v[1]})")
    bb.save()
    bb = LoadedBoard(bb.pcb_path)           # a fresh copy before the grid router removes and adds copper
    route_power.post_route(bb, page, cad, HERE, SLOT, board_poly)
    bb.save()
    # the labels in a fresh process (after many removals the Python wrappers of this board are not trusted)
    import subprocess
    env = dict(os.environ, PANHALO_E2_STAGE="silk")
    subprocess.run([sys.executable, os.path.abspath(__file__)], env=env, check=True)


def silk_only():
    """PANHALO_E2_STAGE=silk: redo only the labels on the routed board (board-level silk texts replaced)."""
    class _BB:
        pass
    import shapely.geometry  # noqa: F401  (imported before any board item is removed: see _REMOVED)
    bb = _BB()
    bb.path = os.path.join(HERE, "power_board.kicad_pcb")
    bb.board = pcbnew.LoadBoard(bb.path)
    for d in list(bb.board.GetDrawings()):
        if isinstance(d, pcbnew.PCB_TEXT) and d.GetLayer() in (pcbnew.F_SilkS, pcbnew.B_SilkS):
            bb.board.Remove(d)
            _REMOVED.append(d)     # never let Python free a removed board item (segfault in the garbage collector)

    def page(x, y):
        return pt(*P(x, y))

    def cad(v):
        return (pcbnew.ToMM(v.x) - CX, CY - pcbnew.ToMM(v.y))
    silk_stage(bb, page, cad, None)
    bb.board.Save(bb.path)
    bb.board.BuildConnectivity()
    print("labels redone; final unconnected:", bb.board.GetConnectivity().GetUnconnectedCount(False))


if __name__ == "__main__":
    if os.environ.get("PANHALO_E2_STAGE") == "silk":
        silk_only()
    elif os.environ.get("PANHALO_E2_STAGE") == "post":
        post_only()
    else:
        main()
