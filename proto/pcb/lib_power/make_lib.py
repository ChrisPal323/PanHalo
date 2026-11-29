#!/usr/bin/env python3
"""Project library for the P1 power board (M-E02) and the Hall board (M-E03).

    python3 make_lib.py          (host Python with CadQuery; KiCad's libraries are read from the chroot)

Writes, next to this file:
  pwr.kicad_sym   symbols KiCad 9.0.7 does not have: TPS61088 (RHL), TPS259621 (DDA), TMAG5231 (X2SON)
  pwr.pretty/     footprint copies from KiCad's library, each changed only as listed in FOOTPRINTS
                  (a 3D model added, or a mating-plug envelope added for the CAD fit check)
  3d/             envelope STEP models (boxes with the datasheet or estimated sizes listed below)

This library is kept apart from proto/pcb/lib (the head board's), so the two board jobs cannot overwrite
each other's files. Projects reference it as ${KIPRJMOD}/../lib_power/.

Every envelope model is for fit checks only, not a datasheet-exact part. KiCad places a model with
model X = footprint X, model Y = minus footprint Y, Z up from the board's top face.
"""
import os
import re
import uuid

import cadquery as cq

HERE = os.path.dirname(os.path.abspath(__file__))
SHARE = "/opt/kicad9-root/usr/share/kicad" if os.path.isdir("/opt/kicad9-root/usr/share/kicad") else "/usr/share/kicad"
FP_SRC = os.path.join(SHARE, "footprints")
M3D = "${KIPRJMOD}/../lib_power/3d/"
KM3D = "${KICAD9_3DMODEL_DIR}/"


# ------------------------------------------------------------------ envelope models
def box(x0, x1, y0, y1, z0, z1):
    return cq.Workplane("XY").box(x1 - x0, y1 - y0, z1 - z0, centered=False).translate((x0, y0, z0))


def m_rhl():
    """TI RHL0020A VQFN-20, 3.5 x 4.5 x 1.0 mm (TI package outline, body 3.5 x 4.5 [WEB: JLC lists 3.6 x 4.6
    with tolerance]); pin-1 dimple at footprint (-0.75, -2.15) -> model (-0.75, +2.15)."""
    b = box(-1.75, 1.75, -2.25, 2.25, 0, 0.9)
    return b.cut(cq.Workplane("XY").circle(0.25).extrude(0.2).translate((-1.1, 1.6, 0.8)))


def m_dda():
    """TI DDA HSOIC-8 PowerPAD: body 3.9 x 4.9 x 1.6 mm, leads to 6.0 mm (JEDEC MS-012 class, rec)."""
    b = box(-1.95, 1.95, -2.45, 2.45, 0.1, 1.6)
    for i in range(4):
        y = -1.905 + i * 1.27
        for s in (-1, 1):
            b = b.union(box(s * 1.95 if s > 0 else -3.0, 3.0 if s > 0 else -1.95, y - 0.2, y + 0.2, 0, 0.25))
    return b.cut(cq.Workplane("XY").circle(0.3).extrude(0.2).translate((-1.3, 1.8, 1.45)))


def m_xy308(n):
    """2.54 mm fixed screw terminal, 308 family (DEGSON DG308-2.54, Xinya XY308-2.54): body from KiCad's
    XY308 fab outline (x -1.52 .. (n-1)*2.54+1.52, footprint y -3.1 .. +3.4), height 8.5 mm (est.: Phoenix
    MPT 0,5 class, UNCONFIRMED for DG308). Wire openings 1.8 x 1.8 mm in the footprint +y face (est.,
    the side KiCad's generator marks with the pin-1 triangle; the Phoenix MPT model in KiCad has its openings
    on that side too), screw heads on top. Pins 0.8 mm square, 3.5 mm below the board."""
    x1 = (n - 1) * 2.54 + 1.52
    b = box(-1.52, x1, -3.4, 3.1, 0, 8.5)      # model y = -footprint y
    for i in range(n):
        x = i * 2.54
        b = b.cut(box(x - 0.9, x + 0.9, -3.45, -0.6, 1.3, 3.1))          # wire opening, footprint +y face
        b = b.cut(cq.Workplane("XY").circle(0.85).extrude(0.6).translate((x, 0.3, 7.9)))   # screw slot area
        b = b.union(box(x - 0.4, x + 0.4, -0.4, 0.4, -3.5, 0))
    return b


def m_mc_plug(n):
    """Pluggable plug for a 3.5 mm horizontal header (DEGSON 15EDGK-3.5 / Phoenix MC 1,5/n-ST-3,5) as it sits
    when plugged into a Phoenix MC 1,5/n-G-3,5 footprint header. Phoenix 4-pole plug: 14 mm wide, 11.1 mm high,
    16.1 mm long [WEB Phoenix 1840382]. Position (est.): it enters the header 6.5 mm, so it runs from footprint
    y +1.5 to +17.6; its underside 0.6 mm above the board; top at 11.7 mm. Wires leave its back face."""
    w = n * 3.5
    x0 = -1.75
    return box(x0, x0 + w, -17.6, -1.5, 0.6, 11.7)


def m_xh_housing(n):
    """JST XHP-n housing as it sits when mated on a B..B-XH-A vertical header: width (n-1)*2.5 + 4.9 [rec],
    inside the 7.0 mm header, top at 9.8 mm above the board (est., UNCONFIRMED). Wires leave the top."""
    return box(-2.2, (n - 1) * 2.5 + 2.2, -2.6, 2.0, 2.0, 9.8)


