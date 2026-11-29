#!/usr/bin/env python3
"""Project library for the two P1 sensor boards: M-E03 (Hall board) and M-E04 (probe board).

    python3 make_lib.py          (host Python with CadQuery; KiCad's libraries are read from the chroot)

Writes, next to this file:
  sensor.kicad_sym   TMAG5231C1DQDMRR (KiCad 9.0.7 has no TMAG5231 symbol)
  sensor.pretty/     footprint copies from KiCad 9.0.7's library, each changed only as listed in FOOTPRINTS
  3d/                envelope STEP models (boxes at the datasheet's outline and MAXIMUM height)

Projects reference it as ${KIPRJMOD}/../lib_sensor/ (it sits in proto/pcb/ beside the board folders).
KiCad places a model with model X = footprint X, model Y = minus footprint Y, Z up from the board's top face.

Sources of every change (pad-by-pad checks are in each board's reports/footprint_review.md):
- TMAG5231 X2SON-4 (DMR0004A): KiCad's Texas_X2SON-4-1EP_1.1x1.4mm footprint, unchanged pads; TI SLYS042D
  (Sept 2022) figure 6-2 / table 6-1 (pins) and the DMR0004A land pattern (page 31) agree with it.
- Molex PicoBlade 53261-0571 / -0271 side entry: KiCad's footprints, unchanged pads; the front silkscreen line
  (0.11 mm in front of the mouth) is removed because the mouth is flush with the board edge on both boards, and
  the courtyard is redrawn tight round pads and body (+0.1 mm) so that the two sockets of M-E03, whose
  contact pads face each other 0.4 mm apart, do not overlap.
- PicoBlade 53261-0271 for the 8.0 mm wide probe board (_W8): as above, and the two fixing-nail pads are trimmed
  on their outer side from x +-4.225 to x +-3.65 (pad 2.1 -> 1.525 mm wide), so that the copper keeps 0.35 mm
  from the board's long edges (JLC: 0.3 mm). The metal nail (x +-2.125 to +-3.825) still lies on the pad over
  90 % of its width.
- NTC 0402 (Murata NCU15XH103F6SRC): KiCad's R_0402_1005Metric pads; envelope model at the maximum 0.55 mm height.
"""
import math
import os
import re
import uuid

import cadquery as cq

HERE = os.path.dirname(os.path.abspath(__file__))
SHARE = "/opt/kicad9-root/usr/share/kicad" if os.path.isdir("/opt/kicad9-root/usr/share/kicad") else "/usr/share/kicad"
FP_SRC = os.path.join(SHARE, "footprints")
M3D = "${KIPRJMOD}/../lib_sensor/3d/"
KM3D = "${KICAD9_3DMODEL_DIR}/"


# ------------------------------------------------------------------ envelope models
def box(x0, x1, y0, y1, z0, z1):
    return cq.Workplane("XY").box(x1 - x0, y1 - y0, z1 - z0, centered=False).translate((x0, y0, z0))


def m_x2son4():
    """TI DMR0004A X2SON-4: body 1.05-1.15 x 1.35-1.45, 0.4 max (SLYS042D page 30). Long side along footprint y.
    Pin-1 dimple at footprint (-0.25, -0.5) -> model (-0.25, +0.5)."""
    b = box(-0.575, 0.575, -0.725, 0.725, 0, 0.4)
    return b.cut(cq.Workplane("XY").circle(0.1).extrude(0.05).translate((-0.25, 0.5, 0.36)))


def m_0402(h):
    """0402 chip, 1.0 x 0.5 (+ tolerance 0.05) mm, height h (the maximum of the maker's tolerance)."""
    return box(-0.55, 0.55, -0.3, 0.3, 0, h)


MODELS = {
    "X2SON4_DMR0004A_envelope": m_x2son4,
    "NTC_0402_NCU15_envelope": lambda: m_0402(0.55),
}


