"""PanHalo P1 head board M-E01 revision 2: the project library lib/e1r2.* (plain Python 3, no KiCad needed).

    python3 make_lib.py        (then the 3D envelopes: python3 make_models_e1r2.py on the host)

What it writes and where each item comes from (the pad-by-pad checks are in reports/footprint_review.md):
- symbol ESP32-C3-MINI-1: Espressif's own KiCad library (github.com/espressif/kicad-libraries, commit d5b68fd,
  16 Nov 2026, CC-BY-SA 4.0 with the design exception; written by KiCad 10: four KiCad-10-only display tokens are
  dropped), unchanged except that its single GND pin numbered
  "[1,2,11,14,36-53]" (a stacked-pin notation KiCad 9.0 does not read as 22 pins) is written as 22 pins at the
  same place (one visible power input, 21 hidden passive);
- symbol CSD25402Q3A_PadDrain: the first revision's corrected symbol (source pins 1-3, gate 4, drain 5-8 + pad);
- footprint ESP32-C3-MINI-1: Espressif's file, with its 3D model path pointed at lib/3d (Espressif's STEP);
- footprint WAGO_2060-452_998-404: drawn here (land of three agreeing GitHub footprints, orientation from WAGO's
  STEP: the long pads are at the wire-entry end, +x of this footprint);
- footprint Buzzer_5020_3pad: drawn here, a land common to the Huaneng MLT-5020 (EasyEDA land, LCSC C94598) and
  the CUI CMT-5023S-SMT (two GitHub footprints);
- footprints VQFN-16_3x3_BQ24075_Vias and Texas_DRC0010J_Vias0.3: copied from the first revision (KiCad's own
  land patterns with 0.3 mm thermal vias)."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.join(HERE, "lib")
SRC = os.path.join(LIB, "sources")
FP = os.path.join(LIB, "e1r2.pretty")
R1 = os.path.join(HERE, "..", "_r1_head_board", "lib")


def block(text, start):
    d, k = 0, start
    while True:
        c = text[k]
        if c == '"':
            k = text.index('"', k + 1)
        elif c == "(":
            d += 1
        elif c == ")":
            d -= 1
            if d == 0:
                return text[start:k + 1]
        k += 1


def esp_symbol():
    blk = open(os.path.join(SRC, "Espressif_ESP32-C3-MINI-1.kicad_sym_block")).read()
    m = re.search(r'\(pin power_in line\s*\(at ([-\d.]+) ([-\d.]+) (\d+)\)\s*\(length ([\d.]+)\)\s*\(name "GND"', blk)
    assert m, "GND pin not found"
    i = blk.rfind("(pin power_in line", 0, m.end())
    pin_blk = block(blk, i)
    assert '"[1,2,11,14,36-53]"' in pin_blk
    x, y, a, ln = m.groups()
    nums = [1, 2, 11, 14] + list(range(36, 54))
    pins = []
    for k, n in enumerate(nums):
        kind = "power_in" if k == 0 else "passive"
        hide = "" if k == 0 else " (hide yes)"
        pins.append(f'(pin {kind} line (at {x} {y} {a}) (length {ln}){hide} (name "GND" (effects (font (size 1.27 1.27)))) '
                    f'(number "{n}" (effects (font (size 1.27 1.27)))))')
    blk = blk.replace(pin_blk, "\n\t\t\t".join(pins))
    # Espressif's file is KiCad 10 format: drop the four tokens KiCad 9.0 does not know (no effect on pins)
    blk = re.sub(r"\n\s*\((in_pos_files|duplicate_pin_numbers_are_jumpers|show_name|do_not_autoplace) (yes|no)\)", "", blk)
    return blk


def csd_symbol():
    t = open(os.path.join(R1, "e1_head.kicad_sym")).read()
    i = t.find('(symbol "CSD25402Q3A_PadDrain"')
    return block(t, i)


def write_symbols():
    out = ['(kicad_symbol_lib\n\t(version 20241209)\n\t(generator "panhalo_make_lib_e1r2")\n\t(generator_version "9.0")',
           "\t" + esp_symbol(), "\t" + csd_symbol(), ")"]
    open(os.path.join(LIB, "e1r2.kicad_sym"), "w").write("\n".join(out) + "\n")


def esp_footprint():
    t = open(os.path.join(SRC, "Espressif_ESP32-C3-MINI-1.kicad_mod")).read()
    t = t.replace("${KICAD8_3RD_PARTY}/3dmodels/com_github_espressif_kicad-libraries/espressif.3dshapes/ESP32-C3-MINI-1.STEP",
                  "${KIPRJMOD}/lib/3d/ESP32-C3-MINI-1.STEP")
    assert "${KIPRJMOD}/lib/3d/ESP32-C3-MINI-1.STEP" in t
    open(os.path.join(FP, "ESP32-C3-MINI-1.kicad_mod"), "w").write(t)


def line(x0, y0, x1, y1, layer, w):
    return f'  (fp_line (start {x0:g} {y0:g}) (end {x1:g} {y1:g}) (stroke (width {w}) (type solid)) (layer "{layer}"))'


def rect(x0, y0, x1, y1, layer, w):
    return "\n".join([line(x0, y0, x1, y0, layer, w), line(x1, y0, x1, y1, layer, w),
                      line(x1, y1, x0, y1, layer, w), line(x0, y1, x0, y0, layer, w)])


def pad(num, x, y, w, h, shape="rect"):
    return (f'  (pad "{num}" smd {shape} (at {x:g} {y:g}) (size {w:g} {h:g}) (layers "F.Cu" "F.Paste" "F.Mask"))')


def wago():
    """WAGO 2060-452/998-404, 2 poles, pitch 4.0. Origin = body centre; +x = wire-entry end.
    Body 13.1 x 7.9 x 4.5 (WAGO/CADENAS STEP: 13.10 x 7.90 x 4.50). Per pole: a 6.0 x 2.0 pad centred 4.0 from the
    centre toward the entry end and a 3.5 x 2.0 pad centred 5.25 toward the rear (centres 9.25 apart): the land of
    the GitHub footprints dvisser/MHI-ESP-PCB, gilleshenrard/leany and sean618/MakerTiles ("official"), which agree.
    The STEP's solder tabs (entry end x 2.68..6.40, rear -6.40..-4.85, 1.2 wide, at y -2.0 and +2.0) lie inside."""
    s = ['(footprint "WAGO_2060-452_998-404" (version 20241229) (generator "panhalo_make_lib_e1r2") (layer "F.Cu")',
         '  (descr "WAGO 2060-452/998-404 SMD push-in terminal, 2 poles, 4.0 mm pitch, 0.2-0.75 mm2 (24-18 AWG), body 13.1 x 7.9 x 4.5; wire enters from +x (the long pads\' end). Land: three agreeing GitHub footprints; orientation: WAGO STEP")',
         '  (tags "WAGO 2060 push-in terminal SMD")',
         '  (property "Reference" "REF**" (at 0 -5.2 0) (layer "F.SilkS") (effects (font (size 1 1) (thickness 0.15))))',
         '  (property "Value" "WAGO_2060-452_998-404" (at 0 5.2 0) (layer "F.Fab") (effects (font (size 1 1) (thickness 0.15))))',
         '  (attr smd)',
         rect(-6.55, -3.95, 6.55, 3.95, "F.Fab", 0.1),
         '  (fp_poly (pts (xy 6.55 -0.6) (xy 7.6 0) (xy 6.55 0.6)) (stroke (width 0.1) (type solid)) (fill yes) (layer "F.Fab"))',
         '  (fp_text user "WIRE IN" (at 4.2 0 0) (layer "F.Fab") (effects (font (size 0.6 0.6) (thickness 0.1))))',
         rect(-7.25, -4.2, 7.25, 4.2, "F.CrtYd", 0.05),
         line(-3.25, -4.05, 0.75, -4.05, "F.SilkS", 0.12), line(-3.25, 4.05, 0.75, 4.05, "F.SilkS", 0.12),
         pad("1", 4.0, -2.0, 6.0, 2.0), pad("1", -5.25, -2.0, 3.5, 2.0),
         pad("2", 4.0, 2.0, 6.0, 2.0), pad("2", -5.25, 2.0, 3.5, 2.0),
         '  (model "${KIPRJMOD}/lib/3d/WAGO_2060-452_998-404.step" (offset (xyz 0 0 0)) (scale (xyz 1 1 1)) (rotate (xyz 0 0 0)))',
         ")"]
    open(os.path.join(FP, "WAGO_2060-452_998-404.kicad_mod"), "w").write("\n".join(s) + "\n")


