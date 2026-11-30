"""PanHalo P1, round r4 - the two circuit boards with a body for every PLACED part, in true colours (brief 10.20).

Sources (no board program is needed):
  * placement: proto/pcb/<board>/fab/*_cpl_jlc.csv (reference, centre x / y in the STEP frame, face, rotation);
  * part and footprint: *_bom_jlc.csv; the placed list is the simplified build (pcb/SIMPLIFIED_BUILD.md section 2):
    the CPL files hold only placed parts, so the unplaced ones (buzzer, accelerometer, PH socket J1, the fan board's
    converters U5 / U6 and their parts, J6, ...) are not drawn;
  * outlines, holes, slots: the board solid of the released STEP (proto/pcb/for_cad/*.step, read with the XCAF reader),
    its underside face extruded to the real 1.0 mm board;
  * sizes: the package drawings named in the table PKG below (datasheet or JEDEC values; R8 report; outline notes);
    every body of the released STEP that is at the right place is used as a cross-check of position and height
    (r4_checks_boards.py rows BRD-2x), not as geometry, so that every part carries its own colours.

Each placed part becomes one entry (name 'E1-U1 ESP32-C3-MINI-1-H4X', compound of its pieces, main colour, pieces with
their own colours). boards.py turns them into Part.subs; export.py writes each board as a sub-assembly.
"""
import csv
import os
import sys
from math import cos, radians, sin

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
PCB = os.path.normpath(os.path.join(HERE, "..", "..", "pcb"))
FOR_CAD = os.path.join(PCB, "for_cad")

# ---------------------------------------------------------------- colours (sRGB 0..1, alpha 1)
MASK_BLACK = (0.07, 0.07, 0.08, 1.0)     # head board until r4: matte black solder mask (brief 10.20); kept for the record
MASK_WHITE = (0.93, 0.91, 0.86, 1.0)     # head board r4: white solder mask, drawn a warm paper white (brief 10.31 item 7);
                                         # its black print is not drawn (10.27)
MASK_GREEN = (0.09, 0.40, 0.19, 1.0)     # fan board: green solder mask
GOLD = (0.85, 0.68, 0.25, 1.0)           # ENIG pads, the fan board's bare ring underneath
SILK = (0.95, 0.95, 0.95, 1.0)           # white print
CHIP = (0.11, 0.11, 0.12, 1.0)           # moulded black chip bodies
TIN = (0.78, 0.78, 0.80, 1.0)            # tinned / silver leads and terminations
CER_TAN = (0.74, 0.60, 0.40, 1.0)        # ceramic capacitors (tan / light brown)
RES_BLACK = (0.10, 0.10, 0.10, 1.0)      # thick-film resistors: black top
NTC_GREY = (0.30, 0.30, 0.32, 1.0)       # 0402 NTC thermistors (dark grey body: UNCONFIRMED)
FUSE_WHITE = (0.90, 0.89, 0.85, 1.0)     # 1206 chip fuse (white ceramic body: UNCONFIRMED)
IND_GREY = (0.28, 0.28, 0.30, 1.0)       # moulded power inductors (dark grey)
CAN = (0.82, 0.83, 0.85, 1.0)            # metal shield can / USB-C shell / switch frame
CARRIER_BLACK = (0.09, 0.09, 0.10, 1.0)  # the radio module's carrier board
WAGO_WHITE = (0.96, 0.96, 0.94, 1.0)     # WAGO 2060 housing (white)
WAGO_BUTTON = (0.85, 0.85, 0.83, 1.0)    # WAGO 2060 push buttons (white, drawn a shade darker so they read)
PICO_NATURAL = (0.93, 0.89, 0.78, 1.0)   # Molex PicoBlade housings (natural nylon)
LED_BODY = (0.96, 0.96, 0.94, 1.0)       # 0603 LED white body
LENS = {"WHITE": (0.98, 0.96, 0.80, 1.0),   # white LED: phosphor lens (pale yellow-white)
        "AMBER": (1.00, 0.72, 0.10, 1.0),   # amber: yellow-orange lens
        "RED": (0.85, 0.15, 0.15, 1.0)}     # red: clear red lens
BUTTON_BLACK = (0.08, 0.08, 0.08, 1.0)


def _box(x0, x1, y0, y1, z0, z1):
    return cq.Solid.makeBox(x1 - x0, y1 - y0, z1 - z0, V(x0, y0, z0))


def _cyl(r, z0, z1, x=0.0, y=0.0):
    return cq.Solid.makeCylinder(r, z1 - z0, V(x, y, z0))


# ---------------------------------------------------------------- package bodies, local frame: centre (0, 0), on z 0, +z away from the board
def chip2(L, W, H, body, e, end=TIN):
    """Two-terminal chip (R, C, L, fuse, LED body): body between two wrap-around terminations e long."""
    return [(_box(-L / 2 + e, L / 2 - e, -W / 2, W / 2, 0, H), body),
            (_box(-L / 2, -L / 2 + e, -W / 2, W / 2, 0, H), end), (_box(L / 2 - e, L / 2, -W / 2, W / 2, 0, H), end)]


def led0603(colour):
    L, W, H, e = 1.6, 0.8, 1.1, 0.3
    return [(_box(-L / 2 + e, L / 2 - e, -W / 2, W / 2, 0, 0.35), LED_BODY),
            (_box(-L / 2, -L / 2 + e, -W / 2, W / 2, 0, 0.35), TIN), (_box(L / 2 - e, L / 2, -W / 2, W / 2, 0, 0.35), TIN),
            (_box(-L / 2, L / 2, -W / 2, W / 2, 0.35, H), LENS[colour])]


