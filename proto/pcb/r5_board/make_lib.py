#!/usr/bin/env python3
"""Board 20 (R5): the project library lib/p20.* (plain Python 3; no KiCad needed). Then: python3 make_models.py

Copied from the r4 boards (changed: the 3D model path, the library nickname, the layer of the MCF8316A's pin-1 dot):
  symbol + footprint ESP32-C3-MINI-1 (head_board, Espressif's own library), symbol MCF8316A_RGF + footprint
  TI_RGF0040E_MCF8316A (fan_board), footprint SW_Push_1P1T_XKB_TS-1187A (shared library).
Drawn here:
  symbol HY2120       pin table of the Hycon datasheet DS-HY2120-V15 section 7
  symbol PACK_PADS    three plated solder holes for the cells
  symbol MOTOR_PADS   three solder pads for the motor
  footprint USB_C_SHOUHAN_16P_CB0.8   maker's drawing in the datasheet of LCSC C2906289 (page 6)
  footprint PackHoles_3, MotorPads_3
"""
import os
import re
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
PCB = os.path.join(HERE, "..")
FP = os.path.join(HERE, "lib", "p20.pretty")
D3 = os.path.join(HERE, "lib", "3d")
os.makedirs(FP, exist_ok=True)
os.makedirs(D3, exist_ok=True)


def block(text, name):
    k = re.search(r'\(symbol "%s"' % re.escape(name), text).start()
    s, d = k, 0
    while True:
        c = text[k]
        if c == '"':
            k = text.index('"', k + 1)
        elif c == "(":
            d += 1
        elif c == ")":
            d -= 1
            if d == 0:
                return text[s:k + 1]
        k += 1


# ---------------------------------------------------------------- copied footprints and models
def take_fp(src, name, model_src, rename=None):
    t = open(os.path.join(PCB, src)).read()
    m = os.path.basename(model_src)
    shutil.copyfile(os.path.join(PCB, model_src), os.path.join(D3, m))
    t, n = re.subn(r'\(model "?[^"\s]+"?', '(model "${KIPRJMOD}/lib/3d/%s"' % m, t)
    assert n == 1, (name, n)
    open(os.path.join(FP, name + ".kicad_mod"), "w").write(t)


take_fp("head_board/lib/e1r2.pretty/ESP32-C3-MINI-1.kicad_mod", "ESP32-C3-MINI-1", "head_board/lib/3d/ESP32-C3-MINI-1.STEP")
take_fp("fan_board/lib/fb.pretty/TI_RGF0040E_MCF8316A.kicad_mod", "TI_RGF0040E_MCF8316A",
        "fan_board/lib/3d/MCF8316A_RGF0040E_envelope.step")
# its pin-1 dot touches the pad's mask opening (DRC: silk over copper): the dot goes to the Fab layer, silk.py prints a "1" there
_p = os.path.join(FP, "TI_RGF0040E_MCF8316A.kicad_mod")
_t = open(_p).read()
_a = '(fp_circle (center -3.05 -2.75) (end -2.9 -2.75) (stroke (width 0.3) (type solid)) (fill yes) (layer "F.SilkS"))'
assert _a in _t
open(_p, "w").write(_t.replace(_a, _a.replace("F.SilkS", "F.Fab")))
take_fp("lib/panhalo_p1.pretty/SW_Push_1P1T_XKB_TS-1187A.kicad_mod", "SW_Push_1P1T_XKB_TS-1187A",
        "lib/3d/SW_Push_1P1T_XKB_TS-1187A.step")

# ---------------------------------------------------------------- symbols
F = '(effects (font (size 1.27 1.27)))'
H = '(effects (font (size 1.27 1.27)) (hide yes))'


