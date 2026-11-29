"""M-E02 fan board copper (called by build_board.py route; KiCad chroot). Board frame: mm from the centre, +y back.
Layers: F.Cu parts, power copper, signals, ground fill; In1.Cu solid ground plane (Freerouting drops vias to it);
In2.Cu the motor phases MOT_U/MOT_V (scripted), signals, ground fill; B.Cu ground (bare under the hat's pad, r 4-14.5),
the underside parts' signals.
Order: 1 scripted power copper (locked): phases, VBAT_SW, SW_STEPUP, +9V at the step-up; thermal vias under U2;
2 Freerouting for every other connection; 3 necks widened; 4 ground and power fills; 5 stitching vias;
6 the underside's bare-copper area (B.Mask opening r 4-14.5, every via in it left tented)."""
import math, os
import pcbnew
from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import unary_union
import fb_routing_base as RB
from fb_routing_base import Ctx, freeroute, fix_thin_tracks, remove_dangling, pad_shape, BF, P, MM

F, B, I1, I2 = pcbnew.F_Cu, pcbnew.B_Cu, pcbnew.In1_Cu, pcbnew.In2_Cu
_KEEP = RB._KEEP


def board_poly():
    import build_board
    return build_board.board_shape()


def power_copper(c):
    import fb_local
    log = []
    T = c.track
    log += fb_local.motor_phases(c)
    # ---- VBAT_SW: J2 pole 1 long pad (y 12.95-18.95) -> L1 pin 1 (top end)
    l1v = c.pxy("L1", "1")
    T("VBAT_SW", [(-2.1, 13.7), (l1v[0], 13.7), (l1v[0], l1v[1])], 2.0, F)
    log.append(f"VBAT_SW F.Cu 2.0 mm J2 pole 1 long pad -> L1 pin 1 {l1v}")
    # ---- SW_STEPUP: U2 pins 4-7 -> L1 pin 2 (bottom end)
    s4, s7 = c.pxy("U2", "4"), c.pxy("U2", "7")
    l1s = c.pxy("L1", "2")
    T("SW_STEPUP", [s4, s7], 0.3, F)
    ym = (s4[1] + s7[1]) / 2
    T("SW_STEPUP", [(s4[0] + 0.15, ym), (s4[0] + 1.3, ym)], 1.0, F)
    T("SW_STEPUP", [(s4[0] + 1.3, ym), (l1s[0] - 0.9, l1s[1]), l1s], 1.6, F)
    log.append(f"SW_STEPUP F.Cu: pins 4-7 joined, 1.0 / 1.6 mm to L1 pin 2 {l1s}")
    # ---- +9V bar at the step-up: VOUT pins 14-16 -> C12, C9, C11 (on the bar), C10
    v14, v16 = c.pxy("U2", "14"), c.pxy("U2", "16")
    T("+9V", [v14, v16], 0.3, F)
    yb = (v14[1] + v16[1]) / 2
    c11 = c.pxy("C11", "1")
    T("+9V", [(v14[0] - 0.15, yb), (c11[0], yb), c11], 0.8, F)
    T("+9V", [(c.pxy("C12", "1")[0], yb), c.pxy("C12", "1")], 0.8, F)
    T("+9V", [(c.pxy("C9", "1")[0], yb), c.pxy("C9", "1")], 0.8, F)
    T("+9V", [c11, c.pxy("C10", "1")], 0.8, F)
    # ---- thermal vias in U2's pad (tented below)
    ux, uy = -13.6, 7.5
    for dy in (-0.9, 0.0, 0.9):
        c.via("GND", (ux, uy + dy))
    log.append("3 ground vias in U2's thermal pad")
    log += u1_ground_stubs(c)
    log += fb_local.driver_right(c)
    log += fb_local.driver_left(c)
    log += fb_local.vm_feed(c)
    log += fb_local.stepup_local(c)
    log += fb_local.stepup_right(c)
    log += fb_local.stepup_left(c)
    log += fb_local.nine_volt_paths(c)
    return log


def u1_ground_stubs(c):
    """U1's ground lands (2, 4, 12, 15, 18, 26, 32, 33) joined to its thermal pad by a 0.3 mm stub across the
    0.25 mm gap, as on TI's board layout; the pad's 16 vias take them to the In1 ground plane."""
    import placement as PL
    cx, cy = PL.FIXED["U1"][:2]                       # U1 centre (placement.py)
    out = []
    for pin in ("2", "4", "12", "15", "18", "26", "32", "33"):
        x, y = c.pxy("U1", pin)
        if abs(abs(x - cx) - 2.4) < 0.05:            # a land on a long side: stub along x
            tgt = (cx + (x - cx) / abs(x - cx) * 1.6, y)
        else:                                         # a land on a short side: stub along y
            tgt = (x, cy + (y - cy) / abs(y - cy) * 2.6)
        c.track("GND", [(x, y), tgt], 0.3, F)            # Power class floor 0.3 (0.225 to the next land)
        out.append(pin)
    return [f"U1 ground lands {', '.join(out)} joined to the thermal pad (0.3 mm stubs)"]


