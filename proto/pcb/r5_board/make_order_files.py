#!/usr/bin/env python3
"""After jlc_fab.py: PCBWay's parts list and placement file (formats of ../tools/pcbway/make_pcbway_files.py), and
placement.json for the CAD model. Host Python with CadQuery. Reads fab/, reports/board_info.json and the board; every value
is read from the board file or the released lists, nothing is typed in here."""
import csv
import json
import math
import os
import re
import sys

import cadquery as cq

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools", "pcbway"))
from make_pcbway_files import BOM_HEADER, POS_HEADER, board_footprints, natural, package_of, read_csv, refs_of  # noqa: E402

N = "P1_R5_board20"
FAB = os.path.join(HERE, "fab")
SHARE = "/opt/kicad9-root/usr/share/kicad"
full = read_csv(f"{FAB}/{N}_bom_full.csv")
jlc = read_csv(f"{FAB}/{N}_bom_jlc.csv")
cpl = {r["Designator"]: r for r in read_csv(f"{FAB}/{N}_cpl_jlc.csv")}
fps, origin = board_footprints(f"{HERE}/{N}.kicad_pcb")
info = json.load(open(f"{HERE}/reports/board_info.json"))
by_ref = {r: row for row in full for r in refs_of(row["Reference"])}
bad, out = [], []


def ok(what, cond, ev=""):
    out.append(f"{'PASS' if cond else 'FAIL'}  {what}{': ' + ev if ev else ''}")
    if not cond:
        bad.append(what)


# ------------------------------------------------------------------ PCBWay parts list
NAMES = {"L_1008_2520Metric": "1008 (2520)", "USB_C_SHOUHAN_16P_CB0.8": "USB-C 16 pin, sunk 0.8 mm", "SOD-123F": "SOD-123F"}
rows, placed = [], []
for i, j in enumerate(jlc, 1):
    refs = sorted(refs_of(j["Designator"]), key=natural)
    b = by_ref[refs[0]]
    note = "side: top"
    if refs[0] == "J1":
        note += "; position is the centre of the body, 3.25 mm behind the mouth; the shell legs go through two plated slots"
    if refs[0] == "U5":
        note += "; position is the centre of the module's body, aerial end included (not of its pads)"
    fp = j["Footprint"]
    rows.append([i, ",".join(refs), len(refs), b["Manufacturer"], b["MPN"], j["Comment"], NAMES.get(fp, package_of(fp)), fp, "SMT", "", j["LCSC Part #"], note])
    placed += refs
with open(f"{FAB}/{N}_bom_pcbway.csv", "w", newline="", encoding="utf-8") as fh:
    csv.writer(fh).writerows([BOM_HEADER] + rows)

# ------------------------------------------------------------------ PCBWay placement
# KiCad's own angles, and the centre of the part's body for every part. JLC's file differs on purpose: it follows JLC's library
# (JLC_Rotation, JLC_Offset; proof: check_jlc_library.py).
JBODY = 3.25                        # J1's origin is the middle of its mouth; the shell is 6.50 long
pos = []
for r in sorted(placed, key=natural):
    f, b = fps[r], by_ref[r]
    x, y = f["x"], f["y"]
    if r == "J1":
        a = math.radians(f["rot"])
        x, y = x - JBODY * math.sin(a), y + JBODY * math.cos(a)
    pos.append([f"{x:.4f}", f"{y:.4f}", f"{f['rot']:g}", f["side"], r, b["MPN"], NAMES.get(f["fp"], package_of(f["fp"])), f["fp"], b["Value"], "smt"])
with open(f"{FAB}/{N}_pos_pcbway.csv", "w", newline="", encoding="utf-8") as fh:
    csv.writer(fh).writerows([POS_HEADER] + pos)
