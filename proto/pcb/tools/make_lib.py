#!/usr/bin/env python3
"""Build the shared PanHalo project library (proto/pcb/lib) from KiCad's own library.

    python3 make_lib.py            (host or chroot; plain Python 3)

- panhalo_p1.pretty/: footprints copied from KiCad's library with one change each,
  listed in COPIES (today: a 3D model the official library does not have).
- panhalo_p1.kicad_sym: the project symbol library (created empty if missing;
  symbols drawn for P1 go here).
Models live in lib/3d/ and are referenced as ${KIPRJMOD}/../lib/3d/..., so every
project folder must sit directly in proto/pcb/.
"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.abspath(os.path.join(HERE, "..", "lib"))
SHARE = os.environ.get("KICAD_SHARE") or ("/usr/share/kicad" if os.path.isdir("/usr/share/kicad/footprints")
                                          else "/opt/kicad9-root/usr/share/kicad")

COPIES = [
    # (library, footprint, new 3D model file in lib/3d, why, silk y limit or None)
    # The HRO socket sits with its front flush with the board edge (footprint y = +3.65), so its
    # silkscreen, which the library draws out to y = +3.9, is trimmed to y = +3.2 (inside the board).
    ("Connector_USB", "USB_C_Receptacle_HRO_TYPE-C-31-M-12", "USB_C_Receptacle_HRO_TYPE-C-31-M-12.step",
     "KiCad 9.0.7 library has the footprint but no 3D model for this part; silk trimmed for a flush board edge",
     3.2),
    ("Button_Switch_SMD", "SW_Push_1P1T_XKB_TS-1187A", "SW_Push_1P1T_XKB_TS-1187A.step",
     "KiCad 9.0.7 library names a 3D model for this footprint that it does not ship; envelope model added",
     None),
    ("Connector_JST", "JST_PH_S2B-PH-SM4-TB_1x02-1MP_P2.00mm_Horizontal",
     "JST_PH_S2B-PH-SM4-TB_1x02-1MP_P2.00mm_Horizontal.step",
     "KiCad 9.0.7 library names a 3D model for this footprint that it does not ship; envelope model added",
     None),
]


def trim_silk(text, ymax):
    """Clamp the y of every F.SilkS line end to ymax (footprint coordinates)."""
    def fix(m):
        block = m.group(0)
        if '"F.SilkS"' not in block:
            return block
        return re.sub(r"\((start|end) ([-\d.]+) ([-\d.]+)\)",
                      lambda k: f"({k.group(1)} {k.group(2)} {min(float(k.group(3)), ymax):g})", block)
    return re.sub(r"\(fp_line\s+\(start[^()]*\)\s+\(end[^()]*\)\s+\(stroke\s+\(width[^()]*\)\s+\(type[^()]*\)\s*\)\s+"
                  r"\(layer \"[^\"]*\"\)", fix, text)


def main():
    os.makedirs(os.path.join(LIB, "panhalo_p1.pretty"), exist_ok=True)
    os.makedirs(os.path.join(LIB, "3d"), exist_ok=True)
    for lib, fp, model, why, silk_ymax in COPIES:
        src = os.path.join(SHARE, "footprints", lib + ".pretty", fp + ".kicad_mod")
        text = open(src, encoding="utf-8").read()
        new, n = re.subn(r'\(model "[^"]*"', f'(model "${{KIPRJMOD}}/../lib/3d/{model}"', text, count=1)
        if n != 1:
            raise SystemExit(f"{fp}: no model line found")
        if silk_ymax is not None:
            new = trim_silk(new, silk_ymax)
        new = new.replace('(descr "', f'(descr "PanHalo copy of {lib}:{fp} ({why}). ', 1)
        dst = os.path.join(LIB, "panhalo_p1.pretty", fp + ".kicad_mod")
        with open(dst, "w", encoding="utf-8") as f:
            f.write(new)
        print("wrote", dst)
    sym = os.path.join(LIB, "panhalo_p1.kicad_sym")
    if not os.path.exists(sym):
        with open(sym, "w") as f:
            f.write('(kicad_symbol_lib\n\t(version 20241209)\n\t(generator "panhalo_make_lib")\n'
                    '\t(generator_version "9.0")\n)\n')
        print("wrote", sym)


if __name__ == "__main__":
    main()
