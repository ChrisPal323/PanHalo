#!/usr/bin/env python3
"""Dump the facts about a board that the release checks need, as JSON, using KiCad's own
pcbnew module (run inside the KiCad chroot):

    kpython board_info.py board.kicad_pcb out.json

Writes: outline box, drill/place origin, layer count, thickness; per footprint: reference,
library id, side, position (page and origin-relative, Y up like the position file), rotation,
attributes, fields (LCSC, MPN, ...), 3D model files and whether each file exists; holes
(plated pads, plain pads, vias) with their sizes; track widths in use.
"""
import json
import os
import sys

import pcbnew


def mm(v):
    return round(pcbnew.ToMM(v), 4)


def resolve(path, prj_dir):
    env = {
        "KIPRJMOD": prj_dir,
        "KICAD9_3DMODEL_DIR": os.environ.get("KICAD9_3DMODEL_DIR", "/usr/share/kicad/3dmodels"),
        "KICAD9_FOOTPRINT_DIR": os.environ.get("KICAD9_FOOTPRINT_DIR", "/usr/share/kicad/footprints"),
    }
    for k, v in env.items():
        path = path.replace("${" + k + "}", v)
    return os.path.normpath(path)


def main():
    pcb_path, out = sys.argv[1], sys.argv[2]
    prj_dir = os.path.dirname(os.path.abspath(pcb_path))
    b = pcbnew.LoadBoard(pcb_path)
    ds = b.GetDesignSettings()
    ox, oy = ds.GetAuxOrigin()
    bb = b.GetBoardEdgesBoundingBox()
    # The edge box includes half the outline's line width; the fabricated edge is the line centre.
    w_edge = 0.0
    for d in b.GetDrawings():
        if d.GetLayer() == pcbnew.Edge_Cuts:
            w_edge = max(w_edge, mm(d.GetWidth()))
    info = {
        "file": os.path.abspath(pcb_path),
        "copper_layers": b.GetCopperLayerCount(),
        "thickness_mm": mm(ds.GetBoardThickness()),
        "aux_origin_mm": [mm(ox), mm(oy)],
        "outline_mm": {"left": mm(bb.GetLeft()) + w_edge / 2, "top": mm(bb.GetTop()) + w_edge / 2,
                       "right": mm(bb.GetRight()) - w_edge / 2, "bottom": mm(bb.GetBottom()) - w_edge / 2},
        "footprints": [], "holes": [], "track_widths_mm": [], "vias": [],
    }
    o = info["outline_mm"]
    o["width"] = round(o["right"] - o["left"], 4)
    o["height"] = round(o["bottom"] - o["top"], 4)
    for fp in b.GetFootprints():
        a = fp.GetAttributes()
        p = fp.GetPosition()
        fields = {}
        for f in fp.GetFields():
            fields[f.GetName()] = f.GetText()
        models = []
        for m in fp.Models():
            rp = resolve(m.m_Filename, prj_dir)
            models.append({"file": m.m_Filename, "resolved": rp, "exists": os.path.isfile(rp), "show": m.m_Show})
        pads = []
        pbox = None
        for pad in fp.Pads():
            bb_ = pad.GetBoundingBox()
            box = (bb_.GetLeft(), bb_.GetTop(), bb_.GetRight(), bb_.GetBottom())
            pbox = box if pbox is None else (min(pbox[0], box[0]), min(pbox[1], box[1]),
                                             max(pbox[2], box[2]), max(pbox[3], box[3]))
            pads.append({"number": pad.GetNumber(), "net": pad.GetNetname(),
                         "attr": {pcbnew.PAD_ATTRIB_PTH: "pth", pcbnew.PAD_ATTRIB_SMD: "smd",
                                  pcbnew.PAD_ATTRIB_CONN: "conn", pcbnew.PAD_ATTRIB_NPTH: "npth"}.get(pad.GetAttribute(), "?")})
            if pad.HasHole():
                ds_ = pad.GetDrillSize()
                info["holes"].append({"ref": fp.GetReference(), "pad": pad.GetNumber(),
                                      "plated": pad.GetAttribute() == pcbnew.PAD_ATTRIB_PTH,
                                      "drill_mm": [mm(ds_.x), mm(ds_.y)],
                                      "at_mm": [mm(pad.GetPosition().x - ox), mm(oy - pad.GetPosition().y)]})
        info["footprints"].append({
            "ref": fp.GetReference(), "value": fp.GetValue(), "fpid": fp.GetFPIDAsString(),
            "side": "Bottom" if fp.GetLayer() == pcbnew.B_Cu else "Top",
            "page_xy_mm": [mm(p.x), mm(p.y)],
            "xy_mm": [mm(p.x - ox), mm(oy - p.y)],        # same frame as the position file
            "rot_deg": round(fp.GetOrientationDegrees(), 3),
            "smd": bool(a & pcbnew.FP_SMD), "tht": bool(a & pcbnew.FP_THROUGH_HOLE),
            "exclude_pos": bool(a & pcbnew.FP_EXCLUDE_FROM_POS_FILES),
            "exclude_bom": bool(a & pcbnew.FP_EXCLUDE_FROM_BOM),
            "dnp": bool(fp.IsDNP()), "fields": fields, "models": models, "pads": pads,
            # centre of the box around all pads, in the position-file frame: the placement
            # machine's centroid for parts whose footprint origin is pin 1 (connectors)
            "pad_center_xy_mm": None if pbox is None else
                [mm((pbox[0] + pbox[2]) / 2 - ox), mm(oy - (pbox[1] + pbox[3]) / 2)],
        })
    widths = set()
    for t in b.GetTracks():
        if t.GetClass() == "PCB_VIA":
            info["vias"].append({"drill_mm": mm(t.GetDrillValue()), "diameter_mm": mm(t.GetWidth(pcbnew.F_Cu)),
                                 "net": t.GetNetname()})
            info["holes"].append({"ref": "via", "pad": "", "plated": True,
                                  "drill_mm": [mm(t.GetDrillValue())] * 2,
                                  "at_mm": [mm(t.GetPosition().x - ox), mm(oy - t.GetPosition().y)]})
        else:
            widths.add(mm(t.GetWidth()))
    info["track_widths_mm"] = sorted(widths)
    # Stack-up: pcbnew's Python wrapper does not expose the list, so read (setup (stackup ...)) from
    # the file. A board without one uses KiCad's default: 0.035 mm copper, 0.01 mm mask per side.
    # The STEP board body is the dielectric only; the real board is the full thickness.
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    from kicadgen.sexp import find, find_all, load
    setup = find(load(pcb_path), "setup")
    st = find(setup, "stackup") if setup else None
    stack = []
    if st:
        for ly in find_all(st, "layer"):
            t, th = find(ly, "type"), find(ly, "thickness")
            stack.append({"layer": str(ly[1]), "type": str(t[1]) if t else "", "thickness_mm": float(th[1]) if th else 0.0})
        # the STEP body is everything between the two outer copper layers: dielectrics and inner copper
        cu = [i for i, s in enumerate(stack) if s["type"].lower() == "copper"]
        inner = stack[cu[0] + 1:cu[-1]] if len(cu) >= 2 else stack
        diel = sum(s["thickness_mm"] for s in inner)
        info["stackup_source"] = "board file"
    else:
        # KiCad's default stack-up: 0.035 mm outer copper and 0.01 mm mask on each side; the rest
        # (dielectric plus any inner copper) is the body. Seen: 1.51 mm for 1.6 mm, 2 and 4 layers.
        diel = info["thickness_mm"] - 2 * 0.035 - 2 * 0.01
        info["stackup_source"] = "KiCad default (no stack-up in the board file)"
    info["stackup"] = stack
    info["dielectric_mm"] = round(diel, 4)
    info["zones"] = [{"net": z.GetNetname(), "layer": b.GetLayerName(z.GetLayer()), "filled": z.IsFilled()}
                     for z in b.Zones() if not z.GetIsRuleArea()]      # keep-out rule areas are never filled
    with open(out, "w") as f:
        json.dump(info, f, indent=1)
    print(f"board_info: {len(info['footprints'])} footprints, {len(info['holes'])} holes -> {out}")


if __name__ == "__main__":
    main()
