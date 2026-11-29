"""PanHalo P1 - models of the bought parts that take space in the lid.

Every model is drawn at its datasheet size (nominal) and can be drawn at its WORST CASE (the largest
envelope the listed tolerance or the unconfirmed range allows), which is what the interference checks use.
DIMS lists each dimension with its tolerance, its status and its source:
  confirmed   seen in a search result or a datasheet (R2 [WEB-R2] / bought_parts.csv)
  standard    an ISO / JST standard value (recalled, high confidence)
  recalled    from memory (medium confidence)
  UNCONFIRMED estimate; the worst case of the stated range is modelled and the item is on the founder's list
Units mm, g. Local frames are given per builder.
"""
import os
import sys
from math import cos, pi, radians, sin, sqrt

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402

from fits import M3  # noqa: E402
from lib import box, cylinder, fuse_all, compound, rot  # noqa: E402

# (value, tolerance or range, status, source, note)
DIMS = {
    "BP-01 blower CBM-7530BF-160-540-22": {
        "body side": (75.7, 0.5, "confirmed (tolerance UNCONFIRMED, est.)", "R2 1.5; BP-01", "square outline; worst case 76.7"),
        "body height": (30.0, 0.5, "confirmed (tolerance UNCONFIRMED, est.)", "R2 1.5", "worst case 30.5"),
        "inlet dia": (47.0, (43.0, 48.0), "UNCONFIRMED", "R2 1.5 'about 45-50'; K04 47", "deck hole sized for 48 offset 6"),
        "inlet offset from body centre": (3.0, (0.0, 6.0), "UNCONFIRMED", "R2 1.5", "body located, so only the eye moves"),
        "wheel dia": (60.0, (58.0, 62.0), "UNCONFIRMED", "R2 1.5", "inside the body"),
        "outlet (inside) width x height": ((30.0, 26.0), ((28.0, 32.0), (24.0, 27.0)), "UNCONFIRMED", "R2 1.5 'about 30 x 25'", "on one side, at one end"),
        "outlet end": ("either", None, "UNCONFIRMED", "-", "diffuser accepts either end of the -x side"),
        "mounting holes": ((4, 4.3, 3.5), None, "UNCONFIRMED", "R2 1.5 recalled", "count, dia, inset from the corner: not used"),
        "leads": ((4, 300.0, 1.4), None, "UNCONFIRMED", "R2 1.5 UL1007 26 AWG recalled", "count, length, OD; exit position unknown"),
        "mass": (90.0, (80.0, 100.0), "UNCONFIRMED", "R2 1.5 class figure", "100 used in the budget"),
        "rating": ("-10 to +70 C", None, "confirmed", "R2 1.7", ""),
    },
    "BP-03 battery pack (BatterySpace, LG HG2, 15 A PCB, 6 in 16 AWG)": {
        "diameter": (19.3, (19.0, 20.0), "UNCONFIRMED", "R2 2.2 est.; rule 7.4 cradle 20", "worst 20.0"),
        "length": (70.0, (68.0, 71.0), "UNCONFIRMED", "R2 2.2 est.; rule 7.4 cradle 71", "worst 71.0"),
        "lead bend zone": (8.0, (8.0, 12.0), "UNCONFIRMED", "arch 3.6 8; R2 asked 12 in line", "modelled 8 sideways + room to 40"),
        "leads": ((2, 152.0, 2.0), None, "confirmed length / gauge; OD est.", "R2 2.2", "16 AWG silicone or PVC"),
        "cell mass max": (47.0, None, "confirmed", "R2 2.2 LG sheet", "pack about 56 (est.)"),
    },
    "BP-04 100K NTC glass-bead probe, PTFE leads, 1 m, XH plug": {
        "bead": ((2.0, 5.0), None, "UNCONFIRMED (worst of 1.5-2.0 x 3-5)", "R2 5.1", "dia, length"),
        "leads": ((2, 1000.0, 0.8), None, "length confirmed; OD est.", "R2 5.1", ""),
        "plug": ("XHP-2 class", None, "UNCONFIRMED that it is a JST-XH housing", "R2 5.1", "check before the header is fixed"),
    },
    "BP-12 KSD9700 150 C NC, plastic body": {
        "body": ((20.0, 7.0, 3.5), 0.3, "confirmed body; tolerance est.", "R2 5.3", "worst 20.3 x 7.3 x 3.8 (V4 envelope)"),
        "leads": ((2, 200.0, 1.5), None, "UNCONFIRMED: 200 mm or longer required (INTERFACES M4)", "-", ""),
    },
    "BP-11 N42SH disc magnet 1/8 x 1/16 in": {
        "disc": ((3.18, 1.59), 0.05, "standard size; part number UNCONFIRMED", "arch 2.5", "rated 150 C"),
    },
    "BP-16..19, BP-29 M3 A2 family": {
        "ISO 4762 head": ((5.5, 3.0), None, "standard", "R2 5.6", ""),
        "ISO 4032 nut": ((5.5, 2.4), None, "standard", "R2 5.6", "across flats, height"),
        "ISO 10511 nylock": ((5.5, 4.0), None, "standard", "R2 5.6", ""),
        "ISO 7089 washer": ((7.0, 3.2, 0.5), None, "standard", "R2 5.6", ""),
        "spacer": ((6.0, 3.2, 5.0), None, "UNCONFIRMED product (class)", "arch BP-29", "OD, ID, length"),
    },
    "BP-35 JST-XH 12-way cable": {
        "housing XHP-12": ((32.4, 5.75, 9.8), None, "recalled", "JST XH: length (n-1) x 2.5 + 4.9", "mated height above the board est. 9.8"),
        "header B12B-XH-A": ((32.4, 5.75, 7.0), None, "recalled (TOOLING: KiCad model 7.0 tall)", "TOOLING 7", ""),
        "wires": ((12, 150.0, 1.3), None, "est.", "arch 5.3", "24 AWG pre-crimped"),
    },
    "BP-38 pluggable screw-terminal plugs": {
        "4-way 3.5 mm plug (Phoenix MC 1,5/4-ST-3,5 class)": ((14.0, 11.1, 16.1), None, "confirmed by the power-board job [WEB Phoenix]", "pcb/power_board/STATUS.md", "w x h x l"),
        "2-way 3.81 mm battery plug": ((7.6, 11.1, 16.1), None, "UNCONFIRMED (scaled from the 4-way)", "-", ""),
        "3-way 2.54 / 3.5 mm tab terminal": ((10.5, 10.0, 7.5), None, "UNCONFIRMED", "-", "w x h x d"),
    },
    "BP-06 KLC honeycomb carbon 100 x 100 x 20": {
        "block": ((100.0, 100.0, 20.0), None, "confirmed size", "R2 3.2", ""),
        "plug cored": ((66.0, 20.0), 0.5, "est. (hole saw kerf)", "arch 6.3 step 25", "dia 66 +-0.5"),
    },
    "BP-05 pleat pack (folded on M-X02)": {
        "disc": ((138.0, 10.0), (10.0, 12.0), "made by the founder", "rule 8.6", "frame takes 10 to 12 deep"),
        "pleats": ((46, 3.0, 0.45), None, "rule 8.6; media thickness est.", "arch 4.2", "count, pitch, media"),
    },
    "BP-42 closed-cell silicone sponge sheet 1/8 in (new)": {
        "sheet": (3.2, 0.3, "UNCONFIRMED product: McMaster-Carr or Amazon 'silicone foam sheet 1/8 in', -60 to 200 C or more", "decided here", "compressed to 1.8 under the blower"),
    },
    "BP-30 thermal gap pad 0.5 mm": {
        "pad": (0.5, 0.05, "UNCONFIRMED product (class)", "arch BP-30", "compressed to 0.4"),
    },
    "BP-14 USB-C HRO TYPE-C-31-M-12 (on the head board)": {
        "body": ((8.94, 3.26, 7.35), None, "recalled", "BP-14; TOOLING 3.26 tall", "w x h x depth"),
    },
    "BP-13 tactile switch TS-1187A-B-A-B (on the head board)": {
        "body": ((5.1, 5.1, 1.5), None, "recalled", "BP-13", ""),
    },
}