B, Q = read_csv(f"{FAB}/{N}_bom_pcbway.csv"), read_csv(f"{FAB}/{N}_pos_pcbway.csv")
ok("PCBWay list and placement hold the same parts", {r for b in B for r in refs_of(b["Designator"])} == {q["designator"] for q in Q}, f"{len(B)} lines, {len(Q)} parts")
ok("every PCBWay line has maker, part number and quantity", all(b["Manufacturer"] and b["MPN"] and int(b["Quantity"]) == len(refs_of(b["Designator"])) for b in B))
ok("one maker's part number per line", all(len({by_ref[r]["MPN"] for r in refs_of(b["Designator"])}) == 1 for b in B))
off = [q["designator"] for q in Q if math.hypot(float(q["pos_x"]) - fps[q["designator"]]["x"], float(q["pos_y"]) - fps[q["designator"]]["y"]) > 1e-3]
ok("PCBWay placement = footprint origin in the board file (J1: centre of its body)", off == ["J1"], f"differing: {off}")
ok("PCBWay rotation = KiCad's own", all(abs((float(q["rotation"]) - fps[q["designator"]]["rot"] + 180) % 360 - 180) < 1e-3 for q in Q))
turn = {r: (float(cpl[r]["Rotation"]) - fps[r]["rot"]) % 360 for r in placed}
want = {r: float(by_ref[r]["JLC_Rotation"] or 0) % 360 for r in placed}
ok("JLC rotation = KiCad's plus the part's JLC_Rotation", all(abs((turn[r] - want[r] + 180) % 360 - 180) < 1e-3 for r in placed),
   ", ".join(f"+{a:g}: {' '.join(sorted((r for r in placed if want[r] == a), key=natural))}" for a in sorted(set(want.values()) - {0})))
moved = sorted((r for r in placed if math.hypot(float(cpl[r]["Mid X"]) - fps[r]["x"], float(cpl[r]["Mid Y"]) - fps[r]["y"]) > 1e-3), key=natural)
ok("JLC placement = footprint origin except where JLC's library has another centre", moved == ["J1", "U5"], f"differing: {moved}")

# ------------------------------------------------------------------ placement.json
shape = {}


def body(fpid):
    """box of the 3D model in the footprint's own frame, x right, y up, z above the board's top face"""
    if fpid not in shape:
        lib, name = fpid.split(":")
        t = open(os.path.join(HERE, "lib/p20.pretty" if lib == "p20" else f"{SHARE}/footprints/{lib}.pretty", name + ".kicad_mod")).read()
        m = re.search(r'\(model "?([^"\s]+)"?', t)
        if not m:
            shape[fpid] = None
            return None
        p = re.sub(r"\.wrl$", ".step", m[1].replace("${KIPRJMOD}", HERE).replace("${KICAD9_3DMODEL_DIR}", SHARE + "/3dmodels"))
        xyz = lambda k: [float(v) for v in re.search(r"\(%s\s*\(xyz ([-\d.]+) ([-\d.]+) ([-\d.]+)\)" % k, t).groups()]
        s = cq.importers.importStep(p)
        for ax, r in zip(((1, 0, 0), (0, 1, 0), (0, 0, 1)), xyz("rotate")):
            if r:
                s = s.rotate((0, 0, 0), ax, -r)
        bb = cq.Compound.makeCompound(s.vals()).BoundingBox()
        o = xyz("offset")
        shape[fpid] = [bb.xmin + o[0], bb.xmax + o[0], bb.ymin + o[1], bb.ymax + o[1], bb.zmin + o[2], bb.zmax + o[2]]
    return shape[fpid]


