"""Board-level parts that take space, and the ready-made cables with their plugs.

LOCAL FRAME of every board part: origin on the BOARD FACE the part sits on, z away from the board (a part on a
board's underside is placed with .mirror('XY') then translated). For a side-entry socket: x along the row of
contacts (centred), the MOUTH faces -y at y = 0, the body runs to +y, z 0 up to the body height.
A mated plug occupies y < 0 in front of the mouth; its wires leave at the plug's back and bend (bend='up', 'down'
in z, 'left', 'right' in x, or None) at the smallest radius of the wire.

Sources: proto/research/R8_low_profile_board_parts.md and R8_parts.csv (rows T1, T2, B1, S4, U1, SW1); architecture r2
5.2, 5.3, 5.5 (positions, zones, PLUG_ZONE 6.0); P1_r2_checks.py (plug_5p 8.75 x 3.6 x 7.6, est. from the pitch).
"""
import cadquery as cq
from cadquery import Vector as V

from . import dim

PICOBLADE_PITCH = 1.25
PB_PLUG = dict(extra_w=3.75, h=3.6, L=7.6, insert=3.2)    # plug width = (n-1) x 1.25 + 3.75; insertion depth est.
WIRE28 = dict(od=0.8, R=2.0)                               # 28 AWG ready-made cable wire: OD and smallest bend radius (arch 3.3: about 2)
WIRE22 = dict(od=1.7, R=5.0)                               # 22 AWG silicone supply wire (arch 5.2 note: 1.7) and its bend radius (est. 3 x OD)
PLUG_ZONE = 6.0                                            # [arch 5.3; archS] kept free in front of a socket's mouth

dim("WAGO 2060-45x/998-404 push-in terminal (E1-J2, E1-J3, E2-J1..J3)", "height", 4.5, "-", "datasheet", "R8 T1, T2")
dim("WAGO 2060-45x/998-404 push-in terminal (E1-J2, E1-J3, E2-J1..J3)", "2-pole footprint", "7.9 x 13.1", "-", "datasheet", "R8 T2")
dim("WAGO 2060-45x/998-404 push-in terminal (E1-J2, E1-J3, E2-J1..J3)", "3-pole footprint", "11.9 x 13.1", "-", "est. (2-pole + 4.0 pitch)", "R8 T1; arch 5.3 (11.9 x 13.1 zones)")
dim("WAGO 2060-45x/998-404 push-in terminal (E1-J2, E1-J3, E2-J1..J3)", "wire 24-18 AWG, strip 7-9 mm, entry parallel to the board", "-", "-", "datasheet", "R8 T1")
dim("Molex PicoBlade 53261-xx71 side-entry header", "body", "(n-1) x 1.25 + 6.4 long, 4.2 deep, 3.4 high", "-", "KiCad library model", "R8 S4; arch 5.3")
dim("Molex PicoBlade 51021 plug on a 15134 cable", "plug", "(n-1) x 1.25 + 3.75 wide, 3.6 high, 7.6 long", "-", "est. from the pitch", "archS plug_5p; arch 3.6")
dim("Molex PicoBlade 51021 plug on a 15134 cable", "insertion depth into the header", 3.2, "-", "UNCONFIRMED (Molex drawing)", "est.")
dim("Molex PicoBlade 51021 plug on a 15134 cable", "28 AWG wire OD / smallest bend radius", "0.8 / 2.0", "-", "est.", "arch 3.3")
dim("JST S2B-PH-SM4-TB (E1-J1)", "body incl. tabs", "7.9 x 7.6, 5.5 high", "-", "datasheet (JLC Z-height)", "R8 B1")
dim("JST PHR-2 plug on the USE pack", "housing", "5.9 x 4.5 x 6.0", "-", "UNCONFIRMED (recalled)", "R7 3.1")
dim("GCT USB4105-GF-A (E1-J4)", "body", "8.94 x 7.78, 3.31 above the board, stakes 0.95", "-", "KiCad library model", "R8 U1")
dim("TS-1187A-B-A-B (E1-SW1)", "body", "5.1 x 5.1 x 1.5", "travel 0.15-0.25 UNCONFIRMED", "datasheet", "R8 SW1; arch 3.6")
dim("ESP32-C3-MINI-1-H4X (E1-U1)", "body", "13.2 x 16.6 x 2.4", "-", "datasheet", "arch 5.2")
dim("Sunlord MWSA0603S-3R3MT (E2-L1)", "body", "7.0 x 6.6 x 3.0", "-", "datasheet", "arch 5.3")
dim("Buzzer 5 x 5 x 2 class (E1-BZ1)", "body", "5 x 5 x 2", "-", "UNCONFIRMED (part chosen at G4)", "arch 5.2")


def box(x0, x1, y0, y1, z0, z1):
    return cq.Solid.makeBox(x1 - x0, y1 - y0, z1 - z0, V(x0, y0, z0))


