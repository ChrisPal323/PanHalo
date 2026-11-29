#!/usr/bin/env python3
"""Fan board M-E02: project library lib/fb.* (plain Python 3).   python3 make_lib.py ; then python3 make_models.py

Footprints written here and where each comes from (pad-by-pad review: reports/footprint_review.md):
- TI_RGF0040E_MCF8316A: NEW, drawn from TI's RGF0040E land-pattern and stencil drawings (datasheet SLLSFI0C rev C,
  drawing 4224999/B, read from a copy of the datasheet: pages 165-167) in TI's orientation: body 5.0 mm along x,
  7.0 mm along y, pin 1 at the top of the LEFT LONG side; 1-12 down the left, 13-20 left to right along the bottom,
  21-32 up the right, 33-40 right to left along the top. Lands 0.6 x 0.25, rows 4.8 / 6.8 apart, thermal land
  3.7 x 5.7 with TI's 16 via positions (drill 0.30 instead of TI's 0.20, JLC's standard via), 12 paste windows on
  TI's 1.25 x 1.35 grid trimmed to 0.95 x 1.05 so that no window touches a via hole. The first revision's
  footprint (pwr.pretty/PWR_TI_RGF0040_...) is mis-numbered and is NOT used [brief 10.8 item 4, R10 2.3].
- WAGO_2060-452_998-404: copied from the head board's library (land of three agreeing GitHub footprints, wire
  entry at +x where the long pads are; WAGO's own STEP model).
- WAGO_2060-453_998-404: the same land per pole, three poles at 4.0 mm (R8: body 11.9 x 13.1 x 4.5); envelope model.
- TPS61088_RHL-20, TPS2596_DDA-8: KiCad library land patterns (Texas_VQFN-RHL-20, TI_SO-PowerPAD-8) as copied by
  the first revision (envelope 3D models, no change to any pad).
- Pad_2x3mm (fall-back pads), MountingHole_3.4mm_Pad6.2 (plated, ground), drawn here.
Symbols: MCF8316A_RGF, TPS61088RHL, TPS259621DDA copied from lib_power/pwr.kicad_sym (pins checked against the
datasheet pin table / R10's sources: no difference), with their footprint fields pointed at this library.
"""
import os, re, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.join(HERE, "lib")
FP = os.path.join(LIB, "fb.pretty")
M3 = "${KIPRJMOD}/lib/3d/"
PWR = os.path.join(HERE, "..", "lib_power")
HEAD = os.path.join(HERE, "..", "head_board", "lib")
os.makedirs(FP, exist_ok=True)
os.makedirs(os.path.join(LIB, "3d"), exist_ok=True)


def f(v):
    return f"{v:.4f}".rstrip("0").rstrip(".")


def pad(num, kind, shape, x, y, w, h, layers, extra=""):
    return f'  (pad "{num}" {kind} {shape} (at {f(x)} {f(y)}) (size {f(w)} {f(h)}) (layers {layers}){extra})\n'


def line(x0, y0, x1, y1, layer, w=0.1):
    return f'  (fp_line (start {f(x0)} {f(y0)}) (end {f(x1)} {f(y1)}) (stroke (width {w}) (type solid)) (layer "{layer}"))\n'


def rect(x0, y0, x1, y1, layer, w=0.1):
    return line(x0, y0, x1, y0, layer, w) + line(x1, y0, x1, y1, layer, w) + line(x1, y1, x0, y1, layer, w) + line(x0, y1, x0, y0, layer, w)


def header(name, descr, tags, attr="smd"):
    return (f'(footprint "{name}" (version 20241229) (generator "panhalo_fan_board_make_lib") (layer "F.Cu")\n'
            f'  (descr "{descr}")\n  (tags "{tags}")\n'
            f'  (property "Reference" "REF**" (at 0 -5 0) (layer "F.SilkS") (effects (font (size 1 1) (thickness 0.15))))\n'
            f'  (property "Value" "{name}" (at 0 5 0) (layer "F.Fab") (effects (font (size 1 1) (thickness 0.15))))\n'
            f'  (attr {attr})\n')


def model(fn, off=(0, 0, 0), rot=(0, 0, 0)):
    return (f'  (model "{M3}{fn}" (offset (xyz {off[0]} {off[1]} {off[2]})) (scale (xyz 1 1 1)) '
            f'(rotate (xyz {rot[0]} {rot[1]} {rot[2]})))\n')


# ------------------------------------------------------------------ MCF8316A, TI RGF0040E
RGF_PINS = []           # (number, x, y, horizontal?) in KiCad coordinates (y down), TI top view
for i in range(12):     # left long side, pin 1 at the top
    RGF_PINS.append((1 + i, -2.4, -2.75 + 0.5 * i, True))