def fills(c):
    shape = board_poly().buffer(-0.01)
    pts = list(shape.exterior.coords)[:-1]
    c.zone("GND", I1, pts, priority=0)
    c.zone("GND", F, pts, priority=0, conn="full")
    c.zone("GND", B, pts, priority=0, conn="full")
    c.zone("GND", I2, pts, priority=0, conn="thermal")
    # power fills on F.Cu over the scripted copper (priority over ground)
    def zp(net, geom, layer=F, pr=2):
        g = geom.intersection(shape)
        if g.geom_type == "Polygon":
            c.zone(net, layer, list(g.exterior.coords)[:-1], priority=pr)
    l1v = c.pxy("L1", "1")
    zp("VBAT_SW", LineString([(-2.1, 13.7), (l1v[0], 13.7), (l1v[0], l1v[1])]).buffer(1.2, cap_style=2))
    s4, s7 = c.pxy("U2", "4"), c.pxy("U2", "7")
    ym = (s4[1] + s7[1]) / 2
    l1s = c.pxy("L1", "2")
    zp("SW_STEPUP", LineString([(s4[0] + 1.3, ym), (l1s[0] - 0.9, l1s[1]), l1s]).buffer(0.9, cap_style=2))
    pass


def stitch(c, step=2.2):
    b = c.b
    b.BuildConnectivity()
    obst = []
    for t in b.GetTracks():
        w = pcbnew.ToMM(t.GetWidth()) / 2
        if t.GetClass() == "PCB_VIA":
            obst.append(Point(BF(t.GetPosition())).buffer(w + 0.4))
        else:
            obst.append(LineString([BF(t.GetStart()), BF(t.GetEnd())]).buffer(w + 0.4))
    for fp in b.GetFootprints():
        for p in fp.Pads():
            for layer in (F, B):
                if p.IsOnLayer(layer):
                    s = pad_shape(p, layer)
                    if s is not None:
                        obst.append(s.buffer(0.4))
    for z in b.Zones():
        if z.GetNetname().lstrip("/") not in ("GND",) and not z.GetIsRuleArea():
            o = z.Outline().Outline(0)
            obst.append(Polygon([BF(o.CPoint(i)) for i in range(o.PointCount())]).buffer(0.4))
    obs = unary_union(obst)
    inside = board_poly().buffer(-0.9)
    n = 0
    k = int(26 / step)
    for i in range(-k, k + 1):
        for j in range(-k, k + 1):
            x, y = i * step, j * step
            pt_ = Point(x, y)
            if not inside.contains(pt_) or obs.intersects(pt_.buffer(0.3)):
                continue
            c.via("GND", (x, y), lock=False)
            n += 1
    return n


def bare_pad_area(b):
    """B.Mask openings over r 4.0-14.5 (the hat's thermal pad), leaving every via and hole in it tented (a 0.45 mm
    radius of mask kept round each). Drawn as horizontal strips so that no polygon has a hole."""
    ring = Point(0, 0).buffer(14.5, 256).difference(Point(0, 0).buffer(4.0, 128))
    holes = []
    for t in b.GetTracks():
        if t.GetClass() == "PCB_VIA":
            holes.append(Point(BF(t.GetPosition())).buffer(pcbnew.ToMM(t.GetWidth()) / 2 + 0.15))
    for fp in b.GetFootprints():
        for p in fp.Pads():
            if p.GetAttribute() in (pcbnew.PAD_ATTRIB_PTH, pcbnew.PAD_ATTRIB_NPTH):
                holes.append(Point(BF(p.GetPosition())).buffer(pcbnew.ToMM(p.GetSizeX()) / 2 + 0.15))
            elif p.IsOnLayer(B):
                s = pad_shape(p, B)
                if s is not None:
                    holes.append(s.buffer(0.3))
    for t in b.GetTracks():                 # any B.Cu track that is not ground stays under mask
        if t.GetClass() != "PCB_VIA" and t.GetLayer() == B and not t.GetNetname().endswith("GND"):
            holes.append(LineString([BF(t.GetStart()), BF(t.GetEnd())]).buffer(pcbnew.ToMM(t.GetWidth()) / 2 + 0.15))
    area = ring.difference(unary_union(holes)) if holes else ring
    n = 0
    for k in range(-30, 30):
        strip = area.intersection(box(-15, k * 0.5, 15, (k + 1) * 0.5))
        for g in getattr(strip, "geoms", [strip]):
            if g.is_empty or g.geom_type != "Polygon" or g.area < 0.02:
                continue
            g = g.buffer(0)
            if g.geom_type != "Polygon":
                continue
            s = pcbnew.PCB_SHAPE(b, pcbnew.SHAPE_T_POLY)
            s.SetLayer(pcbnew.B_Mask)
            s.SetFilled(True)
            s.SetWidth(0)
            pts = [P(x, y) for x, y in list(g.exterior.coords)[:-1]]
            sps = pcbnew.SHAPE_POLY_SET()
            sps.NewOutline()
            for q in pts:
                sps.Append(q.x, q.y)
            s.SetPolyShape(sps)
            b.Add(s)
            n += 1
    return n, area.area