def wago_2060(poles=3):
    """WAGO 2060-45x/998-404 SMD push-in terminal, horizontal entry. Local: x across the poles (4.0 pitch), wire
    entries at y = 0 facing -y, body to +13.1, z 0 to 4.5. Source: R8 T1, T2; architecture 5.3."""
    w = 7.9 if poles == 2 else 11.9
    return box(-w / 2, w / 2, 0.0, 13.1, 0.0, 4.5)


def wago_wire(length=12.0, od=1.7, x=0.0):
    """A stripped wire end pushed into a WAGO entry (8 mm stripped, insulation stops at the entry); the insulated
    part runs length mm straight out to -y. Source: R8 T1 (strip 7-9 mm); architecture 3.8."""
    return box(x - od / 2, x + od / 2, -length, 0.0, 2.25 - od / 2, 2.25 + od / 2)


def picoblade_header(n):
    """Molex PicoBlade 53261-0n71 side-entry SMD header, 105 C. Mouth at y = 0 facing -y. Source: R8 S4 (KiCad model 3.40 high,
    3-pole body 8.9 x 4.2); architecture 5.3 (bodies 4.2 deep, centred on r 20.8 on the fan board)."""
    L = (n - 1) * PICOBLADE_PITCH + 6.4
    return box(-L / 2, L / 2, 0.0, 4.2, 0.0, 3.4)


def picoblade_plug(n, bend=None, tail=4.0, wire=WIRE28):
    """Mated PicoBlade plug (51021 class) in front of a 53261 header, and its flat cable bent at the smallest radius.
    bend: None (straight out to -y), 'up' / 'down' (in z), 'left' / 'right' (in x). Returns a compound.
    Source: architecture 3.6 (6-circuit plug 10.0 x 3.6), P1_r2_checks plug_5p (8.75 x 3.6 x 7.6, est.); the insertion depth
    and the bend radius are estimates (UNCONFIRMED): see INTERFACES.md item open on PLUG_ZONE."""
    w = (n - 1) * PICOBLADE_PITCH + PB_PLUG["extra_w"]
    h, L, ins = PB_PLUG["h"], PB_PLUG["L"], PB_PLUG["insert"]
    y_back = -(L - ins)
    body = box(-w / 2, w / 2, y_back, 0.0, 0.0, h)          # the inserted length (inside the header's envelope) is not drawn
    t = wire["od"]
    R = wire["R"]
    bw = n * t                                       # flat bundle width
    zc = h / 2
    parts = [body]
    if bend is None:
        parts.append(box(-bw / 2, bw / 2, y_back - tail, y_back, zc - t / 2, zc + t / 2))
    else:
        # quarter ring at the wires' smallest bend radius R (centre line), then a straight leg of length tail
        if bend in ("up", "down"):
            s = 1.0 if bend == "up" else -1.0
            zc_ax = zc + s * R                                   # bend axis along x through (y_back, zc_ax)
            ann = cq.Solid.makeCylinder(R + t / 2, bw, V(-bw / 2, y_back, zc_ax), V(1, 0, 0)).cut(
                cq.Solid.makeCylinder(R - t / 2, bw + 2, V(-bw / 2 - 1, y_back, zc_ax), V(1, 0, 0)))
            quad = box(-bw, bw, y_back - R - t, y_back, min(zc, zc_ax), max(zc, zc_ax))
            arc = ann.intersect(quad)
            zl0, zl1 = (zc_ax, zc_ax + tail) if s > 0 else (zc_ax - tail, zc_ax)
            leg = box(-bw / 2, bw / 2, y_back - R - t / 2, y_back - R + t / 2, zl0, zl1)
        else:
            s = 1.0 if bend == "right" else -1.0
            Rc = max(R, bw / 2 + 0.5)                            # a flat bundle bends in its own plane about its inner wire
            xa = s * Rc                                          # bend axis vertical through (xa, y_back)
            ann = cq.Solid.makeCylinder(Rc + bw / 2, t, V(xa, y_back, zc - t / 2), V(0, 0, 1)).cut(
                cq.Solid.makeCylinder(Rc - bw / 2, t + 2, V(xa, y_back, zc - t / 2 - 1), V(0, 0, 1)))
            xq = (xa - Rc - bw, xa) if s > 0 else (xa, xa + Rc + bw)
            quad = box(xq[0], xq[1], y_back - Rc - bw, y_back, zc - t, zc + t)
            R = Rc
            arc = ann.intersect(quad)
            x0 = xa
            leg = box(min(x0, x0 + s * tail), max(x0, x0 + s * tail), y_back - R - bw / 2, y_back - R + bw / 2, zc - t / 2, zc + t / 2)
        parts += [arc, leg]
    return cq.Compound.makeCompound(parts)