def m_ph_housing(n):
    """JST PHR-n housing mated on a B..B-PH-K vertical header: width (n-1)*2 + 3.9 [rec], top at 7.4 mm
    above the board (est., UNCONFIRMED)."""
    return box(-1.95, (n - 1) * 2.0 + 1.95, -2.3, 1.6, 1.5, 7.4)


def m_sh_housing(n):
    """JST SHR-0nV-S housing mated on a BM0nB-SRSS-TB vertical header (Qwiic cable): width n + 2.0 mm, top at
    4.6 mm above the board (est., UNCONFIRMED; header 4.32 mm by KiCad's model). Wires leave the top."""
    return box(-(n + 2.0) / 2, (n + 2.0) / 2, -1.0, 1.0, 1.0, 4.6)


def m_x2son4():
    """TI DMR X2SON-4, 1.1 x 1.4 x 0.4 mm max (TMAG5231 [WEB: DigiKey 4-X2SON 1.1x1.4]); pin-1 mark."""
    b = box(-0.55, 0.55, -0.7, 0.7, 0, 0.4)
    return b.cut(cq.Workplane("XY").circle(0.1).extrude(0.05).translate((-0.3, 0.45, 0.36)))


def m_rgf40():
    """TI RGF0040 VQFN-40, 7.0 x 5.0 x 1.0 mm max (MCF8316A [web: 7 x 5 x 1 mm, 0.5 mm pitch]); pin 1 at the
    footprint's top-left corner (footprint (-3.0, -2.0) -> model (-3.0, +2.0))."""
    b = box(-3.5, 3.5, -2.5, 2.5, 0, 1.0)
    return b.cut(cq.Workplane("XY").circle(0.3).extrude(0.2).translate((-2.9, 1.9, 0.9)))


def m_ph_sm4_3():
    """JST S3B-PH-SM4-TB, 3-pin PH side-entry SMD header with its PHR-3 housing mated (Hall board E3-J1).
    Body 9.9 mm wide (2.0 x 2 + 5.9, JST's A dimension [rec]), from footprint y -3.2 to +4.4 (as KiCad's 2-pin fab
    outline), height 4.8 mm [rec, as TOOLING's S2B envelope]; the mated housing sticks out about 6 mm beyond the
    mating face (footprint +y, model -y) at the same height (est.). Envelope for fit checks only."""
    body = box(-4.95, 4.95, -4.4, 3.2, 0, 4.8)
    plug = box(-3.95, 3.95, -10.4, -4.4, 0.6, 4.6)
    return body.union(plug)


def m_shunt_jumper():
    """2.54 mm jumper shunt on a 1x2 vertical header: 5.0 x 2.5 x 6.0 mm sitting on the 2.5 mm plastic,
    top at 8.5 mm (rec). Bought separately; shown for the CAD fit check only."""
    return box(-1.25, 1.25, -3.8, 1.25, 2.5, 8.5)


MODELS = {
    "PWR_RHL20_envelope": m_rhl,
    "PWR_DDA8_envelope": m_dda,
    "PWR_XY308-2.54-2P_envelope": lambda: m_xy308(2),
    "PWR_XY308-2.54-3P_envelope": lambda: m_xy308(3),
    "PWR_MC-ST-3.5-4P_plug_envelope": lambda: m_mc_plug(4),
    "PWR_XHP-12_housing_envelope": lambda: m_xh_housing(12),
    "PWR_XHP-2_housing_envelope": lambda: m_xh_housing(2),
    "PWR_PHR-7_housing_envelope": lambda: m_ph_housing(7),
    "PWR_jumper_shunt_envelope": m_shunt_jumper,
    "PWR_MC-ST-3.5-2P_plug_envelope": lambda: m_mc_plug(2),
    "PWR_PHR-3_housing_envelope": lambda: m_ph_housing(3),
    "PWR_SHR-04_housing_envelope": lambda: m_sh_housing(4),
    "PWR_X2SON4_envelope": m_x2son4,
    "PWR_RGF40_envelope": m_rgf40,
    "PWR_MC-ST-3.5-3P_plug_envelope": lambda: m_mc_plug(3),
    "PWR_PH-SM4-3P_withHousing_envelope": m_ph_sm4_3,
}