for i in range(8):      # bottom short side, left to right
    RGF_PINS.append((13 + i, -1.75 + 0.5 * i, 3.4, False))
for i in range(12):     # right long side, bottom to top
    RGF_PINS.append((21 + i, 2.4, 2.75 - 0.5 * i, True))
for i in range(8):      # top short side, right to left
    RGF_PINS.append((33 + i, 1.75 - 0.5 * i, -3.4, False))
RGF_VIAS = [(x, y) for y in (-2.6, 2.6) for x in (-0.625, 0.625)] + \
           [(x, y) for y in (-1.35, 0.0, 1.35) for x in (-1.6, -0.625, 0.625, 1.6)]
RGF_PASTE = [(x, y) for x in (-1.25, 0.0, 1.25) for y in (-2.025, -0.675, 0.675, 2.025)]


def fp_rgf():
    s = header("TI_RGF0040E_MCF8316A",
               "TI RGF0040E VQFN-40 5x7 mm 0.5 mm pitch, thermal land 3.7x5.7 mm, 16 vias (TI positions, 0.30 drill, "
               "tented on the underside), 12 paste windows. TI orientation: pin 1 at the top of the left LONG side "
               "(1-12 left, 13-20 bottom, 21-32 right, 33-40 top). Source: MCF8316A datasheet SLLSFI0C rev C, drawing "
               "4224999/B pages 165-167. NOT the first revision's mis-numbered footprint.",
               "VQFN-40 RGF0040E MCF8316A")
    for n, x, y, horiz in RGF_PINS:
        w, h = (0.6, 0.25) if horiz else (0.25, 0.6)
        s += pad(n, "smd", "roundrect", x, y, w, h, '"F.Cu" "F.Paste" "F.Mask"',
                 " (roundrect_rratio 0.2) (solder_mask_margin 0.05)")
    s += pad(41, "smd", "rect", 0, 0, 3.7, 5.7, '"F.Cu" "F.Mask"', " (solder_mask_margin 0.05) (zone_connect 2)")
    for x, y in RGF_VIAS:
        s += f'  (pad "41" thru_hole circle (at {f(x)} {f(y)}) (size 0.6 0.6) (drill 0.3) (layers "*.Cu") (zone_connect 2))\n'
    for x, y in RGF_PASTE:
        s += pad("", "smd", "rect", x, y, 0.95, 1.05, '"F.Paste"')
    s += rect(-2.5, -3.5, 2.5, 3.5, "F.Fab")
    s += line(-2.5, -2.9, -1.9, -3.5, "F.Fab")
    s += rect(-2.95, -3.95, 2.95, 3.95, "F.CrtYd", 0.05)
    # silk: corner marks, pin-1 dot outside the body at the top-left (left long side)
    for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
        s += line(sx * 2.62, sy * 3.62, sx * 2.62, sy * 3.25, "F.SilkS", 0.12) + line(sx * 2.62, sy * 3.62, sx * 2.25, sy * 3.62, "F.SilkS", 0.12)
    s += '  (fp_circle (center -3.05 -2.75) (end -2.9 -2.75) (stroke (width 0.3) (type solid)) (fill yes) (layer "F.SilkS"))\n'
    s += '  (fp_text user "1" (at -3.05 -1.9 0) (layer "F.Fab") (effects (font (size 0.4 0.4) (thickness 0.06))))\n'
    s += model("MCF8316A_RGF0040E_envelope.step")
    return s + ")\n"


