#!/usr/bin/env python3
"""Head board (M-E01) project library: footprints and one symbol that differ from KiCad's library.

    python3 make_e1_lib.py          (plain Python 3; host or chroot)

Writes lib/e1_head.pretty/*.kicad_mod and lib/e1_head.kicad_sym, and adds the library to this
project's fp-lib-table and sym-lib-table (after make_project.py has written them).

Each copy keeps KiCad's footprint and changes only what is listed with it:
  ESP32-C3-WROOM-02_Vias0.3   the 13 thermal vias of 0.2 mm drill (below JLC's 2-layer minimum of
                              about 0.3 mm [recalled]) become 6 vias of 0.3 mm on a 1.1 mm grid
                              (hole-to-hole 0.8 mm, rule 0.5 mm); revision B: antenna keep-out cut
                              to x +-9.5 mm (module width + 0.45 mm), courtyard = body + 0.25 mm
  VQFN-16_3x3_BQ24075_Vias    4 thermal vias (0.3 mm drill) in the exposed pad; 3D model: KiCad's
                              TQFN-16 3x3 0.5 mm EP1.6 model (same outline; the VQFN model is not
                              installed)
  Texas_DRC0010J_Vias0.3      2 thermal vias (0.3 mm drill) in the exposed pad (KiCad's own
                              ThermalVias variant uses 0.2 mm); 3D model: KiCad's DFN-10 3x3 0.5 mm
                              EP1.65x2.38 model (same outline; the DRC0010J model is not installed)
  PhoenixMCV_3.81_2P_V_Hole1.5 / PhoenixMC_3.81_2P_H_Hole1.5
                              Phoenix MCV (vertical, used) and MC (right-angle, spare) 1,5/2-G-3.81 header patterns with the holes opened
                              from 1.2 to 1.5 mm (pads 2.1 x 3.6 mm), so that the pins of the JLC-stocked
                              clones (up to about 1.0 mm square, recalled, UNCONFIRMED) fit
Symbol:
  CSD25402Q3A_PadDrain        P-MOSFET with source on pins 1-3, gate on 4, drain on the pad (5), as every
                              other SON-8 3.3 x 3.3 power MOSFET in KiCad's library. KiCad's own
                              CSD25402Q3A symbol has drain and source the other way round: see DESIGN.md 3.4
"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
SHARE = os.environ.get("KICAD_SHARE") or ("/usr/share/kicad" if os.path.isdir("/usr/share/kicad/footprints")
                                          else "/opt/kicad9-root/usr/share/kicad")
FP = os.path.join(SHARE, "footprints")
OUT = os.path.join(HERE, "lib", "e1_head.pretty")
SYM_OUT = os.path.join(HERE, "lib", "e1_head.kicad_sym")
M3D = "${KICAD9_3DMODEL_DIR}"


def read(lib, name):
    return open(os.path.join(FP, lib + ".pretty", name + ".kicad_mod"), encoding="utf-8").read()


def rename(text, new, why):
    text = re.sub(r'^\(footprint "[^"]+"', f'(footprint "{new}"', text, count=1)
    text = text.replace('(descr "', f'(descr "PanHalo head board copy ({why}). ', 1)
    return text


def via_pad(number, x, y, drill=0.3, size=0.6):
    return (f'\t(pad "{number}" thru_hole circle\n\t\t(at {x:g} {y:g})\n\t\t(size {size:g} {size:g})\n'
            f'\t\t(drill {drill:g})\n\t\t(layers "*.Cu" "F.Mask")\n\t\t(remove_unused_layers no)\n'
            f'\t\t(zone_connect 2)\n\t\t(uuid "{uuid_for(number, x, y)}")\n\t)\n')


def uuid_for(*parts):
    import hashlib
    h = hashlib.md5(repr(parts).encode()).hexdigest()
    return f"{h[:8]}-{h[8:12]}-{h[12:16]}-{h[16:20]}-{h[20:32]}"


def remove_pad_blocks(text, pred):
    """Remove top-level (pad ...) blocks for which pred(block) is true."""
    out, i = [], 0
    while True:
        j = text.find("\t(pad ", i)
        if j < 0:
            out.append(text[i:])
            break
        # find the end of this balanced block
        depth, k = 0, j + 1
        while k < len(text):
            if text[k] == "(":
                depth += 1
            elif text[k] == ")":
                depth -= 1
                if depth == 0:
                    break
            k += 1
        block = text[j:k + 1]
        out.append(text[i:j])
        if not pred(block):
            out.append(block)
        i = k + 1
        if i < len(text) and text[i] == "\n":
            if pred(block):
                i += 1
    return "".join(out)


def remove_graphic_on_layer(text, layer):
    """Remove top-level fp_line / fp_rect / fp_poly / fp_arc blocks drawn on the given layer."""
    out, i = [], 0
    while True:
        m = re.search(r"\t\((fp_line|fp_rect|fp_poly|fp_arc)\b", text[i:])
        if not m:
            out.append(text[i:])
            break
        j = i + m.start()
        depth, k = 0, j + 1
        while k < len(text):
            if text[k] == "(":
                depth += 1
            elif text[k] == ")":
                depth -= 1
                if depth == 0:
                    break
            k += 1
        block = text[j:k + 1]
        out.append(text[i:j])
        if f'(layer "{layer}")' not in block:
            out.append(block)
        i = k + 1
        if i < len(text) and text[i] == "\n" and f'(layer "{layer}")' in block:
            i += 1
    return "".join(out)


def rect_crtyd(x0, y0, x1, y1):
    return (f'\t(fp_rect\n\t\t(start {x0:g} {y0:g})\n\t\t(end {x1:g} {y1:g})\n\t\t(stroke\n\t\t\t(width 0.05)\n'
            f'\t\t\t(type solid)\n\t\t)\n\t\t(fill no)\n\t\t(layer "F.CrtYd")\n'
            f'\t\t(uuid "{uuid_for("crtyd", x0, y0, x1, y1)}")\n\t)\n')


def insert_before_model(text, extra):
    k = text.find("\t(embedded_fonts")
    if k < 0:
        k = text.find("\t(model ")
    return text[:k] + extra + text[k:]


def set_model(text, path):
    new, n = re.subn(r'\(model "[^"]*"', f'(model "{path}"', text, count=1)
    if n != 1:
        raise SystemExit("no model line")
    return new


def main():
    os.makedirs(OUT, exist_ok=True)
    made = []

    # 1. ESP32-C3-WROOM-02: thermal vias 0.2 -> 0.3 mm, 13 -> 6
    t = read("RF_Module", "ESP32-C3-WROOM-02")
    t = rename(t, "ESP32-C3-WROOM-02_Vias0.3", "13 thermal vias of 0.2 mm replaced by 6 of 0.3 mm for JLC's 2-layer drill rule")
    t = remove_pad_blocks(t, lambda b: b.startswith('\t(pad "19" thru_hole'))
    vias = "".join(via_pad("19", x, y) for x in (-0.14, 0.96, 2.06) for y in (-0.35, 0.75))
    t = insert_before_model(t, vias)
    # revision B: the antenna points at the board's -y edge, between the two inner white LEDs of the front
    # light-ring segment (top side, x = +-11.6). KiCad's keep-out (copper, pads and parts on every layer)
    # reaches 5 mm beside the module (x +-14); here it is cut to the module's width plus 0.45 mm (x +-9.5),
    # still on every layer and still 5 mm beyond the antenna's end (off the board). The courtyard is the
    # module's body plus 0.25 mm, over the same length. Espressif asks for more clearance; the radio is not
    # used by default (architecture 5.4), and its range here is unmeasured (DESIGN.md 3.1).
    t = t.replace("(xy -14 -7.1) (xy 14 -7.1) (xy 14 -18.1) (xy -14 -18.1)",
                  "(xy -9.5 -7.1) (xy 9.5 -7.1) (xy 9.5 -18.1) (xy -9.5 -18.1)")
    t = remove_graphic_on_layer(t, "F.CrtYd")
    t = insert_before_model(t, rect_crtyd(-9.3, -18.1, 9.3, 7.2))
    made.append(("ESP32-C3-WROOM-02_Vias0.3", t))

    # 2. BQ24075 VQFN-16 3x3: 4 thermal vias, a model of the same outline
    t = read("Package_DFN_QFN", "VQFN-16-1EP_3x3mm_P0.5mm_EP1.6x1.6mm")
    # rev B2: no via pads in the footprint (a plated pad of the charger under the battery header's body is a DRC
    # finding); the board script places 4 ordinary 0.3 mm vias in the exposed pad instead (routing.py)
    t = rename(t, "VQFN-16_3x3_BQ24075_Vias", "thermal vias placed by the board script; 3D model of the same 3 x 3 mm outline")
    t = set_model(t, f"{M3D}/Package_DFN_QFN.3dshapes/TQFN-16-1EP_3x3mm_P0.5mm_EP1.6x1.6mm.step")
    made.append(("VQFN-16_3x3_BQ24075_Vias", t))

    # 3. TPS63001 DRC0010J: 2 thermal vias of 0.3 mm, a model of the same outline
    t = read("Package_SON", "Texas_DRC0010J")
    t = rename(t, "Texas_DRC0010J_Vias0.3", "2 thermal vias of 0.3 mm added; 3D model of the same 3 x 3 mm outline")
    t = insert_before_model(t, "".join(via_pad("11", 0.0, y) for y in (-0.6, 0.6)))
    t = set_model(t, f"{M3D}/Package_DFN_QFN.3dshapes/DFN-10-1EP_3x3mm_P0.5mm_EP1.65x2.38mm.step")
    made.append(("Texas_DRC0010J_Vias0.3", t))

    # 4. Phoenix MC 1,5/2-G-3.81 right-angle header: holes 1.2 -> 1.5 mm, pads 1.8 x 3.6 -> 2.1 x 2.6 mm
    #    (rev B2: the pads are 1 mm shorter across the row, so the charger's TMR/ISET resistors keep 1 mm of
    #    copper gap to the battery's + pin; annular ring 0.30 mm along the row, 0.55 mm across)
    t = read("Connector_Phoenix_MC", "PhoenixContact_MC_1,5_2-G-3.81_1x02_P3.81mm_Horizontal")
    t = rename(t, "PhoenixMC_3.81_2P_H_Hole1.5", "holes opened to 1.5 mm for clone headers; pads 2.1 x 2.6 mm")
    t = re.sub(r"\(drill 1\.2\)", "(drill 1.5)", t)
    t = re.sub(r"\(size 1\.8 3\.6\)", "(size 2.1 2.6)", t)
    made.append(("PhoenixMC_3.81_2P_H_Hole1.5", t))

    # 5. the same for the vertical header (MCV 1,5/2-G-3.81): the one the board uses (plug hangs down)
    t = read("Connector_Phoenix_MC", "PhoenixContact_MCV_1,5_2-G-3.81_1x02_P3.81mm_Vertical")
    t = rename(t, "PhoenixMCV_3.81_2P_V_Hole1.5", "holes opened to 1.5 mm for clone headers")
    t = re.sub(r"\(drill 1\.2\)", "(drill 1.5)", t)
    t = re.sub(r"\(size 1\.8 3\.6\)", "(size 2.1 3.6)", t)
    made.append(("PhoenixMCV_3.81_2P_V_Hole1.5", t))

    for name, text in made:
        with open(os.path.join(OUT, name + ".kicad_mod"), "w", encoding="utf-8") as f:
            f.write(text)
        print("wrote", os.path.join(OUT, name + ".kicad_mod"))

    # symbol: DMP3013SFV's drawing (S on 1-3, G on 4, D on 5) as CSD25402Q3A_PadDrain
    lib = open(os.path.join(SHARE, "symbols", "Transistor_FET.kicad_sym"), encoding="utf-8").read()
    m = re.search(r'\n\t\(symbol "DMP3013SFV"(.*?)\n\t\)', lib, re.S)
    body = m.group(0).replace('"DMP3013SFV', '"CSD25402Q3A_PadDrain')
    body = re.sub(r'\(property "Value" "[^"]*"', '(property "Value" "CSD25402Q3A"', body)
    body = re.sub(r'\(property "Footprint" "[^"]*"', '(property "Footprint" "Package_SON:VSON-8_3.3x3.3mm_P0.65mm_NexFET"', body)
    body = re.sub(r'\(property "Datasheet" "[^"]*"', '(property "Datasheet" "https://www.ti.com/lit/ds/symlink/csd25402q3a.pdf"', body)
    body = re.sub(r'\(property "Description" "[^"]*"',
                  '(property "Description" "-20V P-Channel NexFET, SON 3.3x3.3; pins 1-3 source, 4 gate, pad drain '
                  '(industry-standard order; KiCad\'s own CSD25402Q3A symbol differs: confirm on TI\'s datasheet)"', body)
    with open(SYM_OUT, "w", encoding="utf-8") as f:
        f.write('(kicad_symbol_lib\n\t(version 20241209)\n\t(generator "panhalo_make_e1_lib")\n'
                '\t(generator_version "9.0")' + body + "\n)\n")
    print("wrote", SYM_OUT)

    # library tables: add e1_head next to panhalo_p1 (make_project.py writes the tables first)
    for table, kind, uri in (("fp-lib-table", "fp_lib_table", "${KIPRJMOD}/lib/e1_head.pretty"),
                             ("sym-lib-table", "sym_lib_table", "${KIPRJMOD}/lib/e1_head.kicad_sym")):
        p = os.path.join(HERE, table)
        text = open(p).read() if os.path.exists(p) else f"({kind}\n  (version 7)\n)\n"
        if '(name "e1_head")' not in text:
            k = text.rstrip().rfind(")")
            text = (text[:k] + f'  (lib (name "e1_head")(type "KiCad")(uri "{uri}")(options "")'
                    f'(descr "PanHalo head board footprints and symbols"))\n)\n')
            open(p, "w").write(text)
            print("added e1_head to", table)


if __name__ == "__main__":
    main()