# ------------------------------------------------------------------ footprint copies
def model_block(path):
    return (f'\t(model "{path}"\n\t\t(offset\n\t\t\t(xyz 0 0 0)\n\t\t)\n\t\t(scale\n\t\t\t(xyz 1 1 1)\n\t\t)\n'
            f'\t\t(rotate\n\t\t\t(xyz 0 0 0)\n\t\t)\n\t)\n')


def _u(tag):
    return str(uuid.uuid5(uuid.NAMESPACE_URL, "panhalo/lib_sensor/" + tag))


def poly(pts, layer, tag, width=0.05):
    p = " ".join(f"(xy {x:.4f} {y:.4f})" for x, y in pts)
    return (f'\t(fp_poly\n\t\t(pts {p})\n\t\t(stroke\n\t\t\t(width {width})\n\t\t\t(type solid)\n\t\t)\n'
            f'\t\t(fill no)\n\t\t(layer "{layer}")\n\t\t(uuid "{_u(tag)}")\n\t)\n')


def read(lib, src):
    return open(os.path.join(FP_SRC, lib + ".pretty", src + ".kicad_mod"), encoding="utf-8").read()


def strip_models(text):
    text = re.sub(r'\t\(model "[^"]*"\s*\(offset\s*\(xyz[^)]*\)\s*\)\s*\(scale\s*\(xyz[^)]*\)\s*\)\s*'
                  r'\(rotate\s*\(xyz[^)]*\)\s*\)\s*\)\n', "", text)
    assert "(model " not in text
    return text


def blocks(text, kind):
    """Top-level (fp_line ...) or (pad ...) blocks with their span."""
    out = []
    for m in re.finditer(r'\n\t\(' + kind + r'\b', text):
        i, depth = m.start() + 1, 0
        for j in range(i, len(text)):
            if text[j] == "(":
                depth += 1
            elif text[j] == ")":
                depth -= 1
                if depth == 0:
                    out.append((i, j + 1, text[i:j + 1]))
                    break
    return out


def drop(text, kind, pred):
    for i, j, blk in reversed(blocks(text, kind)):
        if pred(blk):
            text = text[:i] + text[j:]
    return text


def finish(text, new, descr_add, models, extra=""):
    text = re.sub(r'^\(footprint "[^"]*"', f'(footprint "{new}"', text, count=1)
    text = text.replace('(descr "', f'(descr "PanHalo sensor-board copy ({descr_add}). ', 1)
    body = text.rstrip()
    assert body.endswith(")")
    body = body[:-1] + extra + "".join(model_block(m) for m in models) + ")\n"
    os.makedirs(os.path.join(HERE, "sensor.pretty"), exist_ok=True)
    with open(os.path.join(HERE, "sensor.pretty", new + ".kicad_mod"), "w", encoding="utf-8") as f:
        f.write(body)


def is_layer(blk, layer):
    return f'(layer "{layer}")' in blk


def ys_of(blk):
    return [float(v) for v in re.findall(r'\((?:start|end|xy) [-\d.]+ ([-\d.]+)\)', blk)]