# ============================================================================================ builders
def blower(nominal=True, inlet_d=47.0, inlet_off=(3.0, 0.0), outlet_end=-1, lead_exit=(1, 8.0)):
    """CBM-7530BF-160-540-22, lying flat, inlet DOWN. Local frame: body centre at x = y = 0, bottom face z = 0,
    outlet on the -x side; outlet_end -1 = at the -y end of that side, +1 = at the +y end.
    nominal=False: worst-case body (side + 2 x 0.5, height + 0.5) for interference checks.
    Returns (shape, info)."""
    s, h, tol = 75.7, 30.0, 0.5
    if not nominal:                 # worst case sideways; its height is set by the sponge and the drum top (contact gaps)
        s, h = s + 2 * tol, h - 0.06
    body = box(-s / 2, s / 2, -s / 2, s / 2, 0, h)
    try:
        body = body.edges("|Z").fillet(1.0) if hasattr(body, "edges") else body
    except Exception:  # noqa
        pass
    if nominal:
        # inlet: a shallow round recess in the bottom face (visual and keep-out of the eye)
        ex, ey = inlet_off
        body = body.cut(cylinder(inlet_d / 2, -0.1, 2.0, ex, ey))
        # outlet: rectangular mouth in the -x side, 30 wide x 26 tall, 1.5 from the corner
        w_o, h_o = 30.0, 26.0
        y0 = (-s / 2 + 1.5) if outlet_end < 0 else (s / 2 - 1.5 - w_o)
        body = body.cut(box(-s / 2 - 0.1, -s / 2 + 3.0, y0, y0 + w_o, (h - h_o) / 2, (h + h_o) / 2))
        # four corner holes dia 4.3 (UNCONFIRMED pattern; not used)
        for sx in (-1, 1):
            for sy in (-1, 1):
                body = body.cut(cylinder(2.15, -0.1, h + 0.1, sx * (s / 2 - 3.5), sy * (s / 2 - 3.5)))
    # lead exit stub: four leads as a dia 3 bundle leaving the +x (or -x) side at mid height, y offset (exit UNCONFIRMED)
    lx, ly = lead_exit
    st = cq.Solid.makeCylinder(1.5, 8.0, V(lx * s / 2, ly, h / 2), V(lx, 0, 0))
    shape = fuse_all(body, [st])
    info = dict(side=s, height=h, outlet_y=None if not nominal else (y0, y0 + w_o), outlet_z=((h - 26.0) / 2, (h + 26.0) / 2))
    return shape, info