POWER_W = {"VBAT_SW": 0.3, "SW_STEPUP": 0.3, "+9V": 0.3, "9V_FUSED": 0.3, "TSTAT_OUT": 0.3, "VM": 0.3,
           "MOT_U": 0.3, "MOT_V": 0.3, "MOT_W": 0.3}   # run 3: the current paths are scripted; leftovers are light


def bare_ring_keepout(c):
    """No track on B.Cu over the hat's thermal pad (r 4.0-14.5): that copper is left without solder mask, so only
    the ground pour may be there. Vias and the pour are allowed (vias are tented)."""
    ring = Point(0, 0).buffer(14.6, 128).difference(Point(0, 0).buffer(3.9, 64))
    # two half-rings: a rule-area outline cannot carry a hole
    for half in (box(-16, -0.001, 16, 16), box(-16, -16, 16, 0.001)):
        g = ring.intersection(half)
        c.keepout([B], list(g.exterior.coords)[:-1], "bare_pad_B", tracks=True, vias=False, pour=False)


def run(bb, here, passes=40):
    import fb_maze
    c = Ctx(bb)
    reports = os.path.join(here, "reports")
    log = []
    c.b.SetLayerType(I1, pcbnew.LT_POWER)
    log += power_copper(c)
    if os.environ.get("PANHALO_FB_FANOUT", "1") == "1":
        # every ground pad gets its own via to the In1 plane before Freerouting (the DSN keeps one ground pin only)
        log += RB.fanout_planes(c, nets=("GND",), inside=board_poly().buffer(-0.75))
    bare_ring_keepout(c)
    bb.save()
    freeroute(c, os.path.join(here, "route"), passes)
    log.append(_freerouting_summary(here))
    log += fix_thin_tracks(c)
    import fb_fixups
    log += fb_fixups.fix(c.b)
    fills(c)
    bb.save()
    b = pcbnew.LoadBoard(bb.pcb_path)
    filler = pcbnew.ZONE_FILLER(b)
    filler.Fill(b.Zones())
    nd = remove_dangling(b)
    filler.Fill(b.Zones())
    b.BuildConnectivity()
    log.append(f"{nd} dangling unlocked tracks/vias removed after the fill; unconnected before the grid router: "
               f"{b.GetConnectivity().GetUnconnectedCount(False)}")
    # the grid router joins what Freerouting left (rip-up and re-route of autorouted copper)
    left = fb_maze.route_leftovers(b, P, BF, board_poly(), ["GND"], POWER_W, log, default_width=0.15, budget=300, lock=True)
    fb_maze.cleanup_dangling(b, BF, ["GND"], log)
    filler.Fill(b.Zones())
    nd = remove_dangling(b)
    filler.Fill(b.Zones())
    log.append(f"grid router: nets still in pieces {left}; {nd} dangling removed")
    pcbnew.SaveBoard(bb.pcb_path, b)
    # stitching vias, then the bare pad area
    c2 = Ctx.__new__(Ctx); c2.b = b; c2.bb = bb
    ns = stitch(c2)
    import fb_fixups
    log += fb_fixups.fix(b)
    nm, am = bare_pad_area(b)
    filler.Fill(b.Zones())
    pcbnew.SaveBoard(bb.pcb_path, b)
    b.BuildConnectivity()
    un = b.GetConnectivity().GetUnconnectedCount(False)
    log.append(f"{ns} stitching vias; bare pad area {am:.0f} mm2 in {nm} mask strips; unconnected after fill: {un}")
    open(os.path.join(reports, "routing_log.txt"), "w").write("\n".join(str(x) for x in log) + "\n")
    print("\n".join(str(x) for x in log[-6:]))