def buzzer():
    """5020-class SMD magnetic transducer, 3 pads in an L. Origin = body centre. Pads 2.0 x 0.9 centred at
    (+-2.1, +1.75) [1 and 2, the coil] and (-2.1, -1.75) [3, mechanical, no net]; the body's chamfer and sound
    mark at the free (+x, -y) corner. Sources: EasyEDA land for MLT-5020 / C94598 (AmbireTech/ice: 1.7 x 0.7 at
    +-2.3, +-1.75), SSL-A-Team (1.8 x 0.8 at +-1.9), CUI CMT-5023S (arturo182: 1.7 x 1.0 at +-1.8;
    frippertronics: 2.5 x 1.0 at +-2.2)."""
    s = ['(footprint "Buzzer_5020_3pad" (version 20241229) (generator "panhalo_make_lib_e1r2") (layer "F.Cu")',
         '  (descr "SMD magnetic transducer 5.0 x 5.0 (to 5.5) x 2.0-2.3 mm, 3-pad L land common to Huaneng MLT-5020 (LCSC C94598) and CUI CMT-5023S-SMT; pad 3 mechanical only")',
         '  (tags "buzzer transducer 5020")',
         '  (property "Reference" "REF**" (at 0 -3.6 0) (layer "F.SilkS") (effects (font (size 1 1) (thickness 0.15))))',
         '  (property "Value" "Buzzer_5020" (at 0 3.8 0) (layer "F.Fab") (effects (font (size 1 1) (thickness 0.15))))',
         '  (attr smd)',
         line(-2.5, -2.75, 1.5, -2.75, "F.Fab", 0.1), line(1.5, -2.75, 2.5, -1.75, "F.Fab", 0.1),
         line(2.5, -1.75, 2.5, 2.75, "F.Fab", 0.1), line(2.5, 2.75, -2.5, 2.75, "F.Fab", 0.1),
         line(-2.5, 2.75, -2.5, -2.75, "F.Fab", 0.1),
         rect(-3.35, -3.0, 3.35, 3.0, "F.CrtYd", 0.05),
         line(-0.9, 2.87, 0.9, 2.87, "F.SilkS", 0.12), line(-0.9, -2.87, 1.4, -2.87, "F.SilkS", 0.12),
         '  (fp_text user "+" (at -2.1 0.5 0) (layer "F.SilkS") (effects (font (size 1 1) (thickness 0.15))))',
         pad("1", -2.1, 1.75, 2.0, 0.9), pad("2", 2.1, 1.75, 2.0, 0.9), pad("3", -2.1, -1.75, 2.0, 0.9),
         '  (model "${KIPRJMOD}/lib/3d/Buzzer_5020.step" (offset (xyz 0 0 0)) (scale (xyz 1 1 1)) (rotate (xyz 0 0 0)))',
         ")"]
    open(os.path.join(FP, "Buzzer_5020_3pad.kicad_mod"), "w").write("\n".join(s) + "\n")