def gull(Lb, Wb, Hb, pins, pitch, span, sides="y", lw=0.4, standoff=0.05, t=0.15, pins_b=None):
    """Moulded body Lb x Wb x Hb with gull-wing leads out of its two long sides to the total span `span`.
    pins: leads on the -y side (or the side list); pins_b: on the +y side (default the same)."""
    out = [(_box(-Lb / 2, Lb / 2, -Wb / 2, Wb / 2, standoff, Hb), CHIP)]
    pins_b = pins if pins_b is None else pins_b
    for side, n in ((-1, pins), (1, pins_b)):
        if not n:
            continue
        xs = [(i - (n - 1) / 2.0) * pitch for i in range(n)] if isinstance(n, int) else n
        for x in xs:
            y0, y1 = (Wb / 2, span / 2) if side > 0 else (-span / 2, -Wb / 2)
            out.append((_box(x - lw / 2, x + lw / 2, y0, y1, 0, t), TIN))
    return out


def nolead(L, W, H, pads_x=0, pads_y=0, pitch=0.5, pw=0.25, pl=0.35, d=0.04):
    """QFN / SON: black body (inset d at the sides) with the side pads showing as tinned strips at the edge."""
    out = [(_box(-L / 2 + d, L / 2 - d, -W / 2 + d, W / 2 - d, 0, H), CHIP)]
    for i in range(pads_y):            # pads on the +-y sides, spread along x
        c = (i - (pads_y - 1) / 2.0) * pitch
        out += [(_box(c - pw / 2, c + pw / 2, W / 2 - d, W / 2, 0, 0.2), TIN), (_box(c - pw / 2, c + pw / 2, -W / 2, -W / 2 + d, 0, 0.2), TIN)]
    for i in range(pads_x):            # pads on the +-x sides, spread along y
        c = (i - (pads_x - 1) / 2.0) * pitch
        out += [(_box(L / 2 - d, L / 2, c - pw / 2, c + pw / 2, 0, 0.2), TIN), (_box(-L / 2, -L / 2 + d, c - pw / 2, c + pw / 2, 0, 0.2), TIN)]
    return out


def sma():
    """DO-214AC (SMA) diode, SMAJ22A: body 4.3 x 2.6 x 2.2 (max 2.44), tab leads to 5.0, grey cathode band [JEDEC DO-214AC]."""
    return [(_box(-2.15, 1.55, -1.3, 1.3, 0.05, 2.2), CHIP), (_box(-2.15, -1.55, -1.3, 1.3, 2.2, 2.22), TIN),   # band drawn as a thin bar on top
            (_box(1.55, 2.15, -1.3, 1.3, 0.05, 2.2), CHIP),
            (_box(-2.5, -2.15, -0.75, 0.75, 0, 1.0), TIN), (_box(2.15, 2.5, -0.75, 0.75, 0, 1.0), TIN)]


def tact_ts1187a():
    """XKB TS-1187A 5.1 x 5.1 x 1.5 SMD tact switch: black base, steel frame on top, black round button, 4 gull legs to 7.0."""
    return [(_box(-2.55, 2.55, -2.55, 2.55, 0, 0.9), CHIP),
            (_box(-2.55, 2.55, -2.55, 2.55, 0.9, 1.1), CAN),
            (_cyl(1.3, 1.1, 1.5), BUTTON_BLACK)] + \
        [(_box(sx * 2.55 if sx > 0 else -3.5, 3.5 if sx > 0 else -2.55, sy * 1.85 - 0.35, sy * 1.85 + 0.35, 0, 0.15), TIN) for sx in (-1, 1) for sy in (-1, 1)]


def esp32_c3_mini():
    """ESP32-C3-MINI-1-H4X, 13.2 x 16.6 x 2.4 [Espressif datasheet; R8 item 7]: black carrier 0.8, shield can over the
    chip end (11.0 of the 16.6 length), antenna end bare (5.4, carrier only). Local x = the long side, antenna at -x."""
    L, W = 16.6, 13.2
    return [(_box(-L / 2, L / 2, -W / 2, W / 2, 0, 0.8), CARRIER_BLACK),
            (_box(-L / 2 + 5.6, L / 2 - 0.2, -W / 2 + 0.2, W / 2 - 0.2, 0.8, 2.4), CAN)]


def usb4105():
    """GCT USB4105-GF-A top-mount USB-C receptacle: shell 8.94 wide, 3.31 high, 7.35 deep, mouth at local -y [GCT drawing;
    outline note]. Shell is an open stadium tube (0.2 wall) for the front 6.3, closed behind; black tongue in the mouth."""
    w, h, dep, t = 8.94, 3.31, 7.35, 0.2
    r = h / 2

    def stadium(ww, hh, y0, y1):
        rr = hh / 2
        return cq.Workplane("XZ", origin=(0, 0, 0)).center(0, rr).slot2D(ww, hh).extrude(-(y1 - y0)).translate((0, y0, 0)).val()
    outer = stadium(w, h, -dep / 2, dep / 2)
    inner = stadium(w - 2 * t, h - 2 * t, -dep / 2 - 0.1, -dep / 2 + 6.3).translate(V(0, 0, t))
    shell = outer.cut(inner)
    tongue = _box(-3.35, 3.35, -dep / 2 + 0.9, -dep / 2 + 6.3, r - 0.35, r + 0.35)
    # shell stakes at the board face: inside the shell's plan outline (|x| 4.0 to 4.4, under the shell's rounded lower corners,
    # which clear them by 0.2), so the part is 8.94 wide like its shell (boards_check finding 4; stake positions UNCONFIRMED)
    legs = [_box(sx * 4.2 - 0.2, sx * 4.2 + 0.2, -0.6, 0.6, 0.0, 0.3) for sx in (-1, 1)]
    return [(shell, CAN), (tongue, CHIP)] + [(g, CAN) for g in legs]