def picoblade(n, trim_w8=False):
    """KiCad's 53261-0n71 side-entry footprint (mouth toward footprint +y), front silk removed, tight courtyard."""
    src = f"Molex_PicoBlade_53261-0{n}71_1x0{n}-1MP_P1.25mm_Horizontal"
    text = strip_models(read("Connector_Molex", src))
    text = drop(text, "fp_line", lambda b: is_layer(b, "F.SilkS") and max(ys_of(b)) > 2.0)
    text = drop(text, "fp_line", lambda b: is_layer(b, "F.CrtYd"))
    text = drop(text, "fp_poly", lambda b: is_layer(b, "F.CrtYd"))
    xs = [float(x) for x in re.findall(r'\(pad "\d+" smd \w+\s*\(at ([-\d.]+) ', text)]
    xpad = max(abs(x) for x in xs) + 0.4                      # signal pads 0.8 wide
    mp = re.findall(r'\(pad "MP" smd roundrect\s*\(at ([-\d.]+) ([-\d.]+)\)\s*\(size ([\d.]+) ([\d.]+)\)', text)
    mpx = abs(float(mp[0][0])) + float(mp[0][2]) / 2          # outer edge of the nail pads
    new = f"PicoBlade_53261-0{n}71_EdgeMouth"
    why = ("pads unchanged; front silk line removed (mouth flush with the board edge); courtyard redrawn tight, "
           "+0.1 mm round pads and body")
    if trim_w8:
        x_in, x_out = 2.125, 3.65
        w, xc = x_out - x_in, (x_in + x_out) / 2
        for s in (-1, 1):
            old = re.search(r'\(pad "MP" smd roundrect\s*\(at ' + re.escape(f"{s * 3.175:g}") +
                            r' 0\.5\)\s*\(size 2\.1 3\)', text)
            assert old, "MP pad not found"
            text = text[:old.start()] + f'(pad "MP" smd roundrect\n\t\t(at {s * xc:.4f} 0.5)\n\t\t(size {w:.3f} 3)' + \
                text[old.end():]
        mpx = 3.825                                            # the nail itself is now the widest copper-free item
        new += "_W8"
        why = why.replace("pads unchanged", "contact pads unchanged")
        why += "; fixing-nail pads trimmed on their outer side to x +-3.65 (1.525 mm wide) for the 8.0 mm wide board"
    yb = -1.6 - 0.1
    yf = 2.6 + 0.1
    ys = -3.2 - 0.1
    xo = max(mpx, 3.825 if n == 2 else 5.7) + 0.1
    pts = [(-xpad - 0.1, ys), (xpad + 0.1, ys), (xpad + 0.1, yb), (xo, yb), (xo, yf), (-xo, yf), (-xo, yb),
           (-xpad - 0.1, yb)]
    extra = poly(pts, "F.CrtYd", new + "/crtyd")
    finish(text, new, f"KiCad 9.0.7 Connector_Molex:{src}; {why}",
           [KM3D + f"Connector_Molex.3dshapes/{src}.step"], extra)
    return new


def x2son():
    src = "Texas_X2SON-4-1EP_1.1x1.4mm_P0.5mm_EP0.8x0.6mm"
    text = strip_models(read("Package_SON", src))
    finish(text, "TMAG5231_X2SON-4_DMR0004A",
           f"KiCad 9.0.7 Package_SON:{src}; pads unchanged, checked against TI SLYS042D DMR0004A; envelope model "
           "1.15 x 1.45 x 0.40 mm added (KiCad names a model it does not ship)",
           [M3D + "X2SON4_DMR0004A_envelope.step"])


def ntc0402():
    src = "R_0402_1005Metric"
    text = strip_models(read("Resistor_SMD", src))
    finish(text, "NTC_0402_NCU15",
           f"KiCad 9.0.7 Resistor_SMD:{src}; pads unchanged; envelope model 1.1 x 0.6 x 0.55 mm (Murata NCU15 0402, "
           "0.5 +-0.05 mm thick)", [M3D + "NTC_0402_NCU15_envelope.step"])


# ------------------------------------------------------------------ symbol
def pin(kind, x, y, ang, name, num, length=2.54):
    return (f'\t\t\t(pin {kind} line\n\t\t\t\t(at {round(x, 4)} {round(y, 4)} {ang})\n\t\t\t\t(length {length})\n'
            f'\t\t\t\t(name "{name}"\n\t\t\t\t\t(effects\n\t\t\t\t\t\t(font\n\t\t\t\t\t\t\t(size 1.27 1.27)\n'
            f'\t\t\t\t\t\t)\n\t\t\t\t\t)\n\t\t\t\t)\n\t\t\t\t(number "{num}"\n\t\t\t\t\t(effects\n'
            f'\t\t\t\t\t\t(font\n\t\t\t\t\t\t\t(size 1.27 1.27)\n\t\t\t\t\t\t)\n\t\t\t\t\t)\n\t\t\t\t)\n\t\t\t)\n')


