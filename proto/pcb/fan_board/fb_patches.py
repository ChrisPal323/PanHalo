"""Hand-drawn finishing routes after the routers (kpython build_board.py patch): the few joins the routers left, drawn
from a table checked against close-up plots (zoom.py) and then by DRC. Board frame (mm, +y back). Each entry:
  ("T", net, [(x, y), ...], width, layer)   a track;   ("V", net, (x, y))   a through via 0.6/0.3;
  ("X", net, (x, y), r)                     remove the unlocked tracks and vias of that net within r of the point."""
import os
import pcbnew
from fb_routing_base import Ctx, BF, P, MM

L = {"F": pcbnew.F_Cu, "I1": pcbnew.In1_Cu, "I2": pcbnew.In2_Cu, "B": pcbnew.B_Cu}
PATCHES = [
    # --- U1's left-hand pins (run 6 left them tangled): C24 up and 0.1 mm left; AVDD up the strip beside the NC pins
    #     to a via (the router takes it on to R16, TP8 and the isolator); C24's ground to its own via; DRV_SPEED, FG
    #     and DRV_SDA straight out to R18/R19/JP1, R20 and a via; BRAKE under R17 to its pad
    ("X", "DRV_SPEED", (-4.5, -3.0), 3.0), ("X", "FG_NFAULT", (-4.5, -4.5), 2.5), ("X", "DRV_SDA", (-4.5, -4.5), 2.5),
    ("X", "DRV_AVDD", (-4.5, -4.0), 4.5), ("X", "DRV_BRAKE", (-3.0, -7.0), 2.5),
    ("X", "HALL", (-6.2, -1.7), 1.0), ("X", "SPEED", (-6.2, -3.4), 0.9), ("X", "DRV_SCL", (-4.1, -5.3), 1.2),
    ("XL", "GND", (-4.9, -3.92), 0.5), ("XL", "GND", (-2.3, -7.92), 0.6),
    ("XL", "DRV_AVDD", (-3.8, -2.64), 0.6), ("XL", "GND", (-3.8, -1.9), 0.45),
    ("M", "C24", -4.45, -2.15, 90),
    ("T", "DRV_AVDD", [(-3.45, -2.65), (-4.3, -2.63)], 0.2, "F"),
    ("T", "DRV_AVDD", [(-3.87, -2.65), (-3.87, -0.8), (-4.25, -0.45)], 0.15, "F"), ("V", "DRV_AVDD", (-4.25, -0.45)),
    ("T", "GND", [(-4.6, -1.67), (-5.25, -1.1)], 0.3, "F"), ("V", "GND", (-5.25, -1.1)),
    ("T", "DRV_SPEED", [(-3.45, -3.15), (-5.15, -3.15), (-5.15, -2.05), (-5.45, -2.05)], 0.15, "F"),
    ("T", "DRV_SPEED", [(-6.0, -2.0), (-6.85, -1.75)], 0.15, "F"),
    ("T", "DRV_SPEED", [(-5.15, -3.15), (-5.15, -4.95), (-5.5, -4.95)], 0.15, "F"),
    ("T", "FG_NFAULT", [(-3.45, -3.65), (-4.8, -3.65), (-4.8, -5.8), (-5.6, -5.8)], 0.15, "F"),
    ("T", "DRV_SDA", [(-3.45, -4.15), (-4.4, -4.15), (-4.4, -5.9), (-4.25, -6.15)], 0.15, "F"), ("V", "DRV_SDA", (-4.25, -6.15)),
    ("T", "DRV_BRAKE", [(-1.65, -5.95), (-1.65, -6.5), (-2.2, -8.6), (-3.99, -8.6), (-3.99, -8.1)], 0.15, "F"),
    # --- the router's +9V branch to TP2 ran along the edge: removed (the grid router takes TP2 again)
    ("X", "+9V", (-17.0, 17.4), 2.6),
    # --- J3 pole 2: its front pad joined to its long pad (the two pads of one terminal pole)
    ("T", "VM", [(-8.75, -13.6), (-8.75, -8.8)], 0.5, "F"),
]
# run 6, second round (after the grid router's passes): U1's left-hand fan-out redrawn so that every pin has room.
# R19 turned round (its ground pad now faces down, to a via), R16/R17 0.3 mm lower, R17 turned round (BRAKE pad next
# to U1's pin 35, ground pad to a via); SCL and SDA each drop to a via under U1's left-hand corner (then In1/In2 by
# the grid router); FG one lane further out. The grid router then re-joins FG, AVDD, DIR, SDA and SCL.
U1L = (-6.2, -9.0, -3.45, -1.9)        # box (x0, y0, x1, y1) cleared of the nets below before redrawing
PATCHES2 = [
    ("XB", "DRV_SPEED", (-5.6, -5.5, -4.9, -3.5)), ("XB", "FG_NFAULT", U1L), ("XB", "DRV_SDA", U1L),
    ("XB", "DRV_SCL", U1L), ("XB", "DRV_AVDD", (-6.2, -9.0, -3.3, -2.9)), ("XB", "DRV_BRAKE", (-4.5, -9.0, -1.4, -5.6)),
    ("XB", "DRV_DIR", (-3.3, -8.0, -1.9, -5.6)), ("XB", "GND", (-4.5, -9.0, -2.4, -7.3)),
    ("M", "R19", -5.79, -4.43, 270), ("M", "R16", -3.4, -7.25, 0), ("M", "R17", -3.25, -8.25, 180),
    ("T", "DRV_SPEED", [(-5.15, -3.15), (-5.15, -3.92), (-5.55, -3.92)], 0.15, "F"),
    ("T", "FG_NFAULT", [(-3.45, -3.65), (-4.6, -3.65), (-4.6, -5.79), (-5.7, -5.79)], 0.15, "F"),
    ("T", "DRV_SDA", [(-3.45, -4.15), (-4.2, -4.15), (-4.2, -6.15), (-4.4, -6.35)], 0.15, "F"), ("V", "DRV_SDA", (-4.4, -6.35)),
    ("T", "DRV_SCL", [(-3.45, -4.65), (-3.85, -4.65), (-3.85, -5.85), (-3.6, -6.1)], 0.15, "F"), ("V", "DRV_SCL", (-3.6, -6.1)),
    ("T", "GND", [(-5.65, -4.94), (-5.2, -5.15)], 0.3, "F"), ("V", "GND", (-5.2, -5.15)),
    ("T", "DRV_BRAKE", [(-1.65, -5.95), (-1.65, -7.9), (-2.0, -8.25), (-2.65, -8.25)], 0.15, "F"),
    ("T", "DRV_DIR", [(-2.15, -5.95), (-2.15, -6.6), (-2.75, -7.2), (-2.89, -7.25)], 0.15, "F"),
]
PATCHES3 = [
    # the ground track from R31/R29 (underside, by U6) lost its via to the fix-ups (too close to another): a new one
    ("V", "GND", (17.65, -6.5)),
]
PATCHES4 = [
    # HALL from R15 (under the VM lane on In2) to its own via right of R15; DRV_AVDD's via 0.18 mm nearer U1 to make
    # room (its In2 lead re-drawn); SDA of U4 (INA219) down the 0.42 mm strip between U4 and C7 to a via below U4
    ("XL", "DRV_AVDD", (-4.25, -0.45), 0.05),
    ("T", "DRV_AVDD", [(-3.87, -0.8), (-4.07, -0.45)], 0.15, "F"), ("V", "DRV_AVDD", (-4.07, -0.45)),
    ("T", "DRV_AVDD", [(-4.07, -0.45), (-4.33, -0.73)], 0.15, "I2"),
    ("T", "HALL", [(-5.6, -0.4), (-4.9, -0.25)], 0.15, "F"), ("V", "HALL", (-4.9, -0.25)),
    ("T", "SDA", [(-18.6, 4.265), (-18.17, 4.265), (-18.17, 2.3), (-18.38, 1.95)], 0.15, "B"), ("V", "SDA", (-18.38, 1.82)),
]
PATCHES5 = [
    # DRC: H1's ground ring had too few thermal spokes on In2 (solid connection to the pours instead; the holes are
    # not soldered); U4's ground pin 3 reached the pour through too narrow a neck (a 0.3 mm track to its via)
    ("ZC", "H1"), ("ZC", "H2"), ("ZC", "H3"),
    ("T", "GND", [(-21.0, 4.265), (-20.22, 4.265)], 0.3, "B"),
    # U5's SDA pin (top, behind J1) was boxed in by a second 3V3 lead to U5 pin 8 (U5 also has 3V3 from C26): that
    # lead removed, SDA straight out to a via (the grid router takes it on)
    ("XB", "+3V3_SW", (9.25, 20.5, 9.45, 20.7)),
    ("T", "SDA", [(9.6, 21.0), (8.62, 20.85), (8.38, 20.77)], 0.15, "F"), ("V", "SDA", (8.38, 20.77)),
]
PATCHES6 = [
    # U4 pin 3 (ground) is joined by its own track and via: the B.Cu pour no longer reaches it through a thin neck
    ("ZC", "U4", "3", "none"),
]
PATCHES7 = [
    # schematic parity: the fall-back pads are out of the BOM in the schematic; their footprints now say so too
    ("EB", "P1"), ("EB", "P2"), ("EB", "P3"), ("EB", "P4"), ("EB", "P5"), ("EB", "P6"),
]
KEEP = []