def wago_2060(poles, entry):
    """WAGO 2060-45x SMD terminal (x pole), white housing to the released STEP's box: entries in the face `entry`
    ('-x', '+x', '-y', '+y' of the local box), one push button per pole on the far face. Returns a builder for a box."""
    def build(x0, x1, y0, y1, h):
        hs = _box(x0, x1, y0, y1, 0.0, h - 0.0)
        along_x = entry in ("-y", "+y")              # poles spread along x when the entries face y
        n = poles
        span = (x1 - x0) if along_x else (y1 - y0)
        pitch = span / n
        cuts, buttons = [], []
        for i in range(n):
            c = (x0 if along_x else y0) + pitch * (i + 0.5)
            if along_x:
                ey = y0 if entry == "-y" else y1
                hole = cq.Solid.makeCylinder(0.8, 3.0, V(c, ey - (0 if entry == "-y" else 3.0) + (0 if entry == "-y" else 0), h * 0.45), V(0, 1, 0))
                bx = (c - 1.0, c + 1.0, (y0 + y1) / 2 - 1.5, (y0 + y1) / 2 + 1.5)
            else:
                ex = x0 if entry == "-x" else x1 - 3.0
                hole = cq.Solid.makeCylinder(0.8, 3.0, V(ex, c, h * 0.45), V(1, 0, 0))
                bx = ((x0 + x1) / 2 - 1.5, (x0 + x1) / 2 + 1.5, c - 1.0, c + 1.0)
            cuts.append(hole)
            cuts.append(_box(bx[0] - 0.2, bx[1] + 0.2, bx[2] - 0.2, bx[3] + 0.2, h - 0.4, h + 0.1))
            buttons.append(_box(bx[0], bx[1], bx[2], bx[3], h - 0.4, h - 0.05))
        for c in cuts:
            hs = hs.cut(c)
        return [(hs, WAGO_WHITE)] + [(b, WAGO_BUTTON) for b in buttons]
    return build


def picoblade(mouth, vertical=False):
    """Molex PicoBlade socket to the released STEP's box: natural housing, a 0.9 deep plug cavity in the mouth face, two tinned
    solder nails at the ends. mouth: '-y' (side entry) or 'top' (vertical, plug from the far face)."""
    def build(x0, x1, y0, y1, h):
        hs = _box(x0, x1, y0, y1, 0.0, h)
        if vertical:
            long_y = (y1 - y0) > (x1 - x0)
            # the mating plug (Molex 51021, section 3.7 x 11.4 for 6 ways) enters a centred shroud: cavity = plug section
            # + 0.05 each side, 3.0 deep (boards_check finding 5; the shroud's wall thicknesses are estimates)
            if long_y:
                cav = _box(x0 + 0.2, x1 - 0.2, y0 + 0.575, y1 - 0.575, h - 3.0, h + 0.1)
                nails = [_box(x0 + 0.6, x1 - 0.6, y0, y0 + 0.4, 0, 1.2), _box(x0 + 0.6, x1 - 0.6, y1 - 0.4, y1, 0, 1.2)]
            else:
                cav = _box(x0 + 0.575, x1 - 0.575, y0 + 0.2, y1 - 0.2, h - 3.0, h + 0.1)
                nails = [_box(x0, x0 + 0.4, y0 + 0.6, y1 - 0.6, 0, 1.2), _box(x1 - 0.4, x1, y0 + 0.6, y1 - 0.6, 0, 1.2)]
        else:
            cav = _box(x0 + 1.4, x1 - 1.4, y0 - 0.1, y0 + 2.5, 0.6, h - 0.6)
            nails = [_box(x0, x0 + 0.4, (y0 + y1) / 2 - 1.0, (y0 + y1) / 2 + 1.0, 0, 1.2), _box(x1 - 0.4, x1, (y0 + y1) / 2 - 1.0, (y0 + y1) / 2 + 1.0, 0, 1.2)]
        hs = hs.cut(cav)
        for n in nails:
            hs = hs.cut(n)
        return [(hs, PICO_NATURAL)] + [(n, TIN) for n in nails]
    return build