# ------------------------------------------------------------------ footprint copies
# (new name, source lib, source footprint, [models to use], extra silk lines, why)
FOOTPRINTS = [
    ("PWR_TPS61088_RHL-20", "Package_DFN_QFN", "Texas_VQFN-RHL-20",
     [M3D + "PWR_RHL20_envelope.step"], [],
     "KiCad names a 3D model it does not ship; envelope added; thermal vias (0.3 mm) are placed by the board script"),
    ("PWR_TPS2596_DDA-8_ThermalVias", "Package_SO", "TI_SO-PowerPAD-8_ThermalVias",
     [M3D + "PWR_DDA8_envelope.step"], [], "KiCad names a 3D model it does not ship; envelope added"),
    ("PWR_TPS2596_DDA-8", "Package_SO", "TI_SO-PowerPAD-8",
     [M3D + "PWR_DDA8_envelope.step"], [],
     "power board rev C: no vias in the thermal pad (the eFuse loses under 0.07 W; on the bottom side under J3's "
     "plug its vias would be plated holes inside J3's courtyard); KiCad names a 3D model it does not ship"),
    ("PWR_ScrewTerminal_DG308-2.54-2P_WiresToPlusY", "TerminalBlock",
     "TerminalBlock_Xinya_XY308-2.54-2P_1x02_P2.54mm_Horizontal",
     [M3D + "PWR_XY308-2.54-2P_envelope.step"], ["WIRES"], "no 3D model in KiCad; envelope added; WIRES mark"),
    ("PWR_ScrewTerminal_DG308-2.54-3P_WiresToPlusY", "TerminalBlock",
     "TerminalBlock_Xinya_XY308-2.54-3P_1x03_P2.54mm_Horizontal",
     [M3D + "PWR_XY308-2.54-3P_envelope.step"], ["WIRES"], "no 3D model in KiCad; envelope added; WIRES mark"),
    ("PWR_Pluggable_MC-G-3.5-4P_Horizontal_withPlug", "Connector_Phoenix_MC",
     "PhoenixContact_MC_1,5_4-G-3.5_1x04_P3.50mm_Horizontal",
     [KM3D + "Connector_Phoenix_MC.3dshapes/PhoenixContact_MC_1,5_4-G-3.5_1x04_P3.50mm_Horizontal.step",
      M3D + "PWR_MC-ST-3.5-4P_plug_envelope.step"], [], "plug envelope added for the CAD (plug not fitted by JLC)"),
    ("PWR_Pluggable_MC-G-3.5-3P_Horizontal_withPlug", "Connector_Phoenix_MC",
     "PhoenixContact_MC_1,5_3-G-3.5_1x03_P3.50mm_Horizontal",
     [KM3D + "Connector_Phoenix_MC.3dshapes/PhoenixContact_MC_1,5_3-G-3.5_1x03_P3.50mm_Horizontal.step",
      M3D + "PWR_MC-ST-3.5-3P_plug_envelope.step"], [], "plug envelope added for the CAD (plug not fitted by JLC)"),
    ("PWR_JST_PH_S3B-PH-SM4-TB_withHousing", "Connector_JST", "JST_PH_S3B-PH-SM4-TB_1x03-1MP_P2.00mm_Horizontal",
     [M3D + "PWR_PH-SM4-3P_withHousing_envelope.step"], [],
     "KiCad names a 3D model it does not ship; envelope of the header with its housing added"),
    ("PWR_JST_XH_B12B-XH-A_withHousing", "Connector_JST", "JST_XH_B12B-XH-A_1x12_P2.50mm_Vertical",
     [KM3D + "Connector_JST.3dshapes/JST_XH_B12B-XH-A_1x12_P2.50mm_Vertical.step",
      M3D + "PWR_XHP-12_housing_envelope.step"], [], "mated-housing envelope added for the CAD"),
    ("PWR_JST_XH_B2B-XH-A_withHousing", "Connector_JST", "JST_XH_B2B-XH-A_1x02_P2.50mm_Vertical",
     [KM3D + "Connector_JST.3dshapes/JST_XH_B2B-XH-A_1x02_P2.50mm_Vertical.step",
      M3D + "PWR_XHP-2_housing_envelope.step"], [], "mated-housing envelope added for the CAD"),
    ("PWR_JST_PH_B7B-PH-K_withHousing", "Connector_JST", "JST_PH_B7B-PH-K_1x07_P2.00mm_Vertical",
     [KM3D + "Connector_JST.3dshapes/JST_PH_B7B-PH-K_1x07_P2.00mm_Vertical.step",
      M3D + "PWR_PHR-7_housing_envelope.step"], [], "mated-housing envelope added for the CAD"),
    ("PWR_Pluggable_MC-G-3.5-2P_Horizontal_withPlug", "Connector_Phoenix_MC",
     "PhoenixContact_MC_1,5_2-G-3.5_1x02_P3.50mm_Horizontal",
     [KM3D + "Connector_Phoenix_MC.3dshapes/PhoenixContact_MC_1,5_2-G-3.5_1x02_P3.50mm_Horizontal.step",
      M3D + "PWR_MC-ST-3.5-2P_plug_envelope.step"], [], "plug envelope added for the CAD (plug not fitted by JLC)"),
    ("PWR_JST_PH_B3B-PH-K_withHousing", "Connector_JST", "JST_PH_B3B-PH-K_1x03_P2.00mm_Vertical",
     [KM3D + "Connector_JST.3dshapes/JST_PH_B3B-PH-K_1x03_P2.00mm_Vertical.step",
      M3D + "PWR_PHR-3_housing_envelope.step"], [], "mated-housing envelope added for the CAD"),
    ("PWR_JST_SH_BM04B-SRSS-TB_withHousing", "Connector_JST", "JST_SH_BM04B-SRSS-TB_1x04-1MP_P1.00mm_Vertical",
     [KM3D + "Connector_JST.3dshapes/JST_SH_BM04B-SRSS-TB_1x04-1MP_P1.00mm_Vertical.step",
      M3D + "PWR_SHR-04_housing_envelope.step"], [], "mated-housing envelope added for the CAD"),
    ("PWR_TMAG5231_X2SON-4", "Package_SON", "Texas_X2SON-4-1EP_1.1x1.4mm_P0.5mm_EP0.8x0.6mm",
     [M3D + "PWR_X2SON4_envelope.step"], [], "KiCad names a 3D model it does not ship; envelope added"),
    ("PWR_PinHeader_1x02_P2.54mm_Vertical_withShunt", "Connector_PinHeader_2.54mm", "PinHeader_1x02_P2.54mm_Vertical",
     [KM3D + "Connector_PinHeader_2.54mm.3dshapes/PinHeader_1x02_P2.54mm_Vertical.step",
      M3D + "PWR_jumper_shunt_envelope.step"], [], "jumper-shunt envelope added for the CAD"),
]