def apply(b, patches=None):
    class _BB: pass
    bb = _BB(); bb.board = b; bb.pcb_path = None
    c = Ctx(bb)
    log = []
    for p in (patches if patches is not None else PATCHES):
        if p[0] == "M":                                      # move a footprint: ("M", ref, x, y, rot)
            _, ref, x, y, rot = p
            fp = b.FindFootprintByReference(ref)
            fp.SetPosition(P(x, y)); fp.SetOrientationDegrees(rot)
            log.append(f"patch: {ref} moved to ({x}, {y}) rot {rot}")
            continue
        if p[0] == "ZC":                     # ("ZC", ref[, pad, "none"]): pads joined solid to the zones (or not at all)
            fp = b.FindFootprintByReference(p[1])
            for pad in fp.Pads():
                if len(p) > 2 and pad.GetNumber() != p[2]:
                    continue
                mode = pcbnew.ZONE_CONNECTION_NONE if len(p) > 3 and p[3] == "none" else pcbnew.ZONE_CONNECTION_FULL
                pad.SetLocalZoneConnection(mode)
            log.append(f"patch: zone connection of {p[1:]} set")
            continue
        if p[0] == "EB":                                     # ("EB", ref): out of the BOM and the placement file
            fp = b.FindFootprintByReference(p[1])
            fp.SetExcludedFromBOM(True); fp.SetExcludedFromPosFiles(True)
            log.append(f"patch: {p[1]} excluded from BOM and placement")
            continue
        if p[0] == "XB":                                     # ("XB", net, (x0, y0, x1, y1)): all copper of net in a box
            _, net, (x0, y0, x1, y1) = p
            n = 0
            for t in list(b.GetTracks()):
                if t.GetNetname().lstrip("/") != net:
                    continue
                pts = [BF(t.GetPosition())] if t.GetClass() == "PCB_VIA" else [BF(t.GetStart()), BF(t.GetEnd())]
                if any(x0 <= px <= x1 and y0 <= py <= y1 for px, py in pts):
                    b.Remove(t); KEEP.append(t); n += 1
            log.append(f"patch: removed {n} piece(s) of {net} in box {(x0, y0, x1, y1)}")
            continue
        if p[0] in ("X", "XL"):                              # XL also removes locked (scripted) copper
            locked_ok = p[0] == "XL"
            _, net, (x, y), r = p
            n = 0
            for t in list(b.GetTracks()):
                if t.GetNetname().lstrip("/") != net or (t.IsLocked() and not locked_ok):
                    continue
                pts = [BF(t.GetPosition())] if t.GetClass() == "PCB_VIA" else [BF(t.GetStart()), BF(t.GetEnd())]
                if any((px - x) ** 2 + (py - y) ** 2 <= r * r for px, py in pts):
                    b.Remove(t); KEEP.append(t); n += 1
            log.append(f"patch: removed {n} piece(s) of {net} near ({x}, {y})")
        elif p[0] == "T":
            _, net, pts, w, lay = p
            c.track(net, pts, w, L[lay])
            log.append(f"patch: {net} {lay} {w} mm {pts}")
        elif p[0] == "V":
            c.via(p[1], p[2])
            log.append(f"patch: via {p[1]} at {p[2]}")
    return log