# Package table: footprint (BOM) -> (builder of the pieces in the local frame, L x W x H as text, source)
PKG = {
    "R_0402_1005Metric": (lambda v: chip2(1.0, 0.5, 0.35, RES_BLACK, 0.25), "1.0 x 0.5 x 0.35", "EIA 0402 thick-film chip (UNIROYAL/YAGEO data sheet values, recalled)"),
    "R_0603_1608Metric": (lambda v: chip2(1.6, 0.8, 0.45, RES_BLACK, 0.3), "1.6 x 0.8 x 0.45", "EIA 0603 thick-film chip (recalled)"),
    "R_1206_3216Metric": (lambda v: chip2(3.2, 1.6, 0.55, RES_BLACK, 0.5), "3.2 x 1.6 x 0.55", "EIA 1206 chip (released STEP height 0.55)"),
    "C_0402_1005Metric": (lambda v: chip2(1.0, 0.5, 0.5, CER_TAN, 0.25), "1.0 x 0.5 x 0.5", "EIA 0402 MLCC (recalled)"),
    "C_0603_1608Metric": (lambda v: chip2(1.6, 0.8, 0.8, CER_TAN, 0.3), "1.6 x 0.8 x 0.8", "EIA 0603 MLCC (recalled)"),
    "C_0805_2012Metric": (lambda v: chip2(2.0, 1.25, 1.25, CER_TAN, 0.4), "2.0 x 1.25 x 1.25", "EIA 0805 MLCC (recalled)"),
    "C_1206_3216Metric": (lambda v: chip2(3.2, 1.6, 1.6, CER_TAN, 0.5), "3.2 x 1.6 x 1.6", "EIA 1206 MLCC 10 uF (released STEP height 1.6)"),
    "Fuse_1206_3216Metric": (lambda v: chip2(3.2, 1.6, 0.55, FUSE_WHITE, 0.5), "3.2 x 1.6 x 0.55", "1206 chip fuse (released STEP height; colour UNCONFIRMED)"),
    "L_1008_2520Metric": (lambda v: chip2(2.5, 2.0, 1.2, IND_GREY, 0.45), "2.5 x 2.0 x 1.2", "1008 power inductor (released STEP)"),
    "L_Sunlord_MWSA0603S": (lambda v: chip2(7.0, 6.6, 2.8, IND_GREY, 1.0), "7.0 x 6.6 x 2.8", "Sunlord MWSA0603S (R8 item 10: 2.8 to 3.0; STEP body 7.01 x 6.6 x 2.8)"),
    "LED_0603_1608Metric": (lambda v: led0603(v), "1.6 x 0.8 x 1.1", "0603 LED, KENTO KT-0603W/R, Everlight 19-217 (R8 item 6: height UNCONFIRMED, allow 1.1)"),
    "SOT-323_SC-70": (lambda v: gull(2.0, 1.25, 1.0, [-0.65, 0.65], 0.65, 2.1, pins_b=[0.0], lw=0.3), "2.0 x 1.25 x 1.0, leads to 2.1", "JEDEC SC-70 (SOT-323), max height 1.1"),
    "SOT-23": (lambda v: gull(2.9, 1.3, 1.1, [-0.95, 0.95], 0.95, 2.4, pins_b=[0.0]), "2.9 x 1.3 x 1.1, leads to 2.4", "JEDEC TO-236 (SOT-23)"),
    "SOT-23-6": (lambda v: gull(2.9, 1.6, 1.45, 3, 0.95, 2.8), "2.9 x 1.6 x 1.45, leads to 2.8", "SOT23-6L, USBLC6-2SC6 data sheet (A max 1.45)"),
    "SOT-23-8": (lambda v: gull(2.9, 1.6, 1.15, 4, 0.65, 2.8, lw=0.3), "2.9 x 1.6 x 1.15, leads to 2.8", "TI DCN (SOT-23-8) package drawing (INA219)"),
    "VSON-8_3.3x3.3mm_P0.65mm_NexFET": (lambda v: nolead(3.3, 3.3, 1.0, pads_y=4, pitch=0.65, pw=0.3), "3.3 x 3.3 x 1.0", "TI DQG/DNH SON 3.3 x 3.3 (CSD25402Q3A, CSD17581Q3A)"),
    "VQFN-16_3x3_BQ24075_Vias": (lambda v: nolead(3.0, 3.0, 0.8, 4, 4), "3.0 x 3.0 x 0.8", "TI RGT VQFN-16 (BQ24075)"),
    "Texas_DRC0010J_NoVias": (lambda v: nolead(3.0, 3.0, 1.0, pads_y=5, pw=0.25), "3.0 x 3.0 x 1.0", "TI DRC VSON-10 (TPS63001)"),
    "QFN-24-1EP_4x4mm_P0.5mm_EP2.7x2.7mm": (lambda v: nolead(4.0, 4.0, 0.75, 6, 6), "4.0 x 4.0 x 0.75", "JEDEC QFN-24 4 x 4 (AW9523B data sheet)"),
    "TI_RGF0040E_MCF8316A": (lambda v: nolead(5.0, 7.0, 0.9, 13, 7), "5.0 x 7.0 x 0.9", "TI RGF VQFN-40 5 x 7 (MCF8316A; STEP envelope)"),
    "TPS61088_RHL-20": (lambda v: nolead(3.5, 4.5, 0.9, 8, 2), "3.5 x 4.5 x 0.9", "TI RHL VQFN-20 3.5 x 4.5 (TPS61088; STEP envelope)"),
    "TPS2596_DDA-8": (lambda v: gull(4.9, 3.9, 1.6, 4, 1.27, 6.0), "4.9 x 3.9 x 1.6, leads to 6.0", "TI DDA HSOIC-8 (TPS2596; STEP envelope)"),
    "D_SMA": (lambda v: sma(), "4.3 x 2.6 x 2.2, leads to 5.0", "JEDEC DO-214AC (SMAJ22A)"),
    "SW_Push_1P1T_XKB_TS-1187A": (lambda v: tact_ts1187a(), "5.1 x 5.1 x 1.5, legs to 7.0", "XKB TS-1187A drawing (released STEP 7.0 x 5.1 x 1.5)"),
    "ESP32-C3-MINI-1": (lambda v: esp32_c3_mini(), "16.6 x 13.2 x 2.4", "Espressif ESP32-C3-MINI-1 datasheet (R8 item 7; outline note box)"),
    "USB_C_Receptacle_GCT_USB4105-xx-A_16P_TopMnt_Horizontal": (lambda v: usb4105(), "8.94 x 7.35 x 3.31", "GCT USB4105 drawing (outline note box)"),
}
# Largest height above the board of each package by its drawing, where it is more than the drawn (nominal) height
# (boards_check finding 7): clearances to the parts above are checked with these (r4_checks_boards BRD-60).
H_MAX = {
    "SOT-323_SC-70": 1.10,                      # JEDEC MO-203 A max
    "VQFN-16_3x3_BQ24075_Vias": 1.00,          # TI RGT A max (est.)
    "VSON-8_3.3x3.3mm_P0.65mm_NexFET": 1.05,   # TI DQG/DNH A max (est.)
    "Texas_DRC0010J_NoVias": 1.00,             # TI DRC A max
    "QFN-24-1EP_4x4mm_P0.5mm_EP2.7x2.7mm": 0.80,
    "SOT-23-8": 1.45,                          # TI DCN A max
    "SOT-23": 1.12,                            # TO-236 A max
    "LED_0603_1608Metric": 1.10,               # allowance: datasheet height UNCONFIRMED (R8 item 6)
    "L_1008_2520Metric": 1.20,                 # released STEP; datasheet max UNCONFIRMED
    "C_0603_1608Metric": 0.90,                 # EIA 0603 MLCC 0.8 +-0.1
    "C_0805_2012Metric": 1.40,                 # 0805 10 uF class, 1.25 +0.15 (est.)
    "C_1206_3216Metric": 1.80,                 # 1206 10 uF, 1.6 +0.2 (est.)
}


def h_max(fp, drawn):
    return max(drawn, H_MAX.get(fp, drawn))