def symbol(name, ref, desc, fp, box, pins):
    """pins: (number, name, type, x, y, angle)"""
    x0, y0, x1, y1 = box
    s = [f'(symbol "{name}" (pin_names (offset 1.016)) (exclude_from_sim no) (in_bom yes) (on_board yes)',
         f'(property "Reference" "{ref}" (at {x0} {y0 + 1.27} 0) {F})',
         f'(property "Value" "{name}" (at {x0} {y1 - 1.27} 0) {F})',
         f'(property "Footprint" "{fp}" (at 0 0 0) {H})', f'(property "Datasheet" "" (at 0 0 0) {H})',
         f'(property "Description" "{desc}" (at 0 0 0) {H})',
         f'(symbol "{name}_0_1" (rectangle (start {x0} {y0}) (end {x1} {y1}) (stroke (width 0.254) (type default)) (fill (type background))))',
         f'(symbol "{name}_1_1"']
    for num, pn, typ, x, y, a in pins:
        s.append(f'(pin {typ} line (at {x} {y} {a}) (length 2.54) (name "{pn}" {F}) (number "{num}" {F}))')
    s.append("))")
    return "\n".join(s)


blocks = [
    block(open(os.path.join(PCB, "head_board/lib/e1r2.kicad_sym")).read(), "ESP32-C3-MINI-1"),
    block(open(os.path.join(PCB, "fan_board/lib/fb.kicad_sym")).read(), "MCF8316A_RGF"),
    symbol("HY2120", "U", "2-cell Li-ion protection IC, SOT-23-6 (Hycon DS-HY2120-V15 section 7)", "Package_TO_SOT_SMD:SOT-23-6",
           (-7.62, 7.62, 7.62, -7.62),
           [("5", "VDD", "power_in", -10.16, 5.08, 0), ("4", "VC", "input", -10.16, 0, 0), ("6", "VSS", "power_in", -10.16, -5.08, 0),
            ("1", "OD", "output", 10.16, 5.08, 180), ("2", "OC", "output", 10.16, 0, 180), ("3", "CS", "input", 10.16, -5.08, 180)]),
    symbol("PACK_PADS", "BT", "Solder holes for two Li-ion cells in series, or a 2S pack with a middle wire", "p20:PackHoles_3",
           (-7.62, 5.08, 5.08, -5.08),
           [("1", "MINUS", "passive", 7.62, 2.54, 180), ("2", "MIDDLE", "passive", 7.62, 0, 180), ("3", "PLUS", "passive", 7.62, -2.54, 180)]),
    symbol("MOTOR_PADS", "J", "Three solder pads for the motor leads, any order", "p20:MotorPads_3", (-5.08, 5.08, 5.08, -5.08),
           [("1", "U", "passive", 7.62, 2.54, 180), ("2", "V", "passive", 7.62, 0, 180), ("3", "W", "passive", 7.62, -2.54, 180)]),
]
with open(os.path.join(HERE, "lib", "p20.kicad_sym"), "w") as f:
    f.write('(kicad_symbol_lib (version 20241209) (generator "make_lib") (generator_version "9.0")\n' + "\n".join(blocks) + "\n)\n")


# ---------------------------------------------------------------- drawn footprints
def head(name, descr, attr):
    return [f'(footprint "{name}" (version 20241229) (generator "make_lib") (generator_version "9.0") (layer "F.Cu")',
            f'(descr "{descr}")', f'(attr {attr})']


def txt(kind, s, x, y, layer, size=1.0):
    e = f'(effects (font (size {size} {size}) (thickness {0.15 * size:.3g})))'
    if kind == "user":
        return f'(fp_text user "{s}" (at {x} {y} 0) (layer "{layer}") {e})'
    return f'(property "{kind}" "{s}" (at {x} {y} 0) (layer "{layer}") {e})'


def line(x0, y0, x1, y1, layer, w):
    return f'(fp_line (start {x0} {y0}) (end {x1} {y1}) (stroke (width {w}) (type solid)) (layer "{layer}"))'