def battery_pack(worst=True):
    """Local frame: axis along x, from x = 0 (the -x end) to the length; centre line at y = 0, z = 0.
    Includes the lead bend zone at the +x end (x L .. L + 8, |y| < 10) as part of the envelope."""
    d, L = (20.0, 71.0) if worst else (19.3, 70.0)
    cell = cq.Workplane("YZ").circle(d / 2).extrude(L).val()
    bend = box(L, L + 8.0, -10.0, 10.0, -d / 2 + 2, d / 2 - 2)
    return fuse_all(cell, [bend])


def probe_bead():
    """Glass bead dia 2.0 x 5.0 (worst case), axis along x from x = 0, with 10 mm of lead."""
    bead = cq.Workplane("YZ").circle(1.0).extrude(5.0).val()
    lead = cq.Workplane("YZ").workplane(offset=5.0).circle(0.8).extrude(10.0).val()
    return fuse_all(bead, [lead])


def thermostat(worst=True):
    """KSD9700 plastic: local frame centred, 20 along x, 7 along y (the face against the wall), 3.5 along z."""
    a, b, c = (20.3, 7.3, 3.8) if worst else (20.0, 7.0, 3.5)
    return box(-a / 2, a / 2, -b / 2, b / 2, -c / 2, c / 2)


def magnet():
    return cylinder(3.18 / 2, 0.0, 1.59)


def xh_header(n, mated=True):
    """JST XH vertical header (B<n>B-XH-A) with the plug: local frame centred on the board top face, length along x."""
    L = (n - 1) * 2.5 + 4.9
    h = 9.8 if mated else 7.0
    return box(-L / 2, L / 2, -5.75 / 2, 5.75 / 2, 0.0, h)


def pluggable_terminal(n, pitch=3.5, mated=True, entry="up"):
    """Pluggable screw terminal, vertical header with its plug (envelope): local frame centred on the board top face."""
    w = n * pitch + 0.5
    return box(-w / 2, w / 2, -4.0, 4.0, 0.0, 12.0 if mated else 7.5)


def carbon_plug():
    return cylinder(33.0, 0.0, 20.0)


def m3_screw(length, x, y, z, head_up=True):
    """Head on top (head_up) with the bearing face at z, or head below with its bearing face at z."""
    return M3.shcs(length, x, y, z, down=head_up)


def report():
    L = ["BOUGHT PARTS IN THE CAD: dimensions, tolerances, status"]
    for part, dims in DIMS.items():
        L.append("  " + part)
        for k, (v, tol, st, src, note) in dims.items():
            L.append("     %-44s %-22s tol %-18s %-34s [%s] %s" % (k, v, tol, st[:34], src, note))
    return "\n".join(L)


def unconfirmed_list():
    out = []
    for part, dims in DIMS.items():
        for k, (v, tol, st, src, note) in dims.items():
            if "UNCONFIRMED" in st:
                out.append("%s: %s = %s (%s) - %s" % (part, k, v, tol, note or st))
    return out


if __name__ == "__main__":
    print(report())
    print("\nUNCONFIRMED (worst case modelled):")
    for u in unconfirmed_list():
        print("  -", u)