def model_block(path):
    return (f'\t(model "{path}"\n\t\t(offset\n\t\t\t(xyz 0 0 0)\n\t\t)\n\t\t(scale\n\t\t\t(xyz 1 1 1)\n\t\t)\n'
            f'\t\t(rotate\n\t\t\t(xyz 0 0 0)\n\t\t)\n\t)\n')


def copy_fp(new, lib, src, models, marks, why):
    text = open(os.path.join(FP_SRC, lib + ".pretty", src + ".kicad_mod"), encoding="utf-8").read()
    # drop every existing model block, then append ours before the final paren
    text = re.sub(r'\t\(model "[^"]*"\s*\(offset\s*\(xyz[^)]*\)\s*\)\s*\(scale\s*\(xyz[^)]*\)\s*\)\s*'
                  r'\(rotate\s*\(xyz[^)]*\)\s*\)\s*\)\n', "", text)
    if "(model " in text:
        raise SystemExit(f"{src}: a model block was not removed")
    text = re.sub(r'^\(footprint "[^"]*"', f'(footprint "{new}"', text, count=1)
    text = text.replace('(descr "', f'(descr "PanHalo power/Hall board copy of {lib}:{src} ({why}). ', 1)
    extra = ""
    if marks:
        # Screw terminals: the wire openings are on the footprint's +y side. Remove the silkscreen lines inside
        # the body and the pin-1 triangle outside it (it would sit at the board's straight edge), and write the
        # word WIRES inside the outline on the opening side, so the assembler cannot fit the part reversed.
        def keep(m):
            blk = m.group(0)
            if '"F.SilkS"' not in blk:
                return blk
            ys = [float(v) for v in re.findall(r'\((?:start|end|xy) [-\d.]+ ([-\d.]+)\)', blk)]
            if blk.lstrip().startswith("(fp_poly"):
                return ""
            if ys and all(abs(y - ys[0]) < 1e-6 for y in ys) and ys[0] in (-1.5, 1.6, 2.6):
                return ""
            return blk
        text = re.sub(r'\t\(fp_(?:line|poly)\s.*?\n\t\)\n', keep, text, flags=re.S)
    for m in marks:
        xs = [float(a) for a in re.findall(r'\(pad "\d+" thru_hole \w+\s*\(at ([-\d.]+) ', text)]
        xc = (min(xs) + max(xs)) / 2 if xs else 0
        extra += (f'\t(fp_text user "{m}"\n\t\t(at {xc:.3f} 2.35 0)\n\t\t(layer "F.SilkS")\n'
                  f'\t\t(uuid "{uuid.uuid5(uuid.NAMESPACE_URL, "panhalo/" + new + "/" + m)}")\n'
                  f'\t\t(effects\n\t\t\t(font\n\t\t\t\t(size 1 1)\n\t\t\t\t(thickness 0.15)\n\t\t\t)\n\t\t)\n\t)\n')
    body = text.rstrip()
    assert body.endswith(")")
    body = body[:-1] + extra + "".join(model_block(m) for m in models) + ")\n"
    with open(os.path.join(HERE, "pwr.pretty", new + ".kicad_mod"), "w", encoding="utf-8") as f:
        f.write(body)



# ------------------------------------------------------------------ drawn footprint: TI RGF0040 (MCF8316A)
RGF_NOTE = ("TI RGF0040 VQFN-40 7.0 x 5.0 mm, 0.5 mm pitch, drawn for PanHalo (no KiCad footprint exists). "
            "Pin numbering 1-8 left side top to bottom, 9-20 bottom side left to right, 21-28 right side bottom to "
            "top, 29-40 top side right to left (TI counter-clockwise order; the 8/12/8/12 split follows from the "
            "MCF8316A pin table seen in web search results: VM 9-11, PGND 12/15/18, OUTA-C 13-20 on one long side). "
            "Lands 0.25 x 0.75 mm (terminal 0.4 mm assumed, toe 0.3, heel 0.05); thermal land 5.3 x 3.3 mm, smaller "
            "than the about 5.5 x 3.5 mm exposed pad (UNCONFIRMED), 24 vias 0.3/0.6 mm at 0.8 mm, paste 58 %. "
            "CHECK against TI's RGF0040E land pattern and JLCPCB's footprint preview before ordering.")


def _u(tag):
    return str(uuid.uuid5(uuid.NAMESPACE_URL, "panhalo/rgf40/" + tag))