def plug_reach(n=6, wire=WIRE28):
    """How far a mated plug with its wires bent 90 deg reaches in front of the mouth (mm)."""
    return (PB_PLUG["L"] - PB_PLUG["insert"]) + wire["R"] + wire["od"] / 2


def ph_header():
    """JST S2B-PH-SM4-TB side-entry SMD header (battery, E1-J1). Mouth at y = 0 facing -y. Source: R8 B1 (7.9 x 7.6, 5.5 high)."""
    return box(-3.95, 3.95, 0.0, 7.6, 0.0, 5.5)


def ph_plug(bend=None, tail=4.0):
    """JST PHR-2 housing on the pack's leads, mated (est. insertion 2.5). Source: R7 3.1 (5.9 x 4.5 x 6.0, recalled, UNCONFIRMED)."""
    b = box(-2.95, 2.95, -(6.0 - 2.5), 0.0, 0.5, 5.0)          # inserted part inside the header envelope not drawn
    w = box(-1.0, 1.0, -(6.0 - 2.5) - tail, -(6.0 - 2.5), 2.25, 3.25)
    return cq.Compound.makeCompound([b, w])


def usb_c():
    """GCT USB4105-GF-A, top-mount on the head board's UNDERSIDE (place mirrored): 8.94 wide (x), 7.78 deep, 3.31 high; mouth at
    y = 0 facing -y (turned to +y in the head). Source: R8 U1; architecture 5.2 (x +-4.5, y 30.2 to 38.0)."""
    return box(-4.47, 4.47, 0.0, 7.78, 0.0, 3.31)


def usb_c_plug_overmould():
    """Envelope of a USB-C plug overmould up to 12.5 x 6.5 that must seat fully (architecture 3.6 [FIT-40]); local frame as usb_c,
    plug in front of the mouth."""
    return box(-6.25, 6.25, -20.0, 0.0, 1.655 - 3.25, 1.655 + 3.25)


def tact_switch():
    """TS-1187A-B-A-B 5.1 x 5.1 x 1.5 (to the plunger top). Source: R8 SW1."""
    return box(-2.55, 2.55, -2.55, 2.55, 0.0, 1.5)


def esp32_c3_mini():
    """ESP32-C3-MINI-1-H4X 13.2 x 16.6 x 2.4 (x along 16.6 with the antenna at -x). Source: architecture 5.2."""
    return box(-8.3, 8.3, -6.6, 6.6, 0.0, 2.4)


def inductor_mwsa0603():
    """Sunlord MWSA0603S-3R3MT 7.0 x 6.6 x 3.0. Source: architecture 5.3 (E2-L1)."""
    return box(-3.5, 3.5, -3.3, 3.3, 0.0, 3.0)


def buzzer():
    """SMD buzzer 5 x 5 x 2 class (UNCONFIRMED part). Source: architecture 5.2 (E1-BZ1)."""
    return box(-2.5, 2.5, -2.5, 2.5, 0.0, 2.0)


# ready-made cables [arch 2.4 BP-54, 3.3, 3.8, 5.5]: (circuits, bought length, from, to)
CABLES = {
    "head":    (6, 100.0, "E1-J5", "E2-J4"),
    "drum":    (5, 100.0, "E3-J1", "E2-J5"),
    "exhaust": (2, 100.0, "E04 exhaust J1", "E2-J6"),
    "intake":  (2, 50.0, "E04 intake J1", "E3-J2"),
    "test":    (2, 300.0, "E04 test J1", "E2-J7"),
}
SUPPLY_WIRES = (2, 140.0, "E1-J3", "E2-J2")      # [arch 3.8, 5.5] 22 AWG silicone, red and black, cut by the founder
dim("BP-54 Molex 15134 PicoBlade cables", "6-ct 100, 5-ct 100, 2-ct 100 / 50 / 300 mm, 28 AWG", "-", "-", "UNCONFIRMED part numbers and wire rating", "arch 2.4")
dim("BP-55 22 AWG silicone wire", "OD", 1.7, "-", "est.", "arch 3.5 note")


def cable_path(points, n=6, wire=WIRE28):
    """A flat ready-made cable along a polyline of 3-D points (the slack folded flat is drawn as straight runs).
    Returns (solid, length). Use for the path-length check: length <= bought length - 20 (arch 8.2)."""
    import math
    bw, t = n * wire["od"], wire["od"]
    segs, L = [], 0.0
    for a, b in zip(points[:-1], points[1:]):
        d = [b[i] - a[i] for i in range(3)]
        ln = math.sqrt(sum(c * c for c in d))
        if ln < 1e-6:
            continue
        L += ln
        segs.append(cq.Solid.makeCylinder(max(bw, t) / 2, ln, V(*a), V(*d)))
    return cq.Compound.makeCompound(segs), L
