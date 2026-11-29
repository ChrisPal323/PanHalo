#!/usr/bin/env python3
"""Simplified 3D models (STEP) for parts whose footprint has no model in KiCad's library.

Run on the host (needs CadQuery):   python3 make_models.py
Writes proto/pcb/lib/3d/<name>.step

KiCad places a footprint's model with the model origin on the footprint origin,
model X = footprint X, model Y = minus footprint Y, Z up from the board's top face.

Every model here is an ENVELOPE for fit checks in the CAD, not a datasheet-exact
part. Its main sizes and where each number comes from are listed with it. Replace
it with the maker's STEP (from LCSC or the maker's site) when one is available.
"""
import os

import cadquery as cq

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib", "3d")


def hro_type_c_31_m_12():
    """HRO TYPE-C-31-M-12, 16-pin USB-C receptacle, top mount.
    Body 8.94 x 7.30 mm: from the KiCad footprint's fab outline (x +-4.47, y +-3.65).
    Height 3.26 mm: RECALLED from the HRO drawing, unconfirmed.
    Opening 8.34 x 2.56 mm, 6.0 mm deep: USB Type-C receptacle opening (recalled).
    Shell legs and pegs sized to the footprint's slots (0.6 x 1.7, 0.6 x 1.2) and holes (0.65)."""
    W, L, H = 8.94, 7.30, 3.26
    body = cq.Workplane("XY").box(W, L, H, centered=(True, True, False))
    # receptacle opening in the front face (footprint +y = model -y)
    slot = (cq.Workplane("XZ", origin=(0, -L / 2, H / 2)).slot2D(8.34, 2.56).extrude(-6.0))
    body = body.cut(slot)
    tongue = cq.Workplane("XY").box(6.6, 5.2, 0.6).translate((0, -L / 2 + 2.9, H / 2))
    body = body.union(tongue)
    # shell legs through the board (footprint y -3.13 and +1.05 -> model y +3.13 and -1.05)
    for x in (-4.32, 4.32):
        body = body.union(cq.Workplane("XY").box(0.5, 1.5, 2.2, centered=(True, True, False))
                          .translate((x, 3.13, -1.9)))
        body = body.union(cq.Workplane("XY").box(0.5, 1.0, 2.2, centered=(True, True, False))
                          .translate((x, -1.05, -1.9)))
    # locating pegs (footprint y -2.6 -> model y +2.6)
    for x in (-2.89, 2.89):
        body = body.union(cq.Workplane("XY").circle(0.25).extrude(-0.9).translate((x, 2.6, 0)))
    # SMD leads at the rear (footprint y -4.045 -> model y +3.65 .. +4.6)
    for x, w in ((-3.25, 0.5), (-2.45, 0.5), (-1.75, 0.25), (-1.25, 0.25), (-0.75, 0.25), (-0.25, 0.25),
                 (0.25, 0.25), (0.75, 0.25), (1.25, 0.25), (1.75, 0.25), (2.45, 0.5), (3.25, 0.5)):
        body = body.union(cq.Workplane("XY").box(w, 0.95, 0.15, centered=(True, False, False))
                          .translate((x, L / 2, 0)))
    return body


def xkb_ts_1187a():
    """XKB TS-1187A-B-A-B, 5.1 x 5.1 mm SMD tactile switch.
    Body 5.1 x 5.1 mm: the KiCad footprint's fab outline (y +-2.55; x +-3.25 includes the leads).
    Height 1.5 mm overall: RECALLED from the XKB listing ("5.1 x 5.1 x 1.5 mm"), unconfirmed.
    Plunger diameter 2.4 mm: estimate. Leads to the four pads at x +-3.0, y +-1.875."""
    body = cq.Workplane("XY").box(5.1, 5.1, 1.1, centered=(True, True, False))
    body = body.union(cq.Workplane("XY").circle(1.2).extrude(0.4).translate((0, 0, 1.1)))
    for s in (-1, 1):                     # leads from the body side (|x| 2.55) to the pad's outer end (3.5)
        for y in (-1.875, 1.875):
            body = body.union(cq.Workplane("XY").box(0.95, 0.7, 0.15, centered=(True, True, False))
                              .translate((s * 3.025, -y, 0)))
    return body


def jst_s2b_ph_sm4_tb():
    """JST S2B-PH-SM4-TB, 2-pin PH (2.0 mm pitch) side-entry SMD header.
    Body footprint: the KiCad footprint's fab outline (x +-3.95, y -3.2 .. +4.4; the mating face is
    at footprint +y, i.e. model -y). Height 4.8 mm: RECALLED for PH side-entry headers, unconfirmed.
    Opening 5.0 x 3.4 mm, 4 mm deep: estimate (envelope only).
    Signal leads at x +-1.0 to the pads at footprint y -2.85; fitting nails at x +-3.35."""
    y0, y1 = -4.4, 3.2                    # model y (footprint y negated)
    H = 4.8
    body = cq.Workplane("XY").box(7.9, y1 - y0, H, centered=False).translate((-3.95, y0, 0))
    body = body.cut(cq.Workplane("XY").box(5.0, 4.0, 3.4, centered=False).translate((-2.5, y0, 0.7)))
    for x in (-1.0, 1.0):
        body = body.union(cq.Workplane("XY").box(0.64, 2.0, 0.2, centered=False).translate((x - 0.32, y1, 0)))
    for x in (-3.35, 3.35):
        body = body.union(cq.Workplane("XY").box(1.0, 2.6, 0.2, centered=False).translate((x - 0.5, -4.2, 0)))
    return body


MODELS = {
    "USB_C_Receptacle_HRO_TYPE-C-31-M-12": hro_type_c_31_m_12,
    "SW_Push_1P1T_XKB_TS-1187A": xkb_ts_1187a,
    "JST_PH_S2B-PH-SM4-TB_1x02-1MP_P2.00mm_Horizontal": jst_s2b_ph_sm4_tb,
}

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for name, fn in MODELS.items():
        shape = fn()
        path = os.path.abspath(os.path.join(OUT, name + ".step"))
        cq.exporters.export(shape, path)
        bb = shape.val().BoundingBox()
        print(f"wrote {path}  bbox x {bb.xmin:.2f}..{bb.xmax:.2f}  y {bb.ymin:.2f}..{bb.ymax:.2f}  z {bb.zmin:.2f}..{bb.zmax:.2f}")
