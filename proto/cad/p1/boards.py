"""PanHalo P1 - the two boards (head board M-E01, fan board M-E02), placed from their released STEP files in proto/pcb/for_cad/
by the transforms of their outline notes (envelopes only if a STEP is missing). The Hall board M-E03 and the probe board
M-E04 are removed by brief 10.12.

Each board is: the outline at its thickness, its fixed parts at their positions and heights, its zones at their height
limits (the board job places its parts inside them), and its connectors with the mated plug and its wires bent at the
smallest radius, as separate records (so the check sees plugs against the mechanics).

Source: architecture r2 5.2 (head board M-E01), 5.3 (fan board M-E02), 3.6 (head), 3.8 and 5.5 (cables); outline notes
P1_M-E01_head-board_outline.txt, P1_M-E02_fan-board_outline.txt; board_interfaces.md "B-0 resolved".
"""
import os
import sys
from math import cos, degrees, radians, sin

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402

from bought import connectors as C  # noqa: E402
from lib import Part, box, compound, cut_all, cylinder, fuse_all, polar_xy, rot, sector  # noqa: E402
from params import P, skin_under  # noqa: E402

FOR_CAD = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "pcb", "for_cad")
O, Z = V(0, 0, 0), V(0, 0, 1)


def place(shape, x, y, z_face, mouth_deg=-90.0, under=False):
    """Put a part built in a connectors.py local frame (mouth facing -y, z away from the board) on a board face.
    mouth_deg: the direction (CAD angle, seen from above) the mouth faces. under=True: on a board's underside."""
    s = shape.mirror("XY") if under else shape
    s = s.rotate(O, Z, mouth_deg + 90.0)
    return s.translate(V(x, y, z_face))


def load_step(name, transform=None):
    """A released board STEP (proto/pcb/for_cad/<name>.step) moved into the CAD frame by transform(shape), or None.
    Each board's outline note (<name>_outline.txt) gives its transform; see the T_* functions below."""
    f = os.path.join(FOR_CAD, name + ".step")
    if os.path.exists(f):
        s = cq.importers.importStep(f).val()
        return transform(s) if transform else s
    return None


# ---- transforms from the outline notes in proto/pcb/for_cad/ (each quoted from its note)
def T_E01(s):
    """M-E01 note: board centre at STEP (37.3, 37.3); STEP z 0 = the dielectric's underside; real underside at z 50.9;
    frame +x right, +y back (= CAD). Top-face parts in the STEP stand on z 0.91 (0.09 under the real 1.0 board's top: est.)."""
    return s.translate(V(-37.3, -37.3, P["hb"]["z"][0]))


# Layout after "B-0 resolved" (pcb/board_interfaces.md, brief 10.10 item 1): all plugs on the TOP face, J7 deleted,
# notches N3 and N4 added, N1 deleted, N2 kept (unused). Board frame = CAD frame (x right, +y back), seen from above.
FB_WAGO = [   # (ref, x0, x1, y0, y1, entries face) [board_interfaces B-0 resolved]
    ("E2-J1 motor (3-pole)", 4.4, 16.3, 3.8, 16.9, "-y"),
    ("E2-J2 supply (2-pole 2060-452)", -4.05, 3.85, 5.4, 18.5, "+y"),
    ("E2-J3 thermostat (2-pole)", -14.7, -6.8, -16.6, -3.4, "+y"),
]
FB_PB = [   # (ref, circuits, mouth x, mouth y, mouth faces (CAD deg), wire bend after the plug) [B-0 resolved]
    ("E2-J4 head cable", 6, 3.8, -16.2, -90.0, "up"),       # wires rise into the head's front kidney slot
    ("E2-J5 link plug [REVIEW R-1; brief 10.13 item 1]: a 5-way plug, one wire looped cavity 2 to 3, the loop hanging down through notch N3", 5, 15.3, -9.7, -90.0, "down"),
    ("E2-J6 exhaust probe (no longer used: no plug, brief 10.12)", 2, -18.7, 0.0, 180.0, None),
]
FB_UNDER_H = 1.75     # [B-0 resolved] underside: small parts 1.75 or less on the ring r 15.5 to 24.3