def rgf40_footprint():
    name = "PWR_TI_RGF0040_VQFN-40_7x5mm_P0.5mm_EP5.3x3.3mm_ThermalVias"
    out = [f'(footprint "{name}"\n\t(version 20241229)\n\t(generator "pcbnew")\n\t(generator_version "9.0")\n'
           f'\t(layer "F.Cu")\n\t(descr "{RGF_NOTE}")\n\t(tags "RGF0040 VQFN-40 MCF8316A")\n']

    def prop(k, v, x, y, layer, hide=False):
        h = "\n\t\t(hide yes)" if hide else ""
        return (f'\t(property "{k}" "{v}"\n\t\t(at {x} {y} 0)\n\t\t(layer "{layer}"){h}\n\t\t(uuid "{_u(k)}")\n'
                f'\t\t(effects\n\t\t\t(font\n\t\t\t\t(size 1 1)\n\t\t\t\t(thickness 0.15)\n\t\t\t)\n\t\t)\n\t)\n')
    out.append(prop("Reference", "REF**", 0, -4.0, "F.SilkS"))
    out.append(prop("Value", "MCF8316A", 0, 4.0, "F.Fab"))
    out.append(prop("Datasheet", "https://www.ti.com/lit/ds/symlink/mcf8316a.pdf", 0, 0, "F.Fab", True))
    out.append(prop("Description", "MCF8316A VQFN-40 RGF", 0, 0, "F.Fab", True))
    out.append("\t(attr smd)\n")

    def line(a, b, layer, w, tag):
        return (f'\t(fp_line\n\t\t(start {a[0]} {a[1]})\n\t\t(end {b[0]} {b[1]})\n\t\t(stroke\n\t\t\t(width {w})\n'
                f'\t\t\t(type solid)\n\t\t)\n\t\t(layer "{layer}")\n\t\t(uuid "{_u(tag)}")\n\t)\n')
    # fab body with chamfered pin-1 corner
    fab = [(-2.5, -2.5), (3.5, -2.5), (3.5, 2.5), (-3.5, 2.5), (-3.5, -1.5), (-2.5, -2.5)]
    for i in range(len(fab) - 1):
        out.append(line(fab[i], fab[i + 1], "F.Fab", 0.1, f"fab{i}"))
    # courtyard
    cy = [(-4.05, -3.05), (4.05, -3.05), (4.05, 3.05), (-4.05, 3.05), (-4.05, -3.05)]
    for i in range(4):
        out.append(line(cy[i], cy[i + 1], "F.CrtYd", 0.05, f"cy{i}"))
    # silkscreen corner marks (outside the lands) and a pin-1 mark
    for k, (cx, cy_) in enumerate(((3.61, -2.61), (3.61, 2.61), (-3.61, 2.61))):
        sx = 1 if cx > 0 else -1
        sy = 1 if cy_ > 0 else -1
        out.append(line((cx - sx * 0.45, cy_), (cx, cy_), "F.SilkS", 0.12, f"s{k}a"))
        out.append(line((cx, cy_), (cx, cy_ - sy * 0.45), "F.SilkS", 0.12, f"s{k}b"))
    out.append(line((-3.61, -2.61), (-3.2, -2.61), "F.SilkS", 0.12, "p1a"))
    out.append(f'\t(fp_circle\n\t\t(center -4.25 -2.25)\n\t\t(end -4.0 -2.25)\n\t\t(stroke\n\t\t\t(width 0.12)\n'
               f'\t\t\t(type solid)\n\t\t)\n\t\t(fill yes)\n\t\t(layer "F.SilkS")\n\t\t(uuid "{_u("p1dot")}")\n\t)\n')

    def pad(num, x, y, w, h, tag):
        return (f'\t(pad "{num}" smd roundrect\n\t\t(at {x:.3f} {y:.3f})\n\t\t(size {w} {h})\n'
                f'\t\t(layers "F.Cu" "F.Mask" "F.Paste")\n\t\t(roundrect_rratio 0.25)\n\t\t(uuid "{_u(tag)}")\n\t)\n')
    for i in range(1, 9):
        out.append(pad(i, -3.425, -1.75 + 0.5 * (i - 1), 0.75, 0.25, f"p{i}"))
    for i in range(9, 21):
        out.append(pad(i, -2.75 + 0.5 * (i - 9), 2.425, 0.25, 0.75, f"p{i}"))
    for i in range(21, 29):
        out.append(pad(i, 3.425, 1.75 - 0.5 * (i - 21), 0.75, 0.25, f"p{i}"))
    for i in range(29, 41):
        out.append(pad(i, 2.75 - 0.5 * (i - 29), -2.425, 0.25, 0.75, f"p{i}"))
    # thermal land (no paste on the copper pad itself), paste windows, vias
    out.append(f'\t(pad "41" smd rect\n\t\t(at 0 0)\n\t\t(size 5.3 3.3)\n\t\t(layers "F.Cu" "F.Mask")\n'
               f'\t\t(uuid "{_u("ep")}")\n\t)\n')
    k = 0
    for x in (-1.75, 0.0, 1.75):
        for y in (-0.8, 0.8):
            out.append(f'\t(pad "" smd rect\n\t\t(at {x} {y})\n\t\t(size 1.4 1.2)\n\t\t(layers "F.Paste")\n'
                       f'\t\t(uuid "{_u("paste%d" % k)}")\n\t)\n')
            k += 1
    k = 0
    for x in (-2.0, -1.2, -0.4, 0.4, 1.2, 2.0):
        for y in (-1.2, -0.4, 0.4, 1.2):
            out.append(f'\t(pad "41" thru_hole circle\n\t\t(at {x} {y})\n\t\t(size 0.6 0.6)\n\t\t(drill 0.3)\n'
                       f'\t\t(layers "*.Cu")\n\t\t(remove_unused_layers no)\n\t\t(zone_connect 2)\n'
                       f'\t\t(uuid "{_u("via%d" % k)}")\n\t)\n')
            k += 1
    out.append(model_block(M3D + "PWR_RGF40_envelope.step"))
    out.append(")\n")
    with open(os.path.join(HERE, "pwr.pretty", name + ".kicad_mod"), "w", encoding="utf-8") as f:
        f.write("".join(out))
    return name