# Connectors are drawn to the released STEP's box (outline notes): (builder, source)
CONN = {
    "WAGO_2060-452_998-404": "WAGO 2060-452 (released STEP box 13.1 x 7.9 x 4.5)",
    "WAGO_2060-453_998-404": "WAGO 2060-453 (released STEP envelope 11.9 x 13.1 x 4.5)",
    "Molex_PicoBlade_53398-0671_Vertical_TightCrtYd": "Molex 53398-0671 vertical (released STEP box 4.2 x 12.65 x 4.7)",
    "Molex_PicoBlade_53261-0671_TightCrtYd": "Molex 53261-0671 side entry (released STEP box)",
    "Molex_PicoBlade_53261-0571_TightCrtYd": "Molex 53261-0571 side entry (released STEP box)",
}


# ---------------------------------------------------------------- the board files
BOARDS = {
    "E1": dict(name="P1_M-E01_head-board", dir="head_board", mask=MASK_WHITE, centre=(37.3, 37.3), bom_r4=True),
    "E2": dict(name="P1_M-E02_fan-board", dir="fan_board", mask=MASK_GREEN, centre=(24.843, 25.0)),
}


def read_csv(board):
    d = os.path.join(PCB, BOARDS[board]["dir"], "fab")
    name = BOARDS[board]["name"]
    cpl = {r["Designator"]: r for r in csv.DictReader(open(os.path.join(d, name + "_cpl_jlc.csv")))}
    bom = {}
    bom_file = os.path.join(d, name + "_bom_jlc.csv")
    r4 = os.path.join(d, name + "_bom_jlc_r4.csv")
    if BOARDS[board].get("bom_r4") and os.path.exists(r4):
        bom_file = r4        # r4 parts list of the head board: all 18 LEDs white (brief 10.35 item 2; head_board/R4_PARTS_LIST_CHANGE.md)
    for r in csv.DictReader(open(bom_file)):
        for ref in r["Designator"].split(","):
            bom[ref.strip()] = dict(value=r["Comment"], fp=r["Footprint"], lcsc=r["LCSC Part #"])
    return cpl, bom


_STEP_CACHE = {}


def step_parts(board):
    """The released STEP read with the XCAF reader: {instance: (product, bbox in the STEP frame, shape)} and the board solid."""
    if board in _STEP_CACHE:
        return _STEP_CACHE[board]
    from OCP.BRepBndLib import BRepBndLib
    from OCP.Bnd import Bnd_Box
    from OCP.IFSelect import IFSelect_RetDone
    from OCP.STEPCAFControl import STEPCAFControl_Reader
    from OCP.TCollection import TCollection_ExtendedString
    from OCP.TDF import TDF_Label, TDF_LabelSequence
    from OCP.TDocStd import TDocStd_Document
    from OCP.XCAFDoc import XCAFDoc_DocumentTool, XCAFDoc_ShapeTool
    import step_readback as SR
    doc = TDocStd_Document(TCollection_ExtendedString("XmlOcaf"))
    rd = STEPCAFControl_Reader()
    rd.SetNameMode(True)
    assert rd.ReadFile(os.path.join(FOR_CAD, BOARDS[board]["name"] + ".step")) == IFSelect_RetDone
    rd.Transfer(doc)
    stool = XCAFDoc_DocumentTool.ShapeTool_s(doc.Main())
    free = TDF_LabelSequence()
    stool.GetFreeShapes(free)
    out, pcb = {}, None
    comps = TDF_LabelSequence()
    XCAFDoc_ShapeTool.GetComponents_s(free.Value(1), comps, False)
    for i in range(1, comps.Length() + 1):
        c = comps.Value(i)
        ref = TDF_Label()
        XCAFDoc_ShapeTool.GetReferredShape_s(c, ref)
        shp = XCAFDoc_ShapeTool.GetShape_s(c)
        bb = Bnd_Box()
        BRepBndLib.Add_s(shp, bb)
        inst, prod = SR._name(c), SR._name(ref)
        if prod.endswith("_PCB"):
            pcb = cq.Shape.cast(shp)
        else:
            out[inst] = (prod, bb.Get(), shp)
    _STEP_CACHE[board] = (out, pcb)
    return out, pcb


def _place(pieces, x, y, rot, bottom, z_top, z_bot):
    out = []
    for s, col in pieces:
        s = s.rotate(V(0, 0, 0), V(0, 0, 1), rot)
        if bottom:
            s = s.mirror("XY")
            s = s.translate(V(x, y, z_bot))
        else:
            s = s.translate(V(x, y, z_top))
        out.append((s, col))
    return out


def _pad_cost(pieces, pads):
    """How badly the drawn leads (tinned pieces) of a placed part miss the footprint's pads (plan view, STEP frame): the mean
    distance from each lead centre to its nearest pad plus from each pad to its nearest lead (0 = every lead on a pad)."""
    leads = [(c.x, c.y) for c in (p.Center() for p, col in pieces if col in (TIN, CAN))]
    if not leads or not pads:
        return 0.0
    d1 = sum(min(((lx - px) ** 2 + (ly - py) ** 2) ** 0.5 for px, py in pads) for lx, ly in leads) / len(leads)
    d2 = sum(min(((lx - px) ** 2 + (ly - py) ** 2) ** 0.5 for lx, ly in leads) for px, py in pads) / len(pads)
    return d1 + d2


def _bbox_xy(pieces):
    bb = cq.Compound.makeCompound([s for s, _ in pieces]).BoundingBox()
    return bb


GOLD_DEPTH = 0.035      # ENIG copper drawn 0.035 deep into the board (1 oz copper), so the outside does not change