def fan_board_envelope():
    f = P["fb"]
    z0, z1 = f["z"]
    plate = cylinder(f["d"] / 2, z0, z1)
    sx0, sx1, sy0, sy1 = f["slot"]
    nw, nd, na = f["notch_n2"]
    hd, hr, ha = f["holes"]
    cuts = [box(sx0, sx1, sy0, sy1, z0 - 1, z1 + 1),
            rot(box(f["d"] / 2 - nd, f["d"] / 2 + 1, -nw / 2, nw / 2, z0 - 1, z1 + 1), na),       # N2 (spare)
            box(11.4, 19.2, -30.0, -15.4, z0 - 1, z1 + 1),                                       # N3 drum cable
            box(-30.0, -24.0, -2.8, 2.8, z0 - 1, z1 + 1)]                                        # N4 exhaust cable
    cuts += [cylinder(hd / 2, z0 - 1, z1 + 1, *polar_xy(hr, a)) for a in ha]
    plate = cut_all(plate, cuts)
    top = [box(x0, x1, y0, y1, z1, z1 + f["top_max"]) for _, x0, x1, y0, y1, _ in FB_WAGO]
    for ref, n, x, y, md, _ in FB_PB:
        top.append(place(C.picoblade_header(n), x, y, z1, md))
    # underside: small parts 1.75 tall on the ring r 15.5-24.3 outside the thermostat (44-106 deg), the posts, the
    # pilaster pads and the two cable bands [B-0 resolved]; drawn as two sectors minus the post washers
    under = [sector(15.5, 24.0, z0 - FB_UNDER_H, z0, 0.5 * (106.0 + 176.0), 176.0 - 106.0),
             sector(18.2, 24.0, z0 - FB_UNDER_H, z0, 0.5 * (302.0 + 404.0), 404.0 - 302.0)]
    under = [cut_all(u, [cylinder(4.6, z0 - 3, z0 + 0.1, *polar_xy(hr, a)) for a in ha]) for u in under]
    return fuse_all(plate, top + under)


def fan_board():
    stp = os.path.exists(os.path.join(FOR_CAD, "P1_M-E02_fan-board.step")) or None
    env = fan_board_envelope()
    if stp is not None:                       # r4 (brief 10.20): every placed part drawn in its true colours (board_models.py)
        subs = board_subs("E2", P["fb"]["z"][0], fan_board_gold())
        shape = compound([s["shape"] for s in subs])
    else:
        subs, shape = [], env
    return Part("M-E02", "fan-board", "Fan board dia 50 x 1.0 at z 30.6-31.6 (layout 'B-0 resolved', not laid out again): slot, notches N2-N4, 3 holes; "
                "the 59 placed parts of the simplified build (pcb/SIMPLIFIED_BUILD.md) each drawn in true colours (green mask, ENIG ring underneath; "
                "J6 and the converters' parts are not placed and not shown, brief 10.12 / 10.20) (%s)" % ("r4 part models" if stp is not None else "ENVELOPE until pcb/for_cad/ holds its STEP"),
                "board", "PCB", "FR-4 TG170 1.0, 4 layers, ENIG, green mask", shape=shape, fixed_mass=11.1, asm_step="B4", asm_dir=(0, 0, -1),
                asm_with="fan", level="real" if stp is not None else "envelope", owner="board", subs=subs)


def fan_board_gold():
    """Visible ENIG copper of the fan board (CAD frame): the bare ring underneath (r 4.0 to 14.5, on the hat's thermal pad) and the
    plated holes' pads (dia 6.2, both faces) [outline note M-E02]. Drawn 0.035 deep into the board, so the outside does not change."""
    f = P["fb"]
    z0, z1 = f["z"]
    r0, r1 = f["pad_r"]
    d = 0.035
    pads = [cut_all(cylinder(r1, z0 - 0.01, z0 + d), [cylinder(r0, z0 - 1, z0 + 1)])]
    hd, hr, ha = f["holes"]
    for a in ha:
        x, y = polar_xy(hr, a)
        for za, zb in ((z0 - 0.01, z0 + d), (z1 - d, z1 + 0.01)):
            pads.append(cut_all(cylinder(3.1, za, zb, x, y), [cylinder(hd / 2, za - 1, zb + 1, x, y)]))
    return pads


def board_subs(board, z0, gold=()):
    """Part.subs of one board: one entry per placed part (board_models.build_board), name 'E1-U1 ESP32-C3-MINI-1-H4X'."""
    import board_models as BM
    entries, _ = BM.build_board(board, z0, 1.0, gold)
    out = []
    for e in entries:
        pieces = [(sol, c) for p, c in e["pieces"] for sol in (p.Solids() or [p])]     # every piece one solid (sub-shape colours)
        out.append(dict(name=e["name"], shape=cq.Compound.makeCompound([p for p, _ in pieces]), colour=e["colour"], pieces=pieces, info=e))
    return out


def T_E02(s):
    """M-E02 note (rev 1): STEP origin at the outline box's bottom-left = CAD (-25, -25); STEP z 0 = the board's underside,
    which is at z 30.6 in the lid."""
    return s.translate(V(-25.0, -25.0, P["fb"]["z"][0]))


