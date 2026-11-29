#!/usr/bin/env python3
"""Envelope 3D models (STEP) for the M-E01 r2 parts that have no maker model here. Host Python with CadQuery.
KiCad places the model origin on the footprint origin: model X = footprint X, model Y = -footprint Y, Z up from
the board face the part sits on. Envelopes for fit checks only (outline and height), not exact shapes."""
import os
import cadquery as cq

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lib", "3d")


def wago_2060_452():
    """WAGO 2060-452/998-404: 13.1 x 7.9 x 4.5 (WAGO/CADENAS STEP read here: x 13.10, width 7.90, height 4.50
    including the 0.15 solder tabs). Wire entries: two holes dia 2.24 on the +x face at height 1.8, y +-2.0."""
    b = cq.Workplane("XY").box(13.1, 7.9, 4.5, centered=(True, True, False))
    for y in (-2.0, 2.0):
        b = b.cut(cq.Workplane("YZ", origin=(6.55, y, 1.8)).circle(1.12).extrude(-2.0))
    return b


def buzzer_5020():
    """5020-class transducer: envelope 5.0 x 5.5 x 2.3 (MLT-5020 5.0 x 5.5 x 2.0 per its EasyEDA land name;
    CUI CMT-5023S 2.3 tall, est.). Sound hole dia 1.0 on top."""
    b = cq.Workplane("XY").box(5.0, 5.5, 2.3, centered=(True, True, False))
    return b.cut(cq.Workplane("XY", origin=(0, 0, 2.3)).circle(0.5).extrude(-0.5))


def jst_ph_s2b():
    """JST S2B-PH-SM4-TB envelope: 8.0 x 7.7 (the KiCad footprint's fab outline x +-4.0, y -3.25..+4.45), 5.5 tall
    (JLCPCB listing 'Z-height' 5.5 [R8]; the shared envelope used 4.8, recalled). Mouth (opening) on the +y face
    in footprint coordinates = model -y."""
    b = cq.Workplane("XY").box(8.0, 7.7, 5.5, centered=(True, True, False)).translate((0, -(4.45 - 3.25) / 2, 0))
    return b.cut(cq.Workplane("XZ", origin=(0, -4.45, 2.8)).rect(5.0, 3.0).extrude(-4.0))


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for name, fn in (("WAGO_2060-452_998-404", wago_2060_452), ("Buzzer_5020", buzzer_5020),
                     ("JST_PH_S2B-PH-SM4-TB_env5.5", jst_ph_s2b)):
        cq.exporters.export(fn(), os.path.join(OUT, name + ".step"))
        print("wrote", name)