def rect(x0, y0, x1, y1, layer, w):
    return [line(x0, y0, x1, y0, layer, w), line(x1, y0, x1, y1, layer, w), line(x1, y1, x0, y1, layer, w), line(x0, y1, x0, y0, layer, w)]


def poly(pts, layer, w):
    return [line(*a, *b, layer, w) for a, b in zip(pts, pts[1:] + pts[:1])]


def pad(n, x, y, w, h, shape="roundrect", paste=True):
    rr = " (roundrect_rratio 0.15)" if shape == "roundrect" else ""
    layers = '"F.Cu" "F.Mask"' + (' "F.Paste"' if paste else "")
    return f'(pad "{n}" smd {shape} (at {x} {y}) (size {w} {h}) (layers {layers}){rr})'


def model(name):
    return f'(model "${{KIPRJMOD}}/lib/3d/{name}" (offset (xyz 0 0 0)) (scale (xyz 1 1 1)) (rotate (xyz 0 0 0)))'


def save(name, lines):
    open(os.path.join(FP, name + ".kicad_mod"), "w").write("\n".join(lines) + "\n)\n")


# USB socket. Origin = middle of the mouth (front edge of the shell); +y = towards the plug. Drawing dimensions
# (mm from the front pegs, which are 2.10 behind the mouth): rear pegs 4.00, board edge 4.60, pads 4.70 to 5.70,
# notch 9.24 wide, pegs 11.24 apart, slots 0.60 x 1.40 (rear), shell 8.94 x 6.50 long x 3.16 tall, 0.80 below
# the board's top. Revision 4: the 16 lands are at the maker's own place, 4.70 to 5.70; the lead (tip at 5.10) lies on
# 0.40 of land as the maker draws it. CHANGED against the maker, and kept from revision 3: the board edge (end of the
# notch) is at 4.50, not 4.60, because the lid's printed parts are made for it. Copper to the routed edge is then 0.20
# for these 16 lands only (JLC's limit; the maker has 0.10); everywhere else the house rule of 0.30 holds
# (rule "USB socket lands ..." in setup_project.py).
# The front pegs stand outside this round board: no pads; the board is cut back there (see fixed_geometry.py).
Y = lambda v: round(-(2.10 + v), 3)
n = "USB_C_SHOUHAN_16P_CB0.8"
o = head(n, "USB-C 16 pin receptacle, sunk 0.8, SHOU HAN TYPE-C 16P CB0.8 073 (LCSC C2906289); origin at the mouth, +y to the plug; front pegs not used", "smd")
o += [txt("Reference", "J**", 0, -9.4, "F.SilkS"), txt("Value", n, 0, 1.6, "F.Fab")]
yc = Y(5.20)
wide = [(-3.20, "A1", "B12"), (-2.40, "A4", "B9"), (2.40, "B4", "A9"), (3.20, "B1", "A12")]
for x, a, b in wide:                       # 0.60 wide land for two leads: two touching pads 0.30 wide on the same net
    o += [pad(a, round(x - 0.15, 3), yc, 0.30, 1.0, "rect"), pad(b, round(x + 0.15, 3), yc, 0.30, 1.0, "rect")]
for x, a in ((-1.75, "B8"), (-1.25, "A5"), (-0.75, "B7"), (-0.25, "A6"), (0.25, "A7"), (0.75, "B6"), (1.25, "A8"), (1.75, "B5")):
    o.append(pad(a, x, yc, 0.30, 1.0, "rect"))
for x in (-5.62, 5.62):
    o.append(f'(pad "S1" thru_hole oval (at {x} {Y(4.0)}) (size 1.1 1.9) (drill oval 0.6 1.4) (layers "*.Cu" "*.Mask" "F.Paste"))')
