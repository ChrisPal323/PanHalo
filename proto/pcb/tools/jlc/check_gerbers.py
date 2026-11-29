#!/usr/bin/env python3
"""Check a set of fabrication files WITHOUT KiCad: Gerbers read with gerbonara, Excellon drill
files read by the small parser below. The result is compared with the board facts that
board_info.py took from the .kicad_pcb, so a fault in KiCad's plotting would show here.

    kpython -I -W ignore check_gerbers.py <gerber_dir> <board_info.json> <rules.json> <layers> <out.json>

<layers> is 2 or 4. Exit code 0 when every check passes.
"""
import glob
import json
import math
import os
import re
import sys

from gerbonara import GerberFile
from gerbonara.utils import MM

EXPECT = {  # Protel extension -> what JLC reads it as
    "gtl": "top copper", "gbl": "bottom copper", "gto": "top silkscreen", "gbo": "bottom silkscreen",
    "gts": "top solder mask", "gbs": "bottom solder mask", "gtp": "top paste", "gbp": "bottom paste",
    "gm1": "board outline",
}
INNER = {"g1": "inner copper 1 (In1.Cu)", "g2": "inner copper 2 (In2.Cu)"}   # KiCad 9 names (seen on a 4-layer run)


def read_excellon(path):
    """Tools and hits of a KiCad Excellon file (metric, decimal, absolute; G85 slots allowed).
    Returns a list of dicts: tool diameter, x, y, and for slots the second end point."""
    tools, hits, cur, in_header = {}, [], None, True
    for raw in open(path):
        line = raw.strip()
        if not line or line.startswith(";"):
            continue
        if in_header:
            m = re.match(r"T(\d+)C([\d.]+)", line)
            if m:
                tools[int(m.group(1))] = float(m.group(2))
            if line == "%":
                in_header = False
            if line == "INCH":
                raise ValueError(f"{path}: inch units; the flow writes mm")
            continue
        m = re.match(r"^T(\d+)$", line)
        if m:
            cur = int(m.group(1))
            continue
        m = re.match(r"^X(-?[\d.]+)Y(-?[\d.]+)(?:G85X(-?[\d.]+)Y(-?[\d.]+))?$", line)
        if m:
            h = {"d": tools[cur], "x": float(m.group(1)), "y": float(m.group(2))}
            if m.group(3):
                h["x2"], h["y2"] = float(m.group(3)), float(m.group(4))
            hits.append(h)
            continue
        if line in ("G90", "G05", "M30", "M15", "M16", "M17", "G00", "G01"):
            continue
        raise ValueError(f"{path}: line not understood: {line}")
    return tools, hits