PX, PY = 100.0 - origin[0], origin[1] - 100.0          # the model's axis in the placement frame
parts, tips = [], []
for r in sorted(fps, key=natural):
    f = fps[r]
    x, y, rot = f["x"] - PX, f["y"] - PY, f["rot"]
    b = body(f["lib"]) if r in by_ref and r in placed else None
    e = {"ref": r, "value": by_ref[r]["Value"] if r in by_ref else next(q["value"] for q in info["footprints"] if q["ref"] == r),
         "mpn": by_ref[r]["MPN"] if r in placed else "", "footprint": f["fp"], "fitted": r in placed, "x": round(x, 3), "y": round(y, 3), "rotation": rot}
    if b:
        c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
        mx, my = (b[0] + b[1]) / 2, (b[2] + b[3]) / 2
        e["body"] = {"length_x": round(b[1] - b[0], 3), "width_y": round(b[3] - b[2], 3),
                     "centre_x": round(x + mx * c - my * s, 3), "centre_y": round(y + mx * s + my * c, 3), "z_below_top_face": round(max(0.0, -b[4]), 3)}
        e["height"] = round(b[5], 3)
        tips.append((b[5], r))
    parts.append(e)
outline = [[float(v) for v in l.split(",")[:2]] for l in open(f"{HERE}/reports/outline.csv").read().split("\n")[1:] if l and re.match(r"-?[\d.]+,-?[\d.]+", l)]
json.dump({"about": "Board 20 (R5), every footprint. Model frame: origin on the unit's axis, x right, y to the back (USB), mm, degrees counter-clockwise "
                    "seen from above. body = box of the 3D model, turned by rotation about centre_x, centre_y; height above the board's top face. "
                    "All parts are on the top face. Board 1.0 thick (nominal).",
           "board": {"thickness": 1.0, "step": f"fab/{N}.step", "step_origin_in_model_frame": [round(-PX, 3), round(-PY, 3)], "outline_csv": "reports/outline.csv"},
           "parts": parts}, open(f"{HERE}/placement.json", "w"), indent=1)
ok("placement.json: every fitted part has a body and a height", all("height" in p for p in parts if p["fitted"]), f"{len(parts)} entries, {sum(p['fitted'] for p in parts)} fitted")
ok("no part above 2.7", max(tips)[0] <= 2.7, "tallest " + ", ".join(f"{r} {h:.2f}" for h, r in sorted(tips, reverse=True)[:3]))
fixed = list(csv.DictReader(open(f"{HERE}/reports/fixed_positions.csv")))
P = {p["ref"]: p for p in parts}
dev = {q["ref"]: max(abs(P[q["ref"]]["x"] - float(q["x_model"])), abs(P[q["ref"]]["y"] - float(q["y_model"]))) for q in fixed}
drot = [q["ref"] for q in fixed if min((P[q["ref"]]["rotation"] - float(q["rotation_deg"])) % 360, (float(q["rotation_deg"]) - P[q["ref"]]["rotation"]) % 360) > 0.01]
ok("socket, switch, motor pads and 36 LEDs at the CAD model's places", max(dev.values()) < 0.0015 and not drot, f"{len(fixed)} parts, largest deviation {max(dev.values()):.4f}")
# the same boxes against the exported STEP: every solid above the board must lie inside some part's box
st = cq.importers.importStep(f"{FAB}/{N}.step").solids().vals()
lost, top = 0, max(s.BoundingBox().zmin for s in [max(st, key=lambda s: s.BoundingBox().xlen)])
for s in st:
    bb = s.BoundingBox()
    if bb.xlen > 80:
        continue
    X, Y = bb.center.x - PX, bb.center.y - PY
    hit = False
    for p in parts:
        if "body" in p:
            q, a = p["body"], math.radians(-p["rotation"])
            u, v = X - q["centre_x"], Y - q["centre_y"]
            if abs(u * math.cos(a) - v * math.sin(a)) <= q["length_x"] / 2 + 0.02 and abs(u * math.sin(a) + v * math.cos(a)) <= q["width_y"] / 2 + 0.02:
                hit = True
                break
    lost += not hit
ok("STEP and placement.json agree", lost == 0, f"{len(st)} solids, {lost} outside every part's box")
open(f"{HERE}/reports/order_files_check.txt", "w").write("\n".join(out) + "\n")
print("\n".join(out))
sys.exit(1 if bad else 0)