o += rect(-4.47, -6.5, 4.47, 0, "F.Fab", 0.1)
o += [line(-4.62, Y(4.5), 4.62, Y(4.5), "Dwgs.User", 0.1), line(-4.62, Y(4.5), -4.62, 0, "Dwgs.User", 0.1), line(4.62, Y(4.5), 4.62, 0, "Dwgs.User", 0.1)]
o += [line(-6.4, -7.3, -6.4, -5.2, "F.SilkS", 0.15), line(6.4, -7.3, 6.4, -5.2, "F.SilkS", 0.15)]
o += poly([(-6.42, -8.15), (6.42, -8.15), (6.42, -4.9), (6.1, -4.9), (6.1, 0.25), (-6.1, 0.25), (-6.1, -4.9), (-6.42, -4.9)], "F.CrtYd", 0.05)
o += [txt("user", "BOARD EDGE", 0, -5.6, "Dwgs.User", 0.6), model("USB_C_SHOUHAN_16P_CB0.8.step")]
save(n, o)

# Pack holes: three plated holes 1.7 for wires up to AWG 20 (the middle one takes two AWG 22 wires twisted together).
# The wires come up from below, behind the cells, and are soldered on top. Minus and plus sit right of the USB socket, 5.1 apart,
# the middle wire left of it: no solder bridge between neighbours. Origin = the middle of the board's back, 36.4 from the axis.
# Revision 4: local pad clearance 0.50 on all layers. These pads carry the cell nets before fuse and protector and are soldered by
# hand; no other net's copper (pour, plane, track, via) may come closer. routing.py keeps the router and the vias out as well.
CELL_PAD_CLEARANCE = 0.5
n = "PackHoles_3"
o = head(n, "Plated solder holes for the cells: 1 = minus, 2 = middle, 3 = plus; wires from below", "through_hole exclude_from_pos_files exclude_from_bom")
o += [txt("Reference", "BT**", 0, 3.2, "F.Fab"), txt("Value", n, 0, 4.6, "F.Fab")]
for num, x, y in (("1", 5.9, 0), ("2", -6.8, 0), ("3", 11.0, 0.2)):
    o.append(f'(pad "{num}" thru_hole circle (at {x} {y}) (size 2.6 2.6) (drill 1.7) (layers "*.Cu" "*.Mask") (clearance {CELL_PAD_CLEARANCE}) (padstack (mode front_inner_back) (layer "Inner" (shape circle) (size 2.4 2.4)) (layer "B.Cu" (shape circle) (size 2.4 2.4))))')
    o.append(f'(fp_circle (center {x} {y}) (end {x + 0.85} {y}) (stroke (width 0.1) (type solid)) (fill no) (layer "F.Fab"))')
    o.append(f'(fp_circle (center {x} {y}) (end {x + 1.5} {y}) (stroke (width 0.05) (type solid)) (fill no) (layer "F.CrtYd"))')
o.append(line(8.45, -1.5, 8.45, 1.5, "F.SilkS", 0.2))            # printed line between minus and plus
save(n, o)

# Motor pads: three lands 1.4 (along the edge) x 2.0 (towards the middle), pitch 2.0 (narrow: LEDs stand on both sides)
n = "MotorPads_3"
o = head(n, "Solder pads for the three motor leads", "smd exclude_from_pos_files exclude_from_bom allow_missing_courtyard")
o += [txt("Reference", "J**", 0, 2.4, "F.Fab"), txt("Value", n, 0, 3.6, "F.Fab")]
for i, num in enumerate("123"):
    o.append(pad(num, round((i - 1) * 2.0, 2), 0, 1.4, 2.0, paste=False))
o += rect(-2.95, -1.15, 2.95, 1.15, "F.CrtYd", 0.05) + rect(-2.7, -1.0, 2.7, 1.0, "F.Fab", 0.1)
save(n, o)
for old in ("PackPads_4",):
    if os.path.exists(os.path.join(FP, old + ".kicad_mod")):
        os.remove(os.path.join(FP, old + ".kicad_mod"))
print("library written:", sorted(os.listdir(FP)))