def peg_hole_footprint():
    """A plain 3.2 mm non-plated hole for a printed locating peg (Hall board), courtyard r 1.85 (no screw head)."""
    name = "PWR_PegHole_3.2mm_NPTH"
    u = lambda t: str(uuid.uuid5(uuid.NAMESPACE_URL, "panhalo/peghole/" + t))
    txt = (f'(footprint "{name}"\n\t(version 20241229)\n\t(generator "pcbnew")\n\t(generator_version "9.0")\n'
           f'\t(layer "F.Cu")\n\t(descr "Plain 3.2 mm hole for a printed locating peg (PanHalo Hall board); no screw")\n'
           f'\t(property "Reference" "H**"\n\t\t(at 0 -2.5 0)\n\t\t(layer "F.Fab")\n\t\t(uuid "{u("ref")}")\n'
           f'\t\t(effects\n\t\t\t(font\n\t\t\t\t(size 1 1)\n\t\t\t\t(thickness 0.15)\n\t\t\t)\n\t\t)\n\t)\n'
           f'\t(property "Value" "peg"\n\t\t(at 0 2.5 0)\n\t\t(layer "F.Fab")\n\t\t(uuid "{u("val")}")\n'
           f'\t\t(effects\n\t\t\t(font\n\t\t\t\t(size 1 1)\n\t\t\t\t(thickness 0.15)\n\t\t\t)\n\t\t)\n\t)\n'
           f'\t(attr exclude_from_pos_files exclude_from_bom)\n'
           f'\t(fp_circle\n\t\t(center 0 0)\n\t\t(end 1.85 0)\n\t\t(stroke\n\t\t\t(width 0.05)\n\t\t\t(type solid)\n\t\t)\n'
           f'\t\t(fill no)\n\t\t(layer "F.CrtYd")\n\t\t(uuid "{u("cy")}")\n\t)\n'
           f'\t(pad "" np_thru_hole circle\n\t\t(at 0 0)\n\t\t(size 3.2 3.2)\n\t\t(drill 3.2)\n'
           f'\t\t(layers "*.Cu" "*.Mask")\n\t\t(uuid "{u("pad")}")\n\t)\n)\n')
    with open(os.path.join(HERE, "pwr.pretty", name + ".kicad_mod"), "w", encoding="utf-8") as f:
        f.write(txt)
    return name

# ------------------------------------------------------------------ symbols
def pin(kind, x, y, ang, name, num, hide=False, length=2.54):
    x, y = round(x, 4), round(y, 4)
    h = " (hide yes)" if hide else ""
    return (f'\t\t\t(pin {kind} line\n\t\t\t\t(at {x} {y} {ang})\n\t\t\t\t(length {length}){h}\n'
            f'\t\t\t\t(name "{name}"\n\t\t\t\t\t(effects\n\t\t\t\t\t\t(font\n\t\t\t\t\t\t\t(size 1.27 1.27)\n'
            f'\t\t\t\t\t\t)\n\t\t\t\t\t)\n\t\t\t\t)\n\t\t\t\t(number "{num}"\n\t\t\t\t\t(effects\n'
            f'\t\t\t\t\t\t(font\n\t\t\t\t\t\t\t(size 1.27 1.27)\n\t\t\t\t\t\t)\n\t\t\t\t\t)\n\t\t\t\t)\n\t\t\t)\n')


def prop(k, v, x, y, hide=False):
    h = "\n\t\t\t\t(hide yes)" if hide else ""
    return (f'\t\t(property "{k}" "{v}"\n\t\t\t(at {x} {y} 0)\n\t\t\t(effects\n\t\t\t\t(font\n'
            f'\t\t\t\t\t(size 1.27 1.27)\n\t\t\t\t)'
            f'{h}\n\t\t\t)\n\t\t)\n')


def symbol(name, ref, fp, ds, descr, w, h, pins):
    w, h = round(w, 4), round(h, 4)
    s = f'\t(symbol "{name}"\n\t\t(pin_names\n\t\t\t(offset 1.016)\n\t\t)\n\t\t(exclude_from_sim no)\n' \
        f'\t\t(in_bom yes)\n\t\t(on_board yes)\n'
    s += prop("Reference", ref, 0, h / 2 + 1.27)
    s += prop("Value", name, 0, -h / 2 - 1.27)
    s += prop("Footprint", fp, 0, 0, True)
    s += prop("Datasheet", ds, 0, 0, True)
    s += prop("Description", descr, 0, 0, True)
    s += (f'\t\t(symbol "{name}_0_1"\n\t\t\t(rectangle\n\t\t\t\t(start {-w/2} {h/2})\n\t\t\t\t(end {w/2} {-h/2})\n'
          f'\t\t\t\t(stroke\n\t\t\t\t\t(width 0.254)\n\t\t\t\t\t(type default)\n\t\t\t\t)\n'
          f'\t\t\t\t(fill\n\t\t\t\t\t(type background)\n\t\t\t\t)\n\t\t\t)\n\t\t)\n')
    s += f'\t\t(symbol "{name}_1_1"\n' + "".join(pins) + '\t\t)\n\t\t(embedded_fonts no)\n\t)\n'
    return s