def _freerouting_summary(here):
    try:
        t = open(os.path.join(here, "route", "freerouting.log")).read()
        m = [l for l in t.splitlines() if "Auto-routing stage completed" in l]
        return "Freerouting: " + (m[-1].split("completed:", 1)[-1].strip() if m else "no summary line")
    except OSError:
        return "Freerouting: no log"


def repair(pcb_path, here):
    """After a routing run made without the ground fan-out: U1's ground stubs, a via beside every ground pad that
    has none (clear of the routed copper), then the fills again. Logged to reports/routing_log.txt."""
    b = pcbnew.LoadBoard(pcb_path)
    class _BB: pass
    bb = _BB(); bb.board = b; bb.pcb_path = pcb_path
    c = Ctx(bb)
    log = []
    have = any(t.GetNetname().endswith("GND") and t.GetClass() == "PCB_TRACK" and t.IsLocked() and
               abs(pcbnew.ToMM(t.GetWidth()) - 0.3) < 1e-3 and math.hypot(*[a - b_ for a, b_ in zip(BF(t.GetStart()), (2.7, -4.65))]) < 0.01
               for t in b.GetTracks())
    if not have:
        log += u1_ground_stubs(c)
    log += RB.fanout_planes(c, nets=("GND",), inside=board_poly().buffer(-0.75))
    filler = pcbnew.ZONE_FILLER(b)
    filler.Fill(b.Zones())
    nd = remove_dangling(b)
    filler.Fill(b.Zones())
    pcbnew.SaveBoard(pcb_path, b)
    b.BuildConnectivity()
    un = b.GetConnectivity().GetUnconnectedCount(False)
    log.append(f"repair: {nd} dangling removed; unconnected after fill: {un}")
    with open(os.path.join(here, "reports", "routing_log.txt"), "a") as f:
        f.write("\n".join(str(x) for x in log) + "\n")
    print("\n".join(str(x) for x in log[-8:]))


def in1_keepouts(b):
    """Rule areas (no tracks on In1) that keep the ground plane solid where it matters: under the driver and its
    capacitors and the bare ring (r 15.5 round the centre), under the step-up and its output capacitors, and under the
    eFuse and shunt. Signals the other layers cannot take may cross In1 elsewhere (fb_maze, run 6)."""
    for z in list(b.Zones()):                          # redrawn each time (the shapes changed in run 6)
        if z.GetIsRuleArea() and z.GetZoneName().startswith("IN1_SOLID"):
            b.Remove(z)
            _KEEP.append(z)
    class _BB: pass
    bb = _BB(); bb.board = b
    c = Ctx(bb)
    # the driver, its capacitors and pad vias; left of U1's left-hand pins (x < -3.65: logic pins only) signals may
    # use In1 (run 6, second round: SDA, SCL, HALL had no other way past the VM lane on In2)
    disc = Point(0, 0).buffer(9.0, 64).intersection(box(-3.65, -10, 10, 10))
    for i, half in enumerate((box(-10, -0.001, 10, 10), box(-10, -10, 10, 0.001))):
        g = disc.intersection(half)
        c.keepout([I1], list(g.exterior.coords)[:-1], f"IN1_SOLID_CENTRE_{i}", tracks=True, vias=False, pour=False)
    c.keepout([I1], [(-24.5, 2.0), (-5.9, 2.0), (-5.9, 13.0), (-24.5, 13.0)], "IN1_SOLID_STEPUP", tracks=True, vias=False, pour=False)
    c.keepout([I1], [(-24.5, -13.0), (-15.5, -13.0), (-15.5, -3.0), (-24.5, -3.0)], "IN1_SOLID_EFUSE", tracks=True, vias=False, pour=False)