def artwork_pads(board, z0, t=1.0):
    """The visible bare-gold mask openings of the released gerbers (board_artwork.py -> proto/pcb/for_cad/*_r4_artwork.json):
    pads of unplaced footprints, test points, mounting-hole pads, fiducials; pads under placed parts are not drawn.
    Returns prisms in the CAD frame (board centre at 0, 0) reaching GOLD_DEPTH into the board from each face."""
    import board_artwork as BA
    art = BA.load_artwork(board)
    if art is None:
        return []
    out = []
    for key, za, zb in (("gold_top", z0 + t - GOLD_DEPTH, z0 + t + 0.01), ("gold_bot", z0 - 0.01, z0 + GOLD_DEPTH)):
        for pg in art["layers"].get(key, []):
            w = cq.Wire.makePolygon([V(x, y, za) for x, y in pg["outer"]], close=True)
            hs = [cq.Wire.makePolygon([V(x, y, za) for x, y in h], close=True) for h in pg["holes"]]
            out.append(cq.Solid.extrudeLinear(cq.Face.makeFromWires(w, hs), V(0, 0, zb - za)))
    return out


def board_body(board, z0, t=1.0, pads=()):
    """The board: the released STEP's board solid (dielectric only, 0.91) -> its underside face extruded to the real thickness t.
    pads: list of solids (in the final frame) cut GOLD_DEPTH into the board and filled with gold (no change of the outside);
    all of them in one boolean (one compound tool), so that 100 pads cost about as much as one."""
    _, pcb = step_parts(board)
    faces = [f for f in pcb.Faces() if f.geomType() == "PLANE" and abs(f.normalAt().z + 1.0) < 1e-6]
    f = max(faces, key=lambda f: f.Area())
    zf = f.Center().z
    body = cq.Solid.extrudeLinear(f, V(0, 0, t)).translate(V(0, 0, z0 - zf))
    if not pads:
        return body, []
    tool = cq.Compound.makeCompound(list(pads))
    golds = [g for g in body.intersect(tool).Solids() if g.Volume() > 1e-6]
    body = body.cut(tool)
    sols = body.Solids()
    assert len(sols) == 1, "board body split into %d solids" % len(sols)
    return sols[0], golds


def build_board(board, z0, t=1.0, gold_pads=()):
    """All entries of one board in the STEP frame moved to the CAD frame: list of dict(name, pieces=[(solid, rgba)], colour,
    ref, fp, value, source, step_state, top) and the table rows. z0 = the board's underside in the CAD frame."""
    B = BOARDS[board]
    cx, cy = B["centre"]
    cpl, bom = read_csv(board)
    stp, _ = step_parts(board)
    import board_artwork as BA
    kfp = BA.kicad_footprints(board)
    turn_note = {}
    z_top, z_bot = z0 + t, z0
    entries, rows = [], []
    body, golds = board_body(board, z0, t, [g.translate(V(cx, cy, 0)) for g in list(gold_pads) + artwork_pads(board, z0, t)])
    body = body.translate(V(-cx, -cy, 0))
    golds = [g.translate(V(-cx, -cy, 0)) for g in golds]
    mask = B["mask"]
    entries.append(dict(name="%s board %s" % (board, "white mask ENIG" if board == "E1" else "green mask ENIG"), pieces=[(body, mask)] + [(g, GOLD) for g in golds],
                        colour=mask, ref="board", fp="FR-4 1.0", value="", source="released STEP board solid, extruded to 1.0", step_state="board", top=0.0))
    for ref in sorted(cpl, key=lambda r: (r.rstrip("0123456789"), int("".join(ch for ch in r if ch.isdigit()) or 0))):
        r = cpl[ref]
        x, y, rot, bottom = float(r["Mid X"]), float(r["Mid Y"]), float(r["Rotation"]), r["Layer"].lower().startswith("b")
        b = bom.get(ref, dict(value="?", fp="?", lcsc=""))
        fp, val = b["fp"], b["value"]
        s = stp.get(ref)
        state = "no body in the STEP"
        if s is not None:
            sx0, sy0, sz0, sx1, sy1, sz1 = s[1]
            ok_xy = sx0 - 0.5 < x < sx1 + 0.5 and sy0 - 0.5 < y < sy1 + 0.5
            ok_z = (sz1 > 0.9) if not bottom else (sz0 < -0.05)
            state = "STEP body at its place" if ok_xy and ok_z else "STEP body misplaced"
            if "envelope" in s[0]:
                state = "STEP placeholder (envelope box)"
        if fp in PKG:
            builder, size, src = PKG[fp]
            pieces = builder(val if fp.startswith("LED") else None)
            if fp.startswith("ESP32"):
                # outline note: x -10.90..5.70, y -35.10..-21.90 (board centre frame), antenna at -x
                pieces = _place(pieces, cx + (-10.90 + 5.70) / 2, cy + (-35.10 - 21.90) / 2, 0.0, True, z_top, z_bot)
            elif fp.startswith("USB_C"):
                # outline note: x -4.47..4.47, y 30.60..37.95, mouth at +y (local mouth at -y: turn 180)
                pieces = _place(pieces, cx, cy + (30.60 + 37.95) / 2, 180.0, True, z_top, z_bot)
            else:
                # turn: the quarter turn of the CPL rotation whose drawn leads / terminations land on the footprint's pads in the
                # released KiCad board file (boards_check finding 3: JLC rotations differ from KiCad's by 90 or 180 degrees for
                # several packages, and a body's aspect cannot tell +90 from -90 or 0 from 180)
                pads = [(px + cx, py + cy) for _, px, py, _ in kfp[ref]["pads"]] if ref in kfp else []
                best = None
                for k in range(4):
                    cand = _place(builder(val if fp.startswith("LED") else None), x, y, rot + 90.0 * k, bottom, z_top, z_bot)
                    cost = _pad_cost(cand, pads)
                    if best is None or cost < best[0] - 0.01:
                        best = (cost, k, cand)
                pieces = best[2]
                turn_note[ref] = (90.0 * best[1], round(best[0], 3))
        elif fp in CONN and s is not None:
            size, src = "released STEP box", CONN[fp]
            sx0, sy0, sz0, sx1, sy1, sz1 = s[1]
            h = (sz1 - sz0)
            if fp.startswith("WAGO"):
                entry = {("E1", "J2"): "+x", ("E1", "J3"): "-x", ("E2", "J1"): "-y", ("E2", "J2"): "+y", ("E2", "J3"): "+y"}[(board, ref)]
                poles = 3 if "453" in fp else 2
                loc = wago_2060(poles, entry)(sx0 - x, sx1 - x, sy0 - y, sy1 - y, h)
            else:
                loc = picoblade("-y", vertical="Vertical" in fp)(sx0 - x, sx1 - x, sy0 - y, sy1 - y, h)
            pieces = _place(loc, x, y, 0.0, bottom, z_top, z_bot)
            if bottom:   # the mirror turned the local box; the STEP box is in plan view already, so mirror back in z only
                pass
        else:
            raise ValueError("%s %s: no package body for footprint %s" % (board, ref, fp))
        pieces = [(p.translate(V(-cx, -cy, 0)), c) for p, c in pieces]
        top = max(p.BoundingBox().zmax for p, _ in pieces) - z_top if not bottom else z_bot - min(p.BoundingBox().zmin for p, _ in pieces)
        nm = "%s-%s %s" % (board, ref, val if not fp.startswith(("WAGO", "Molex")) else fp.split("_")[0] + " " + fp.split("_")[1])
        nm = nm.replace("/", "-").replace("_", " ")
        main = pieces[0][1]
        entries.append(dict(name=nm, pieces=pieces, colour=main, ref=ref, fp=fp, value=val, source=src, size=size, step_state=state, top=top,
                            face="bottom" if bottom else "top", xy=(x - cx, y - cy), lcsc=b.get("lcsc", ""),
                            turn=turn_note.get(ref, (None, None))[0], pad_cost=turn_note.get(ref, (None, None))[1]))
    not_placed = sorted(k for k in stp if k not in cpl)
    return entries, not_placed