def main():
    gdir, info_path, rules_path, layers, out = sys.argv[1:6]
    layers = int(layers)
    info = json.load(open(info_path))
    rules = json.load(open(rules_path))["use"][f"{layers}layer"]
    res = []

    def check(name, ok, detail):
        res.append({"check": name, "status": "PASS" if ok else "FAIL", "detail": detail})

    files = {os.path.splitext(f)[1][1:].lower(): f for f in glob.glob(os.path.join(gdir, "*.g*"))
             if not f.endswith((".gbr", ".gbrjob"))}
    want = dict(EXPECT)
    if layers == 4:
        want.update(INNER)
    missing = [f"{e} ({w})" for e, w in want.items() if e not in files]
    extra = [os.path.basename(files[e]) for e in files if e not in want]
    check("gerber files present", not missing and not extra,
          f"missing: {missing or 'none'}; unexpected: {extra or 'none'}")

    o = info["outline_mm"]
    W, H = o["width"], o["height"]
    g = {e: GerberFile.open(p) for e, p in files.items() if e in want}

    # outline: the Edge.Cuts drawing, measured at the line centre
    if "gm1" in g:
        (x0, y0), (x1, y1) = g["gm1"].bounding_box(unit=MM)
        lw = max((getattr(ob.aperture, "diameter", 0) or 0) for ob in g["gm1"].objects)
        ow, oh = x1 - x0 - lw, y1 - y0 - lw
        ok = abs(ow - W) < 0.02 and abs(oh - H) < 0.02 and abs(x0 + lw / 2) < 0.02 and abs(y0 + lw / 2) < 0.02
        check("outline size and origin", ok,
              f"Gerber outline {ow:.3f} x {oh:.3f} mm from ({x0 + lw / 2:.3f}, {y0 + lw / 2:.3f}); "
              f"board file {W:.3f} x {H:.3f} mm from (0, 0)")

    # copper: inside the outline by the edge clearance, no line thinner than the rule
    edge = rules["min_copper_edge_clearance"]
    cu = [e for e in ("gtl", "gbl", "g1", "g2") if e in g]
    for e in cu:
        gf = g[e]
        if not gf.objects:
            check(f"{EXPECT.get(e, INNER.get(e))}: not empty", False, "layer is empty")
            continue
        (x0, y0), (x1, y1) = gf.bounding_box(unit=MM)
        inset = min(x0, y0, W - x1, H - y1)
        check(f"{EXPECT.get(e, INNER.get(e))}: copper to board edge", inset >= edge - 0.005,
              f"closest copper {inset:.3f} mm from the edge (rule {edge} mm; note: a box test, exact for "
              f"rectangular boards)")
        widths = sorted({round(ob.aperture.diameter, 4) for ob in gf.objects
                         if type(ob).__name__ in ("Line", "Arc") and hasattr(ob.aperture, "diameter")})
        wmin = widths[0] if widths else None
        check(f"{EXPECT.get(e, INNER.get(e))}: thinnest drawn line", wmin is None or wmin >= rules["min_track_width"] - 1e-6,
              f"line widths used: {widths} mm (rule min {rules['min_track_width']} mm)")

    # paste on the top side if there are SMD parts there
    smd_top = [f["ref"] for f in info["footprints"] if f["smd"] and f["side"] == "Top" and not f["dnp"]]
    if "gtp" in g:
        check("top paste layer matches SMD parts", bool(g["gtp"].objects) == bool(smd_top),
              f"{len(g['gtp'].objects)} paste openings; {len(smd_top)} SMD parts on top")

    # drills
    drl = sorted(glob.glob(os.path.join(gdir, "*.drl")))
    check("drill files present", any("PTH" in os.path.basename(d) and "NPTH" not in os.path.basename(d) for d in drl),
          ", ".join(os.path.basename(d) for d in drl) or "none")
    hits = []
    for d in drl:
        plated = "NPTH" not in os.path.basename(d)
        _, h = read_excellon(d)
        for x in h:
            x["plated"] = plated
        hits += h
    n_board = len(info["holes"])
    check("hole count equals the board's", len(hits) == n_board,
          f"{len(hits)} holes in the drill files, {n_board} in the board file "
          f"({sum(1 for h in hits if h['plated'])} plated, {sum(1 for h in hits if not h['plated'])} plain)")
    # match each board hole to a drill hit at the same place
    unmatched = []
    for bh in info["holes"]:
        bx, by = bh["at_mm"]
        best = min(hits, key=lambda h: math.hypot((h["x"] + h.get("x2", h["x"])) / 2 - bx,
                                                  (h["y"] + h.get("y2", h["y"])) / 2 - by), default=None)
        if best is None or math.hypot((best["x"] + best.get("x2", best["x"])) / 2 - bx,
                                      (best["y"] + best.get("y2", best["y"])) / 2 - by) > 0.01 \
                or abs(best["d"] - min(bh["drill_mm"])) > 0.001 or best["plated"] != bh["plated"]:
            unmatched.append(f"{bh['ref']}.{bh['pad']} at {bx:.2f},{by:.2f}")
    check("every board hole is in the drill files at the same place, size and plating", not unmatched,
          f"unmatched: {unmatched or 'none'}")
    sizes = sorted({h["d"] for h in hits})
    pth_min = min((h["d"] for h in hits if h["plated"]), default=None)
    npth_min = min((h["d"] for h in hits if not h["plated"]), default=None)
    ok = (pth_min is None or pth_min >= rules["min_via_drill"] - 1e-6) and \
         (npth_min is None or npth_min >= rules["min_npth_diameter"] - 1e-6) and \
         (not sizes or sizes[-1] <= rules["max_drill"] + 1e-6)
    check("drill sizes within the rules", ok,
          f"sizes {sizes} mm; smallest plated {pth_min}, smallest plain {npth_min}; "
          f"rules: plated >= {rules['min_via_drill']}, plain >= {rules['min_npth_diameter']}, all <= {rules['max_drill']}")
    outside = [h for h in hits if not (0 < h["x"] < W and 0 < h["y"] < H)]
    check("every hole inside the outline", not outside, f"{len(outside)} outside")
    slots = [h for h in hits if "x2" in h]
    if slots:
        wmin = min(h["d"] for h in slots)
        check("slot width", wmin >= 0.5 - 1e-6, f"{len(slots)} slots, narrowest {wmin} mm "
              "(JLC plated slot minimum 0.5 mm, recalled)")

    json.dump(res, open(out, "w"), indent=1)
    bad = [r for r in res if r["status"] != "PASS"]
    for r in res:
        print(f"  {r['status']}  {r['check']}: {r['detail']}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