def maze2(pcb_path, here, budget=400):
    """Second grid-router pass on a routed board: joins what is still in pieces, locking each new route so that later
    nets go round it; then the fills, dangling clean-up and the bare-ring mask strips are redone."""
    import fb_maze
    b = pcbnew.LoadBoard(pcb_path)
    for d in list(b.GetDrawings()):                   # old B.Mask strips (redrawn below)
        if d.GetLayer() == pcbnew.B_Mask and d.GetClass() == "PCB_SHAPE":
            b.Remove(d)
            _KEEP.append(d)
    log = []
    in1_keepouts(b)
    filler = pcbnew.ZONE_FILLER(b)
    filler.Fill(b.Zones())
    import time
    ripup = os.environ.get("PANHALO_FB_RIPUP", "1") == "1"
    only = os.environ.get("PANHALO_FB_NETS", "").split(",") if os.environ.get("PANHALO_FB_NETS") else None
    deadline = time.time() + float(os.environ.get("PANHALO_FB_TIME", "1e9"))
    def save(bb):                                     # saved after every joined route (a timeout loses nothing)
        pcbnew.SaveBoard(pcb_path, bb)
    left = fb_maze.route_leftovers(b, P, BF, board_poly(), ["GND"], POWER_W, log, default_width=0.15, budget=budget,
                                   lock=True, ripup=ripup, deadline=deadline, on_join=save, only=only)
    fb_maze.cleanup_dangling(b, BF, ["GND"], log)
    filler.Fill(b.Zones())
    nd = remove_dangling(b)
    nm, am = bare_pad_area(b)
    filler.Fill(b.Zones())
    pcbnew.SaveBoard(pcb_path, b)
    b.BuildConnectivity()
    log.append(f"maze2: nets still in pieces {left}; {nd} dangling removed; mask strips {nm}; unconnected after fill: "
               f"{b.GetConnectivity().GetUnconnectedCount(False)}")
    with open(os.path.join(here, "reports", "routing_log.txt"), "a") as f:
        f.write("\n".join(str(x) for x in log) + "\n")
    print("\n".join(str(x) for x in log[-3:]))


def notch_pour_keepouts(b):
    """No ground pour in the two corners where notch N4 meets the circle (the pours left slivers there)."""
    if any(z.GetIsRuleArea() and z.GetZoneName().startswith("N4_CORNER") for z in b.Zones()):
        return
    class _BB: pass
    bb = _BB(); bb.board = b
    c = Ctx(bb)
    for i, (y0, y1) in enumerate(((2.1, 3.6), (-3.6, -2.1))):
        c.keepout([F, I1, I2, B], [(-25.2, y0), (-23.3, y0), (-23.3, y1), (-25.2, y1)], f"N4_CORNER_{i}",
                  tracks=False, vias=False, pour=True)


def patch(pcb_path, here):
    """Apply fb_patches.PATCHES to the routed board, then the fix-ups, the fills and the bare-ring mask strips again."""
    import fb_patches, fb_fixups
    b = pcbnew.LoadBoard(pcb_path)
    for d in list(b.GetDrawings()):
        if d.GetLayer() == pcbnew.B_Mask and d.GetClass() == "PCB_SHAPE":
            b.Remove(d)
            _KEEP.append(d)
    log = fb_patches.apply(b, getattr(fb_patches, os.environ.get("PANHALO_FB_PATCHSET", "PATCHES")))
    notch_pour_keepouts(b)
    filler = pcbnew.ZONE_FILLER(b)
    filler.Fill(b.Zones())
    nd = remove_dangling(b)
    log += fb_fixups.fix(b)
    nm, am = bare_pad_area(b)
    filler.Fill(b.Zones())
    pcbnew.SaveBoard(pcb_path, b)
    b.BuildConnectivity()
    log.append(f"patch: {nd} dangling removed; mask strips {nm}; unconnected after fill: {b.GetConnectivity().GetUnconnectedCount(False)}")
    with open(os.path.join(here, "reports", "routing_log.txt"), "a") as f:
        f.write("\n".join(str(x) for x in log) + "\n")
    print("\n".join(str(x) for x in log[-6:]))


def gnd(pcb_path, here):
    """Ground islands to In1 by a short track and a via each (fb_gnd.py), then the fills and mask strips again."""
    import fb_gnd
    b = pcbnew.LoadBoard(pcb_path)
    for d in list(b.GetDrawings()):
        if d.GetLayer() == pcbnew.B_Mask and d.GetClass() == "PCB_SHAPE":
            b.Remove(d)
            _KEEP.append(d)
    log = []
    fb_gnd.join_islands(b, log)
    nm, am = bare_pad_area(b)
    pcbnew.ZONE_FILLER(b).Fill(b.Zones())
    pcbnew.SaveBoard(pcb_path, b)
    b.BuildConnectivity()
    log.append(f"gnd: mask strips {nm}; unconnected after fill: {b.GetConnectivity().GetUnconnectedCount(False)}")
    with open(os.path.join(here, "reports", "routing_log.txt"), "a") as f:
        f.write("\n".join(str(x) for x in log) + "\n")
    print("\n".join(str(x) for x in log))


def finish(pcb_path):
    import fb_finish
    fb_finish.finish(pcb_path)