def write_step(board, entries, path):
    """The board alone as a STEP: root '<board name> r4', one leaf per entry with its name and colours (pieces of a second
    colour as coloured sub-shapes)."""
    assy = assembly_node(BOARDS[board]["name"] + " r4", entries)
    import export
    export.write_assembly_step(assy, path)
    return path


def assembly_node(name, entries):
    """A cadquery Assembly: one child per entry (compound of its pieces, main colour), secondary colours as sub-shapes."""
    node = cq.Assembly(name=name)
    for e in entries:
        comp = cq.Compound.makeCompound([p for p, _ in e["pieces"]])
        child = cq.Assembly(comp, name=e["name"], color=cq.Color(*e["colour"]))
        sols = comp.Solids() if False else [p for p, _ in e["pieces"]]
        for s, c in e["pieces"]:
            if c != e["colour"]:
                child.addSubshape(s, color=cq.Color(*c))
        node.add(child, name=e["name"])
    return node


def write_r4_steps(verbose=True):
    """Write proto/pcb/for_cad/P1_M-E01_head-board_r4.step and P1_M-E02_fan-board_r4.step (each board in the CAD frame of the
    lid, as placed in the assembly), read each back with the XCAF reader and assert: every solid valid, every placed part
    there by name, each part's colour and volume as written, every colour of the pieces present in the file."""
    import re
    import boards
    import export
    import step_readback
    rows = []
    for p in (boards.head_board(), boards.fan_board()):
        board = "E1" if p.pn == "M-E01" else "E2"
        path = os.path.join(FOR_CAD, BOARDS[board]["name"] + "_r4.step")
        export.write_assembly_step(export.part_node(p, BOARDS[board]["name"] + " r4"), path)
        back = cq.importers.importStep(path).val()
        sols = back.Solids()
        n_valid = sum(1 for x in sols if x.isValid())
        res = step_readback.read(path)
        got = {r["product"]: r for r in res["parts"]}
        bad = []
        for sub in p.subs:
            r = got.get(sub["name"])
            if r is None:
                bad.append("missing " + sub["name"])
                continue
            c = r["colour"]
            if c is None or max(abs(a - b) for a, b in zip(c[:3], sub["colour"][:3])) > 0.005:
                bad.append("%s colour %s != %s" % (sub["name"], c, sub["colour"][:3]))
            v = sub["shape"].Volume()
            if abs(r["volume"] - v) > 1e-3 * v + 1e-4:
                bad.append("%s volume %.4f != %.4f" % (sub["name"], r["volume"], v))
        txt = open(path, errors="replace").read()
        cols = {tuple(round(float(v), 2) for v in m) for m in re.findall(r"COLOUR_RGB\(\s*'[^']*'\s*,\s*([0-9.E+-]+)\s*,\s*([0-9.E+-]+)\s*,\s*([0-9.E+-]+)", txt)}
        want = {tuple(round(c, 2) for c in col[:3]) for sub in p.subs for _, col in sub["pieces"]}
        # OCCT writes sRGB values; compare loosely (0.02)
        miss = [w for w in want if not any(max(abs(a - b) for a, b in zip(w, c)) <= 0.02 for c in cols)]
        if miss:
            bad.append("colours not in the file: %s" % miss)
        row = dict(board=board, file=os.path.relpath(path, PCB), size_mb=round(os.path.getsize(path) / 1e6, 2), solids=len(sols), valid=n_valid,
                   parts=len(res["parts"]), subs=len(p.subs), colours_in_file=len(cols), colours_used=len(want), problems=bad)
        rows.append(row)
        if verbose:
            print("%s: %s, %.2f MB, %d solids (%d valid), %d named parts read (%d in the model), %d colours in the file (%d used), problems %d %s" % (
                board, row["file"], row["size_mb"], row["solids"], row["valid"], row["parts"], row["subs"], row["colours_in_file"], row["colours_used"], len(bad), bad[:3]))
    return rows