# ------------------------------------------------------------------ WAGO 2060
def fp_wago(n):
    name = f"WAGO_2060-45{n}_998-404"
    w = n * 4.0 - 0.1
    s = header(name, f"WAGO {name[5:].replace('_', '/')} SMD push-in terminal, {n} poles, 4.0 mm pitch, 0.2-0.75 mm2 "
               f"(24-18 AWG), body 13.1 x {w:.1f} x 4.5; wire enters from +x (the long pads' end). Land per pole: three "
               "agreeing GitHub footprints (head board review); 3-pole = the same land at 4.0 mm pitch",
               "WAGO 2060 push-in terminal SMD")
    s += rect(-6.55, -w / 2, 6.55, w / 2, "F.Fab")
    s += f'  (fp_poly (pts (xy 6.55 -0.6) (xy 7.6 0) (xy 6.55 0.6)) (stroke (width 0.1) (type solid)) (fill yes) (layer "F.Fab"))\n'
    # courtyard: body + 0.1 and pads + 0.1 as one outline (the long pads stand 0.45 beyond the body at the wire end)
    from shapely.geometry import box as _b
    from shapely.ops import unary_union as _u
    cy = _u([_b(-6.65, -w / 2 - 0.1, 6.65, w / 2 + 0.1)] + [_b(0.9, (i - (n - 1) / 2) * 4.0 - 1.1, 7.1, (i - (n - 1) / 2) * 4.0 + 1.1) for i in range(n)]
           + [_b(-7.1, (i - (n - 1) / 2) * 4.0 - 1.1, -3.4, (i - (n - 1) / 2) * 4.0 + 1.1) for i in range(n)])
    pts = " ".join(f"(xy {f(x)} {f(y)})" for x, y in list(cy.exterior.coords)[:-1])
    s += f'  (fp_poly (pts {pts}) (stroke (width 0.05) (type solid)) (fill no) (layer "F.CrtYd"))\n'
    for i in range(n):
        y = (i - (n - 1) / 2) * 4.0
        s += pad(i + 1, "smd", "rect", 4.0, y, 6.0, 2.0, '"F.Cu" "F.Paste" "F.Mask"')
        s += pad(i + 1, "smd", "rect", -5.25, y, 3.5, 2.0, '"F.Cu" "F.Paste" "F.Mask"')
    s += line(-3.25, -w / 2 - 0.15, 0.75, -w / 2 - 0.15, "F.SilkS", 0.12) + line(-3.25, w / 2 + 0.15, 0.75, w / 2 + 0.15, "F.SilkS", 0.12)
    s += model("WAGO_2060-452_998-404.step" if n == 2 else "WAGO_2060-453_envelope.step")
    return s + ")\n"


def fp_pad2x3():
    s = header("Pad_2x3mm", "Bare solder pad 2 x 3 mm for a hand-soldered wire (fall-back speed controller); not assembled",
               "pad wire solder", attr="smd exclude_from_pos_files exclude_from_bom")
    s += pad(1, "smd", "rect", 0, 0, 2.0, 3.0, '"F.Cu" "F.Mask"')
    s += rect(-1.25, -1.75, 1.25, 1.75, "F.CrtYd", 0.05)
    return s + ")\n"


def fp_hole():
    s = header("MountingHole_3.4mm_Pad6.2", "Plated hole 3.4 mm for M3 (hat post), pad 6.2 mm on both faces, ground",
               "mounting hole M3 plated", attr="exclude_from_pos_files exclude_from_bom")
    s += f'  (pad "1" thru_hole circle (at 0 0) (size 6.2 6.2) (drill 3.4) (layers "*.Cu" "*.Mask"))\n'
    s += '  (fp_circle (center 0 0) (end 3.5 0) (stroke (width 0.05) (type solid)) (fill no) (layer "F.CrtYd"))\n'
    s += '  (fp_circle (center 0 0) (end 3.5 0) (stroke (width 0.1) (type solid)) (fill no) (layer "Cmts.User"))\n'
    return s + ")\n"


def copy_fp(src, dst_name, model_file):
    t = open(src).read()
    t = re.sub(r'\(footprint "[^"]*"', f'(footprint "{dst_name}"', t, count=1)
    t = re.sub(r'\(model "[^"]*"', f'(model "{M3}{model_file}"', t)
    return t


def write(name, text):
    open(os.path.join(FP, name + ".kicad_mod"), "w").write(text)


write("TI_RGF0040E_MCF8316A", fp_rgf())


def tight_picoblade(n):
    """KiCad's Molex_PicoBlade_53261-0n71 with its courtyard drawn 0.25 mm round the body and pads (KiCad's is 0.5 beyond
    the nails and 1.1 behind the pads); pads, fab, silk and 3D model unchanged."""
    src = f"/opt/kicad9-root/usr/share/kicad/footprints/Connector_Molex.pretty/Molex_PicoBlade_53261-0{n}71_1x0{n}-1MP_P1.25mm_Horizontal.kicad_mod"
    t = open(src).read()
    name = f"Molex_PicoBlade_53261-0{n}71_TightCrtYd"
    t = re.sub(r'\(footprint "[^"]*"', f'(footprint "{name}"', t, count=1)
    out, i = [], 0
    while True:
        j = t.find("(fp_line", i)
        if j < 0:
            out.append(t[i:]); break
        d, k = 0, j
        while True:
            ch = t[k]
            if ch == "(":
                d += 1
            elif ch == ")":
                d -= 1
                if d == 0:
                    break
            k += 1
        blk = t[j:k + 1]
        out.append(t[i:j])
        if '"F.CrtYd"' not in blk:
            out.append(blk)
        i = k + 1
    t = "".join(out)
    mp = 3.175 + (n - 2) * 0.625
    x = mp + 1.05 + 0.25
    xp = (n - 1) * 0.625 + 0.4 + 0.25
    from shapely.geometry import box as _b
    from shapely.ops import unary_union as _u
    hh = (n - 1) * 0.625 + 1.6 + 0.25
    cy = _u([_b(-x, -1.25, x, 2.85), _b(-hh, -1.85, hh, -1.2), _b(-xp, -3.45, xp, -1.6)])
    pts = " ".join(f"(xy {f(a)} {f(b)})" for a, b in list(cy.exterior.coords)[:-1])
    crt = f'  (fp_poly (pts {pts}) (stroke (width 0.05) (type solid)) (fill no) (layer "F.CrtYd"))\n'
    t = t.rstrip()[:-1] + crt + ")\n"
    t = t.replace("${KICAD9_3DMODEL_DIR}/Connector_Molex.3dshapes/", "${KICAD9_3DMODEL_DIR}/Connector_Molex.3dshapes/")
    return name, t