def fan_board_plugs():
    """The one mated PicoBlade plug (six-wire head cable, J4) on the fan board's top face, wires bent at R 2 [B-0 resolved; brief 10.12]."""
    z1 = P["fb"]["z"][1]
    out = []
    for ref, n, x, y, md, bend in FB_PB:
        if bend is None:                     # sockets of removed functions: nothing is plugged in (brief 10.12)
            continue
        out.append(place(C.picoblade_plug(n, bend=bend, tail=2.5), x, y, z1, md))
    return Part("BP-54", "fan-board-plugs", "Mated plugs on the fan board's top face: the six-wire head cable (J4), wires bent R 2 up; the link plug (J5, "
                "PicoBlade 15134-0501 end with one wire looped cavity 2 to 3, purchase line 3b), loop down through notch N3 [REVIEW R-1]",
                "board", "BOUGHT", "Molex 51021 housings on 28 AWG", shape=compound(out), fixed_mass=0.0, asm_step="B5", asm_with="fan",
                level="envelope", owner="puck", bought=True)


# ============================================================================================ head board M-E01
HB_UNDER = [   # [arch 5.2] (ref, builder, x, y, mouth deg)
    ("E1-U1 ESP32-C3-MINI-1-H4X", "esp32", 2.3, -28.5, None),
    ("E1-J1 JST PH battery socket", "ph", 15.05, -29.8, -90.0),
    ("E1-J2 WAGO 2-pole (Jauch pack)", "wago2", -5.5, 26.15, 0.0),
    ("E1-J3 WAGO 2-pole (supply to the fan board)", "wago2", 5.5, 26.15, 180.0),
    ("E1-J4 USB-C", "usb", 0.0, 38.0, 90.0),
    ("E1-J5 PicoBlade 6 head cable (position provisional, FIT-32)", "pb6", -13.0, -28.15, 180.0),
    ("E1-BZ1 buzzer", "buzzer", 7.5, 32.9, None),
]


def head_board():
    h = P["hb"]
    z0, z1 = h["z"]
    plate = cylinder(h["d"] / 2, z0, z1)
    sw, (sr0, sr1), sang = h["slots"]
    cuts = [rot(box(sr0, sr1, -sw / 2, sw / 2, z0 - 1, z1 + 1), a) for a in sang]
    cuts += [cylinder(h["holes"] / 2, z0 - 1, z1 + 1, x, y) for x, y in P["head_posts"][0]]
    plate = cut_all(plate, cuts)
    b = {"esp32": C.esp32_c3_mini, "ph": C.ph_header, "wago2": lambda: C.wago_2060(2), "usb": C.usb_c,
         "pb6": lambda: C.picoblade_header(6), "buzzer": C.buzzer}
    under = []
    for ref, kind, x, y, md in HB_UNDER:
        s = b[kind]()
        under.append(place(s, x, y, z0, md if md is not None else -90.0, under=True))
    top = [place(C.tact_switch(), 0.0, 0.0, z1)]
    r_led, h_led, angs = P["led"]
    top += [rot(box(r_led - 0.4, r_led + 0.4, -0.8, 0.8, z1, z1 + h_led), a) for a in angs]
    top.append(box(17.6 - 3.0, 17.6 + 3.0, -5.0, 5.0, z0 - 0.8, z0))            # RT2 and TH1 with their 6 x 6 pads (0.8 under)
    env = fuse_all(plate, under + top)
    stp = os.path.exists(os.path.join(FOR_CAD, "P1_M-E01_head-board.step"))
    if stp:                                   # r4 (brief 10.20): every placed part drawn in its true colours (board_models.py)
        subs = board_subs("E1", z0)
        shape = compound([s["shape"] for s in subs])
    else:
        subs, shape = [], env
    return Part("M-E01", "head-board", "Head board dia 74.6 x 1.0 at z 50.9-51.9: the 121 placed parts of the simplified build (module, terminals, "
                "USB-C, socket, switch, 18 LEDs, the two thermistors; the buzzer, accelerometer, PH socket and other parts of removed functions are "
                "not placed and not shown, brief 10.12 / 10.20), each drawn in true colours on white mask with ENIG pads (r4, brief 10.31 item 7; black print not drawn; all 18 LEDs white, r4 parts list) (%s)" % ("r4 part models" if stp else "ENVELOPE until pcb/for_cad/ holds its STEP"),
                "board", "PCB", "FR-4 TG155 1.0, 4 layers, ENIG, white mask",
                shape=shape, fixed_mass=14.0, asm_step="C5", asm_dir=(0, 0, -1), asm_with="head-board",
                level="real" if stp else "envelope", owner="board", subs=subs)


def build(Pp=None):
    parts = [fan_board(), fan_board_plugs(), head_board()]          # the Hall board and the probe boards are removed [brief 10.12]
    return parts, {}


if __name__ == "__main__":
    parts, _ = build()
    for p in parts:
        bb = p.shape.BoundingBox()
        print("%-7s %-22s valid %s  x %.1f..%.1f y %.1f..%.1f z %.2f..%.2f" % (p.pn, p.name, p.shape.isValid(), bb.xmin, bb.xmax, bb.ymin, bb.ymax, bb.zmin, bb.zmax))