def write_table(path=None):
    """proto/docs/r4/R4_board_models.md: one row per placed part of both boards (python3 board_models.py table)."""
    import boards
    from params import P
    import board_artwork as BA
    path = path or os.path.normpath(os.path.join(HERE, "..", "..", "docs", "r4", "R4_board_models.md"))
    names = {v: k for k, v in globals().items() if isinstance(v, tuple) and len(v) == 4 and k.isupper()}
    names.update({v: "LED lens " + k for k, v in LENS.items()})
    L = ["# r4 board models: every placed part of both boards (brief 10.20)", "",
         "Made by `proto/cad/p1/board_models.py` (`python3 board_models.py table`; 30 Nov 2026, round r4, after the independent check",
         "`boards_check.md`). One row per placed part of the simplified build (`proto/pcb/SIMPLIFIED_BUILD.md` section 2a; the placement",
         "files hold exactly these). Position: the placement file `*_cpl_jlc.csv` (x, y from the board centre, mm). Turn: the quarter",
         "turn of the placement file's rotation whose drawn leads land on the footprint's pads in the released KiCad board file",
         "(column 'turn': degrees added to the placement file's rotation; '-' = placed by the outline note or to the released box).",
         "Body: drawn in CadQuery from the package size in the column 'body', in true colours. 'Height' is the drawn (nominal) height",
         "above the board face; 'max' is the package drawing's largest height where it is more (used for every clearance, BRD-60).",
         "'Released STEP' says what the board program's STEP had for that part: 'at its place' (used only as a check of position",
         "and height, rows BRD-20/21), or 'placeholder (envelope box)' (replaced). Sizes marked 'recalled' or '(est.)' are standard",
         "package sizes not read from the maker's drawing here: UNCONFIRMED.", ""]
    for p, z0, title in ((boards.head_board(), P["hb"]["z"][0], "Head board M-E01 (white mask, ENIG; r4 parts list: all 18 LEDs white)"),
                         (boards.fan_board(), P["fb"]["z"][0], "Fan board M-E02 (green mask, ENIG ring underneath)")):
        b = "E1" if p.pn == "M-E01" else "E2"
        infos = [sx["info"] for sx in p.subs[1:]]
        L += ["## %s: %d placed parts" % (title, len(infos)), "",
              "| Ref | Value | Footprint | Face | x, y (mm) | Body L x W x H (mm) | Height | Max | Turn | Colours | Released STEP | Source of the size |",
              "|---|---|---|---|---|---|---|---|---|---|---|---|"]
        for i, sx in zip(infos, p.subs[1:]):
            cols = []
            for _, c in sx["pieces"]:
                n = names.get(tuple(c), "%.2f %.2f %.2f" % c[:3])
                if n not in cols:
                    cols.append(n)
            hm = h_max(i["fp"], i["top"])
            L.append("| %s | %s | %s | %s | %.2f, %.2f | %s | %.2f | %s | %s | %s | %s | %s |" % (
                i["ref"], i["value"], i["fp"], i["face"], i["xy"][0], i["xy"][1], i["size"], i["top"], ("%.2f" % hm) if hm > i["top"] + 1e-6 else "",
                "-" if i.get("turn") is None else "%+.0f" % i["turn"], ", ".join(cols), i["step_state"].replace("STEP ", ""), i["source"]))
        _, np_ = build_board(b, z0) if False else (None, sorted(set(step_parts(b)[0]) - set(read_csv(b)[0])))
        art = BA.load_artwork(b)
        st = art["stats"]
        L += ["", "In the released STEP but NOT placed (not drawn): %s." % ", ".join(np_), "",
              "Bare gold (ENIG) drawn from the released solder-mask gerbers (`board_artwork.py` -> `proto/pcb/for_cad/%s`): every mask"
              " opening that holds no pad of a placed part, %d on the top face and %d underneath (of %d and %d openings; the rest are under"
              " placed parts), inlaid %.3f deep. Every one of the %d KiCad pads falls on an opening (row BRD-34)." % (
                  os.path.basename(BA.artwork_path(b)), len(art["layers"]["gold_top"]), len(art["layers"]["gold_bot"]),
                  st["top"]["openings"], st["bot"]["openings"], GOLD_DEPTH, st["top"]["kicad_pads"] + st["bot"]["kicad_pads"]), ""]
    L += ["## Colours (sRGB 0..1)", "", "| Use | Colour |", "|---|---|"]
    for k, v in names.items():
        L.append("| %s | %.2f %.2f %.2f |" % (v, k[0], k[1], k[2]))
    L += ["", "UNCONFIRMED colours: the 1206 fuse body (white ceramic assumed), the 0402 NTC bodies (dark grey assumed), the WAGO 2060 buttons",
          "(white like the housing; drawn a shade darker so they read).", "",
          "Round r4: the head board is ordered with white solder mask and black print (brief 10.31 item 7) and its LEDs come from the",
          "r4 parts list `head_board/fab/P1_M-E01_head-board_bom_jlc_r4.csv` (all 18 white, brief 10.35 item 2); the amber and red",
          "lens colours above belong to the released list (the alternative) and are not used in the model.", "",
          "**The print (silkscreen: black on the head board, white on the fan board) is not drawn** (brief 10.27): its polygons are read from the released gerbers",
          "and kept in the artwork files (head board 505 polygons with 9600 vertices, fan board 308 with 6300), but inlaid as solids they",
          "made the head board's STEP alone 145 MB (measured, 30 Nov) and cost 90 s of booleans per build. The pads cost 4 s.", ""]
    open(path, "w").write("\n".join(L))
    return path


if __name__ == "__main__" and sys.argv[1:] == ["table"]:
    print(write_table())
if __name__ == "__main__" and sys.argv[1:] == ["step"]:
    sys.exit(0 if all(not r["problems"] and r["valid"] == r["solids"] for r in write_r4_steps()) else 1)
if __name__ == "__main__" and not sys.argv[1:]:
    import time
    for b, z0 in (("E1", 50.9), ("E2", 30.6)):
        t0 = time.time()
        es, np_ = build_board(b, z0)
        print(b, len(es) - 1, "placed parts drawn; in the STEP but not placed:", np_, "%.1f s" % (time.time() - t0))
        for e in es[1:]:
            print("  %-34s %-6s %-40s top %.2f  %s" % (e["name"][:34], e["face"], e["fp"][:40], e["top"], e["step_state"]))