def prop(k, v, x, y, hide=False):
    h = "\n\t\t\t\t(hide yes)" if hide else ""
    return (f'\t\t(property "{k}" "{v}"\n\t\t\t(at {x} {y} 0)\n\t\t\t(effects\n\t\t\t\t(font\n'
            f'\t\t\t\t\t(size 1.27 1.27)\n\t\t\t\t)'
            f'{h}\n\t\t\t)\n\t\t)\n')


def symbol_tmag():
    name, W, H = "TMAG5231C1DQDMRR", 10.16, 7.62
    descr = ("TI TMAG5231C1D omnipolar Hall switch, push-pull output active low, BOP 2.0/3.0/4.0 mT, BRP 1.2/2.2/3.2 mT "
             "(25 C), 20 Hz, 2 uA, 1.65-5.5 V, -40..125 C, X2SON-4 DMR0004A 1.1 x 1.4 x 0.4 mm. Pins (TI SLYS042D "
             "table 6-1): 1 GND, 2 NC, 3 OUT, 4 VCC, 5 thermal pad (no connect: float or GND; soldered).")
    s = (f'\t(symbol "{name}"\n\t\t(pin_names\n\t\t\t(offset 1.016)\n\t\t)\n\t\t(exclude_from_sim no)\n'
         f'\t\t(in_bom yes)\n\t\t(on_board yes)\n')
    s += prop("Reference", "U", 0, H / 2 + 1.27)
    s += prop("Value", name, 0, -H / 2 - 5.08)
    s += prop("Footprint", "sensor:TMAG5231_X2SON-4_DMR0004A", 0, 0, True)
    s += prop("Datasheet", "https://www.ti.com/lit/ds/symlink/tmag5231.pdf", 0, 0, True)
    s += prop("Description", descr, 0, 0, True)
    s += (f'\t\t(symbol "{name}_0_1"\n\t\t\t(rectangle\n\t\t\t\t(start {-W/2} {H/2})\n\t\t\t\t(end {W/2} {-H/2})\n'
          f'\t\t\t\t(stroke\n\t\t\t\t\t(width 0.254)\n\t\t\t\t\t(type default)\n\t\t\t\t)\n'
          f'\t\t\t\t(fill\n\t\t\t\t\t(type background)\n\t\t\t\t)\n\t\t\t)\n\t\t)\n')
    s += f'\t\t(symbol "{name}_1_1"\n'
    s += pin("power_in", -W / 2 - 2.54, 2.54, 0, "VCC", "4")
    s += pin("output", W / 2 + 2.54, 0, 180, "OUT", "3")
    s += pin("power_in", -2.54, -H / 2 - 2.54, 90, "GND", "1")
    s += pin("passive", 0, -H / 2 - 2.54, 90, "EP", "5")
    s += pin("no_connect", 2.54, -H / 2 - 2.54, 90, "NC", "2")
    s += '\t\t)\n\t\t(embedded_fonts no)\n\t)\n'
    return s


def main():
    os.makedirs(os.path.join(HERE, "3d"), exist_ok=True)
    for name, fn in MODELS.items():
        cq.exporters.export(fn(), os.path.join(HERE, "3d", name + ".step"))
    x2son()
    ntc0402()
    made = [picoblade(5), picoblade(2), picoblade(2, trim_w8=True)]
    with open(os.path.join(HERE, "sensor.kicad_sym"), "w", encoding="utf-8") as f:
        f.write('(kicad_symbol_lib\n\t(version 20241209)\n\t(generator "panhalo_lib_sensor")\n'
                '\t(generator_version "9.0")\n' + symbol_tmag() + ')\n')
    print("models:", ", ".join(MODELS), "\nfootprints: TMAG5231_X2SON-4_DMR0004A, NTC_0402_NCU15,", ", ".join(made))


if __name__ == "__main__":
    main()