def symbols():
    W, H = 22.86, 30.48
    xl, xr = -W / 2 - 2.54, W / 2 + 2.54
    tps61088 = symbol(
        "TPS61088RHL", "U", "lib_power:PWR_TPS61088_RHL-20",
        "https://www.ti.com/lit/ds/symlink/tps61088.pdf",
        "TI TPS61088 10-A synchronous boost, 2.7-12 V in, 4.5-12.6 V out, VQFN-20 RHL. Pins from TI's pin table "
        "[web search summary, 24 Nov 2026]; pins 11 and 12 taken as NC by elimination (confirm on SLVSCM8D).",
        W, H, [
            pin("power_in", xl, 12.7, 0, "VIN", "9"),
            pin("input", xl, 7.62, 0, "EN", "2"),
            pin("input", xl, 2.54, 0, "MODE", "13"),
            pin("passive", xl, -2.54, 0, "SS", "10"),
            pin("passive", xl, -7.62, 0, "ILIM", "19"),
            pin("passive", xl, -12.7, 0, "COMP", "18"),
            pin("passive", xr, 12.7, 180, "SW", "4"),
            pin("passive", xr, 12.7, 180, "SW", "5", hide=True),
            pin("passive", xr, 12.7, 180, "SW", "6", hide=True),
            pin("passive", xr, 12.7, 180, "SW", "7", hide=True),
            pin("passive", xr, 7.62, 180, "BOOT", "8"),
            pin("passive", xr, 2.54, 180, "FSW", "3"),
            pin("power_out", xr, -2.54, 180, "VOUT", "14"),
            pin("passive", xr, -2.54, 180, "VOUT", "15", hide=True),
            pin("passive", xr, -2.54, 180, "VOUT", "16", hide=True),
            pin("input", xr, -7.62, 180, "FB", "17"),
            pin("power_out", xr, -12.7, 180, "VCC", "1"),
            pin("power_in", -5.08, -H / 2 - 2.54, 90, "AGND", "20"),
            pin("power_in", 0, -H / 2 - 2.54, 90, "PGND", "21"),
            pin("no_connect", 5.08, -H / 2 - 2.54, 90, "NC", "11"),
            pin("no_connect", 7.62, -H / 2 - 2.54, 90, "NC", "12"),
        ])
    W2, H2 = 17.78, 15.24
    xl2, xr2 = -W2 / 2 - 2.54, W2 / 2 + 2.54
    tps2596 = symbol(
        "TPS259621DDA", "U", "lib_power:PWR_TPS2596_DDA-8_ThermalVias",
        "https://www.ti.com/lit/ds/symlink/tps2596.pdf",
        "TI TPS2596 eFuse 2.7-19 V, 0.13-2 A adjustable current limit, auto-retry (TPS259621), HSOIC-8 DDA. "
        "Pins 1, 2, 8 from TI's pin table, 3-7 from a SparkFun kit manual [web search summaries, 24 Nov 2026].",
        W2, H2, [
            pin("power_in", xl2, 5.08, 0, "IN", "4"),
            pin("input", xl2, 0, 0, "EN/UVLO", "3"),
            pin("passive", xl2, -5.08, 0, "dVdT", "2"),
            pin("power_out", xr2, 5.08, 180, "OUT", "5"),
            pin("open_collector", xr2, 0, 180, "~{FLT}", "6"),
            pin("passive", xr2, -5.08, 180, "ILM", "7"),
            pin("passive", -2.54, H2 / 2 + 2.54, 270, "OVCSEL", "8"),
            pin("power_in", -2.54, -H2 / 2 - 2.54, 90, "GND", "1"),
            pin("power_in", 2.54, -H2 / 2 - 2.54, 90, "EP", "9"),
        ])
    W3, H3 = 10.16, 7.62
    tmag = symbol(
        "TMAG5231_X2SON", "U", "lib_power:PWR_TMAG5231_X2SON-4",
        "https://www.ti.com/lit/ds/symlink/tmag5231.pdf",
        "TI TMAG5231 low-power omnipolar Hall switch, push-pull, X2SON-4 (DMR). Pins 1 GND, 2 NC, 3 OUT, 4 VCC, "
        "thermal pad NC (float or GND) [web search summaries of TI SLYS042D, 27 Nov 2026]. C1D: active low, 3 mT, 20 Hz.",
        W3, H3, [
            pin("power_in", -W3 / 2 - 2.54, 2.54, 0, "VCC", "4"),
            pin("output", W3 / 2 + 2.54, 0, 180, "OUT", "3"),
            pin("power_in", -2.54, -H3 / 2 - 2.54, 90, "GND", "1"),
            pin("passive", 0, -H3 / 2 - 2.54, 90, "EP", "5"),
            pin("no_connect", 2.54, -H3 / 2 - 2.54, 90, "NC", "2"),
        ])

    W4, H4 = 27.94, 50.8
    xl4, xr4 = -W4 / 2 - 2.54, W4 / 2 + 2.54
    yb = -H4 / 2 - 2.54
    mcf = symbol(
        "MCF8316A_RGF", "U", "lib_power:PWR_TI_RGF0040_VQFN-40_7x5mm_P0.5mm_EP5.3x3.3mm_ThermalVias",
        "https://www.ti.com/lit/ds/symlink/mcf8316a.pdf",
        "TI MCF8316A sensorless FOC three-phase driver, 4.5-35 V, 8 A peak, I2C, VQFN-40 RGF 7 x 5 mm. Pin numbers "
        "from web search summaries of TI's pin table (28 Nov 2026): 1 DVDD, 2 DGND, 3 FB_BK, 4 GND_BK, 5 SW_BK, 6 CPL, "
        "7 CPH, 8 CP, 9-11 VM, 12/15/18 PGND, 13-14 OUTA, 16-17 OUTB, 19-20 OUTC, 21 DRVOFF, 22-25 NC (from the "
        "MCT8316A table), 26 AGND, 27 AVDD, 28 SPEED/WAKE, 29 FG, 30 SDA, 31 SCL, 32 EXT_WD, 33 EXT_CLK, 34 DIR, "
        "35 BRAKE, 36/37/39 NC and 38 SOX (TI forum post citing the datasheet), 40 nFAULT, 41 thermal pad (GND). "
        "CHECK EVERY PIN AGAINST THE DATASHEET (SLLSFI0) BEFORE ORDERING.",
        W4, H4, [
            pin("power_in", xl4, 22.86, 0, "VM", "9"),
            pin("passive", xl4, 22.86, 0, "VM", "10", hide=True),
            pin("passive", xl4, 22.86, 0, "VM", "11", hide=True),
            pin("passive", xl4, 17.78, 0, "CP", "8"),
            pin("passive", xl4, 15.24, 0, "CPH", "7"),
            pin("passive", xl4, 12.7, 0, "CPL", "6"),
            pin("passive", xl4, 7.62, 0, "SW_BK", "5"),
            pin("passive", xl4, 5.08, 0, "FB_BK", "3"),
            pin("power_out", xl4, 0.0, 0, "AVDD", "27"),
            pin("power_out", xl4, -2.54, 0, "DVDD", "1"),
            pin("input", xl4, -7.62, 0, "SPEED/WAKE", "28"),
            pin("input", xl4, -10.16, 0, "DRVOFF", "21"),
            pin("input", xl4, -12.7, 0, "BRAKE", "35"),
            pin("input", xl4, -15.24, 0, "DIR", "34"),
            pin("input", xl4, -17.78, 0, "EXT_WD", "32"),
            pin("input", xl4, -20.32, 0, "EXT_CLK", "33"),
            pin("output", xr4, 22.86, 180, "OUTA", "13"),
            pin("passive", xr4, 22.86, 180, "OUTA", "14", hide=True),
            pin("output", xr4, 17.78, 180, "OUTB", "16"),
            pin("passive", xr4, 17.78, 180, "OUTB", "17", hide=True),
            pin("output", xr4, 12.7, 180, "OUTC", "19"),
            pin("passive", xr4, 12.7, 180, "OUTC", "20", hide=True),
            pin("open_collector", xr4, 5.08, 180, "~{FAULT}", "40"),
            pin("open_collector", xr4, 2.54, 180, "FG", "29"),
            pin("bidirectional", xr4, -2.54, 180, "SDA", "30"),
            pin("input", xr4, -5.08, 180, "SCL", "31"),
            pin("output", xr4, -10.16, 180, "SOX", "38"),
            pin("no_connect", xr4, -15.24, 180, "NC", "22"),
            pin("no_connect", xr4, -16.51, 180, "NC", "23"),
            pin("no_connect", xr4, -17.78, 180, "NC", "24"),
            pin("no_connect", xr4, -19.05, 180, "NC", "25"),
            pin("no_connect", xr4, -20.32, 180, "NC", "36"),
            pin("no_connect", xr4, -21.59, 180, "NC", "37"),
            pin("no_connect", xr4, -22.86, 180, "NC", "39"),
            pin("power_in", -7.62, yb, 90, "PGND", "12"),
            pin("passive", -7.62, yb, 90, "PGND", "15", hide=True),
            pin("passive", -7.62, yb, 90, "PGND", "18", hide=True),
            pin("power_in", -2.54, yb, 90, "GND_BK", "4"),
            pin("power_in", 2.54, yb, 90, "DGND", "2"),
            pin("power_in", 7.62, yb, 90, "AGND", "26"),
            pin("passive", 10.16, yb, 90, "EP", "41"),
        ])
    with open(os.path.join(HERE, "pwr.kicad_sym"), "w") as f:
        f.write('(kicad_symbol_lib\n\t(version 20241209)\n\t(generator "panhalo_pwr_lib")\n'
                '\t(generator_version "9.0")\n' + tps61088 + tps2596 + tmag + mcf + ')\n')


def main():
    os.makedirs(os.path.join(HERE, "pwr.pretty"), exist_ok=True)
    os.makedirs(os.path.join(HERE, "3d"), exist_ok=True)
    for name, fn in MODELS.items():
        shape = fn()
        path = os.path.join(HERE, "3d", name + ".step")
        cq.exporters.export(shape, path)
        bb = shape.val().BoundingBox()
        print(f"model {name}: x {bb.xmin:.2f}..{bb.xmax:.2f} y {bb.ymin:.2f}..{bb.ymax:.2f} z {bb.zmin:.2f}..{bb.zmax:.2f}")
    for row in FOOTPRINTS:
        copy_fp(*row)
        print("footprint", row[0])
    print("footprint", rgf40_footprint())
    print("footprint", peg_hole_footprint())
    symbols()
    print("symbols written")


if __name__ == "__main__":
    main()