def hole():
    """Plain (non-plated) hole dia 2.4 for the M2 screws (design definition 5.2), no copper; courtyard dia 7.6 =
    the shell's post (the parts check keeps underside parts off it)."""
    s = ['(footprint "MountingHole_2.4mm_NPTH" (version 20241229) (generator "panhalo_make_lib_e1r2") (layer "F.Cu")',
         '  (descr "Plain hole dia 2.4 for an M2 screw; courtyard dia 7.6 (the post)")',
         '  (property "Reference" "REF**" (at 0 -4.6 0) (layer "F.Fab") (effects (font (size 1 1) (thickness 0.15))))',
         '  (property "Value" "MountingHole_2.4mm_NPTH" (at 0 4.6 0) (layer "F.Fab") (effects (font (size 1 1) (thickness 0.15))))',
         '  (attr exclude_from_pos_files exclude_from_bom)',
         '  (fp_circle (center 0 0) (end 3.8 0) (stroke (width 0.05) (type solid)) (fill no) (layer "F.CrtYd"))',
         '  (fp_circle (center 0 0) (end 3.8 0) (stroke (width 0.05) (type solid)) (fill no) (layer "B.CrtYd"))',
         '  (pad "" np_thru_hole circle (at 0 0) (size 2.4 2.4) (drill 2.4) (layers "*.Cu" "*.Mask"))',
         ")"]
    open(os.path.join(FP, "MountingHole_2.4mm_NPTH.kicad_mod"), "w").write("\n".join(s) + "\n")


def copy_r1():
    for n in ("VQFN-16_3x3_BQ24075_Vias", "Texas_DRC0010J_Vias0.3"):
        t = open(os.path.join(R1, "e1_head.pretty", n + ".kicad_mod")).read()
        open(os.path.join(FP, n + ".kicad_mod"), "w").write(t)
    # TPS63001 without its two plated thermal vias: on this board it sits over the WAGO terminal J2 (underside),
    # whose body may not cover plated holes; the thermal pad is joined to ground through the top-face fill
    t = open(os.path.join(R1, "e1_head.pretty", "Texas_DRC0010J_Vias0.3.kicad_mod")).read()
    out, i = [], 0
    while True:
        j = t.find("(pad", i)
        if j < 0:
            out.append(t[i:])
            break
        out.append(t[i:j])
        d, k = 0, j
        while True:
            if t[k] == "(":
                d += 1
            elif t[k] == ")":
                d -= 1
                if d == 0:
                    break
            k += 1
        blk = t[j:k + 1]
        if " thru_hole " not in blk:
            out.append(blk)
        i = k + 1
    t2 = "".join(out).replace('"Texas_DRC0010J_Vias0.3"', '"Texas_DRC0010J_NoVias"')
    t2 = t2.replace("PanHalo head board copy (2 thermal vias of 0.3 mm added;", "PanHalo M-E01 r2 copy without plated vias (")
    assert " thru_hole " not in t2
    open(os.path.join(FP, "Texas_DRC0010J_NoVias.kicad_mod"), "w").write(t2)


if __name__ == "__main__":
    os.makedirs(FP, exist_ok=True)
    write_symbols()
    esp_footprint()
    wago()
    buzzer()
    hole()
    copy_r1()
    print("wrote", sorted(os.listdir(FP)), "and e1r2.kicad_sym")