for n in (2, 5, 6):
    nm, txt = tight_picoblade(n)
    write(nm, txt)
write("WAGO_2060-452_998-404", fp_wago(2))
write("WAGO_2060-453_998-404", fp_wago(3))
write("Pad_2x3mm", fp_pad2x3())
write("MountingHole_3.4mm_Pad6.2", fp_hole())
write("TPS61088_RHL-20", copy_fp(os.path.join(PWR, "pwr.pretty", "PWR_TPS61088_RHL-20.kicad_mod"), "TPS61088_RHL-20", "RHL20_envelope.step"))
write("TPS2596_DDA-8", copy_fp(os.path.join(PWR, "pwr.pretty", "PWR_TPS2596_DDA-8.kicad_mod"), "TPS2596_DDA-8", "DDA8_envelope.step"))
shutil.copy(os.path.join(HEAD, "3d", "WAGO_2060-452_998-404.step"), os.path.join(LIB, "3d", "WAGO_2060-452_998-404.step"))
shutil.copy(os.path.join(PWR, "3d", "PWR_RHL20_envelope.step"), os.path.join(LIB, "3d", "RHL20_envelope.step"))
shutil.copy(os.path.join(PWR, "3d", "PWR_DDA8_envelope.step"), os.path.join(LIB, "3d", "DDA8_envelope.step"))

# ------------------------------------------------------------------ symbols
src = open(os.path.join(PWR, "pwr.kicad_sym")).read()


def sym_block(text, name):
    i = text.index(f'(symbol "{name}"')
    d, k = 0, i
    while True:
        c = text[k]
        if c == '"':
            k = text.index('"', k + 1)
        elif c == "(":
            d += 1
        elif c == ")":
            d -= 1
            if d == 0:
                return text[i:k + 1]
        k += 1


out = '(kicad_symbol_lib (version 20241209) (generator "panhalo_fan_board_make_lib") (generator_version "9.0")\n'
for name, fpn, desc in (
        ("MCF8316A_RGF", "fb:TI_RGF0040E_MCF8316A",
         "TI MCF8316A sensorless FOC BLDC driver, VQFN-40 RGF. Pins = datasheet SLLSFI0C table 5-1 (checked pin by pin, R10)."),
        ("TPS61088RHL", "fb:TPS61088_RHL-20", "TI TPS61088 / TPS61088-Q1 synchronous boost, VQFN-20 RHL (pins: 3 agreeing sources, R10 7)."),
        ("TPS259621DDA", "fb:TPS2596_DDA-8", "TI TPS259621 eFuse, HSOIC-8 DDA (pins: 2 agreeing sources, R10 7). OVCSEL OPEN = 13.7 V clamp.")):
    b = sym_block(src, name)
    b = re.sub(r'\(property "Footprint" "[^"]*"', f'(property "Footprint" "{fpn}"', b)
    b = re.sub(r'\(property "Description" "[^"]*"', f'(property "Description" "{desc}"', b)
    out += "  " + b + "\n"
out += ")\n"
open(os.path.join(LIB, "fb.kicad_sym"), "w").write(out)
print("library written:", sorted(os.listdir(FP)))

# run 4: the copied DDA-8 land pattern carried a footprint-level clearance of 0.2 mm (KiCad's TI_SO-PowerPAD-8); the
# board's rules (0.15 mm, JLC floor 0.127) apply instead, so the router and DRC use the same number.
_p = os.path.join(LIB, "fb.pretty", "TPS2596_DDA-8.kicad_mod")
_t = open(_p).read()
open(_p, "w").write("\n".join(l for l in _t.split("\n") if l.strip() != "(clearance 0.2)"))
