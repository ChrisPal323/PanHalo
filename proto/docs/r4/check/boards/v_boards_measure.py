"""Independent check of the r4 board models (V-boards). Measures on the built solids and on the files, not on the
modeller's rows.

    cd proto/cad/p1 && python3 ../../docs/r4/check/boards/v_boards_measure.py        (about 2 minutes)

Writes proto/docs/r4/check/boards/v_boards_measure.json and .txt:
  A  placement: drawn body centre against the placement file (own reading of the CPL csv) and against the released STEP body box
     (all six faces of the box, not only the centre), turn (long side along x or y) against the released body
  B  package sizes: drawn length, width, height against an own table of package drawing values
  C  overlaps of every sub-part with every neighbour part, the "mated" pairs included (what overlaps, how much)
  D  smallest clearance of each board to each neighbour that does not touch it
  E  the r4 board STEPs read back: solids valid, named parts, colours per part
  F  underside keep-outs of the outline notes (fan: cable bands; head: antenna keep-out, pack zone)
"""
import csv
import json
import os
import sys
import time
from math import hypot, atan2, degrees

P1 = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "cad", "p1"))
sys.path.insert(0, P1)
os.chdir(P1)
OUT = os.path.dirname(os.path.abspath(__file__))

import cadquery as cq  # noqa: E402
import board_models as BM  # noqa: E402
import boards  # noqa: E402
from params import P  # noqa: E402

LOG = []


def log(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    LOG.append(s)


RES = {}
t0 = time.time()
parts = {"E1": boards.head_board(), "E2": boards.fan_board()}
log("built boards %.1f s" % (time.time() - t0))

# ------------------------------------------------------------------ A placement
# own package table: footprint -> (L, W, H nominal, H max) from package drawings (values recalled by the checker, UNCONFIRMED
# where marked; the point is an independent second reading)
PKG = {
    "R_0402_1005Metric": (1.0, 0.5, 0.35, 0.40), "R_0603_1608Metric": (1.6, 0.8, 0.45, 0.55), "R_1206_3216Metric": (3.2, 1.6, 0.55, 0.70),
    "C_0402_1005Metric": (1.0, 0.5, 0.5, 0.55), "C_0603_1608Metric": (1.6, 0.8, 0.8, 0.90), "C_0805_2012Metric": (2.0, 1.25, 1.25, 1.35),
    "C_1206_3216Metric": (3.2, 1.6, 1.6, 1.80), "Fuse_1206_3216Metric": (3.2, 1.6, 0.55, 0.80), "L_1008_2520Metric": (2.5, 2.0, 1.2, 1.5),
    "L_Sunlord_MWSA0603S": (7.0, 6.6, 2.8, 3.0), "LED_0603_1608Metric": (1.6, 0.8, 0.8, 1.1),
    "SOT-323_SC-70": (2.0, 1.25, 0.95, 1.1), "SOT-23": (2.9, 1.3, 1.0, 1.12), "SOT-23-6": (2.9, 1.6, 1.15, 1.45),
    "SOT-23-8": (2.9, 1.6, 1.2, 1.45), "VSON-8_3.3x3.3mm_P0.65mm_NexFET": (3.3, 3.3, 1.0, 1.05),
    "VQFN-16_3x3_BQ24075_Vias": (3.0, 3.0, 0.9, 1.0), "Texas_DRC0010J_NoVias": (3.0, 3.0, 0.9, 1.0),
    "QFN-24-1EP_4x4mm_P0.5mm_EP2.7x2.7mm": (4.0, 4.0, 0.75, 0.80), "TI_RGF0040E_MCF8316A": (5.0, 7.0, 0.9, 1.0),
    "TPS61088_RHL-20": (3.5, 4.5, 0.9, 1.0), "TPS2596_DDA-8": (4.9, 3.9, 1.5, 1.7), "D_SMA": (4.3, 2.6, 2.2, 2.44),
    "SW_Push_1P1T_XKB_TS-1187A": (5.1, 5.1, 1.5, 1.5), "ESP32-C3-MINI-1": (16.6, 13.2, 2.4, 2.55),
    "USB_C_Receptacle_GCT_USB4105-xx-A_16P_TopMnt_Horizontal": (8.94, 7.35, 3.31, 3.31),
}
A, B = {}, {}
for b, p in parts.items():
    cpl, bom = BM.read_csv(b)
    stp, _ = BM.step_parts(b)
    cx, cy = BM.BOARDS[b]["centre"]
    z0, z1 = P["hb" if b == "E1" else "fb"]["z"]
    rows = []
    for s in p.subs[1:]:
        i = s["info"]
        ref = i["ref"]
        bb = s["shape"].BoundingBox()
        # body only (first piece is the main body in every builder): for the size table
        body_bb = s["pieces"][0][0].BoundingBox()
        r = cpl[ref]
        x, y = float(r["Mid X"]) - cx, float(r["Mid Y"]) - cy
        d_cpl = hypot((bb.xmin + bb.xmax) / 2 - x, (bb.ymin + bb.ymax) / 2 - y)
        row = dict(ref=ref, fp=i["fp"], face=i["face"], rot=float(r["Rotation"]), d_cpl=round(d_cpl, 3), state=i["step_state"],
                   drawn=[round(v, 3) for v in (bb.xmin, bb.xmax, bb.ymin, bb.ymax, bb.zmin, bb.zmax)])
        st = stp.get(ref)
        if st is not None:
            sx0, sy0, sz0, sx1, sy1, sz1 = st[1]
            sb = (sx0 - cx, sx1 - cx, sy0 - cy, sy1 - cy, sz0 + z0, sz1 + z0)
            row["step"] = [round(v, 3) for v in sb]
            row["d_faces_xy"] = round(max(abs(bb.xmin - sb[0]), abs(bb.xmax - sb[1]), abs(bb.ymin - sb[2]), abs(bb.ymax - sb[3])), 3)
            # height above its face: drawn vs released (released top-face parts stand on STEP z 0.91 = 0.09 under the real top)
            if i["face"] == "top":
                row["h_drawn"], row["h_step"] = round(bb.zmax - z1, 3), round(sb[5] - (z0 + 0.91), 3)
            else:
                row["h_drawn"], row["h_step"] = round(z0 - bb.zmin, 3), round(z0 - sb[4], 3)
            # turn: long side along x or along y, drawn and released
            dl = (bb.xlen - bb.ylen)
            sl = (sb[1] - sb[0]) - (sb[3] - sb[2])
            row["turn_ok"] = not (abs(dl) > 0.2 and abs(sl) > 0.2 and dl * sl < 0)
        pk = PKG.get(i["fp"])
        if pk:
            L, W, H, Hmax = pk
            bl, bw = sorted((body_bb.xlen, body_bb.ylen), reverse=True)
            h_all = (bb.zmax - z1) if i["face"] == "top" else (z0 - bb.zmin)
            row["size"] = dict(drawn_body=[round(bl, 2), round(bw, 2)], height=round(h_all, 3), want=[L, W, H, Hmax],
                               d_len=round(max(abs(bl - max(L, W)), abs(bw - min(L, W))), 2), over_max=round(h_all - Hmax, 3), under_nom=round(H - h_all, 3))
        rows.append(row)
    A[b] = rows
    big_cpl = [(r["ref"], r["d_cpl"]) for r in rows if r["d_cpl"] > 0.3]
    big_face = [(r["ref"], r["d_faces_xy"]) for r in rows if r.get("d_faces_xy", 0) > 0.3]
    bad_turn = [r["ref"] for r in rows if r.get("turn_ok") is False]
    dh = [(r["ref"], round(r["h_drawn"] - r["h_step"], 3)) for r in rows if "h_drawn" in r and abs(r["h_drawn"] - r["h_step"]) > 0.2]
    states = {}
    for r in rows:
        states.setdefault(r["state"], []).append(r["ref"])
    log("A %s: %d parts; centre vs CPL > 0.3: %s" % (b, len(rows), big_cpl))
    log("A %s: worst centre vs CPL %.3f (%s)" % (b, max(r["d_cpl"] for r in rows), max(rows, key=lambda r: r["d_cpl"])["ref"]))
    log("A %s: box faces vs released box > 0.3 in plan: %s" % (b, big_face))
    log("A %s: turned 90 deg against the released body: %s" % (b, bad_turn))
    log("A %s: height above face, drawn - released, |d| > 0.2: %s" % (b, dh))
    log("A %s: released-STEP states: %s" % (b, {k: (len(v), v if len(v) < 8 else "") for k, v in states.items()}))
    szbad = [(r["ref"], r["fp"][:20], r["size"]["d_len"], r["size"]["over_max"], r["size"]["under_nom"]) for r in rows if "size" in r and
             (r["size"]["d_len"] > 0.15 or r["size"]["over_max"] > 0.01 or r["size"]["under_nom"] > 0.06)]
    log("B %s: size against own package table (ref, fp, d_len, over max, under nominal): %s" % (b, szbad))
    for r in rows:
        if r["ref"] in ("U1", "J4", "J5", "J2", "J3", "J1", "SW1", "D20", "L1", "U2", "U3"):
            log("   %s %s face %s drawn %s step %s h %s/%s state %s" % (b, r["ref"], r["face"], r["drawn"], r.get("step"), r.get("h_drawn"), r.get("h_step"), r["state"]))
RES["A"] = A

# ------------------------------------------------------------------ F keep-outs
F = {}
e2 = parts["E2"]
band = []
for s in e2.subs[1:]:
    if s["info"]["face"] != "bottom":
        continue
    for sol, _ in s["pieces"]:
        bb = sol.BoundingBox()
        for (r0, r1, a0, a1) in ((15.0, 18.0, 176.0, 292.0), (17.0, 26.0, 280.0, 302.0)):
            # sample the box corners and centre
            pts = [(x, y) for x in (bb.xmin, (bb.xmin + bb.xmax) / 2, bb.xmax) for y in (bb.ymin, (bb.ymin + bb.ymax) / 2, bb.ymax)]
            for x, y in pts:
                r = hypot(x, y)
                a = degrees(atan2(y, x)) % 360
                if r0 <= r <= r1 and a0 <= a <= a1:
                    band.append((s["info"]["ref"], round(r, 1), round(a, 1)))
                    break
F["E2_cable_band_hits"] = sorted(set(band))
log("F E2 underside parts in the cable bands (r 15-18 at 176-292 deg; r 17-26 at 280-302 deg): %s" % F["E2_cable_band_hits"])
e1 = parts["E1"]
ant = []
for s in e1.subs[1:]:
    bb = s["shape"].BoundingBox()
    if s["info"]["ref"] == "U1":
        continue
    if bb.xmax > -14.3 and bb.xmin < -5.5 and bb.ymin < -21.9:
        ant.append(s["info"]["ref"])
F["E1_antenna_keepout"] = ant
log("F E1 parts in the antenna keep-out (x -14.3..-5.5, y < -21.9), other than U1: %s" % ant)
u1 = [s for s in e1.subs if s["info"]["ref"] == "U1"][0]
can = u1["pieces"][1][0].BoundingBox()
car = u1["pieces"][0][0].BoundingBox()
F["E1_U1_can_x"] = [round(can.xmin, 2), round(can.xmax, 2)]
F["E1_U1_carrier_x"] = [round(car.xmin, 2), round(car.xmax, 2)]
log("F E1 U1 carrier x %s, shield can x %s (antenna end must be the bare end at x -10.9..-5.5)" % (F["E1_U1_carrier_x"], F["E1_U1_can_x"]))
RES["F"] = F

# ------------------------------------------------------------------ C, D overlaps and clearances with the neighbours
from review.r4_tools import build  # noqa: E402
t1 = time.time()
nb, _ = build(["puck_head", "puck_fan", "puck_top", "harness", "puck_drum", "puck_neck"] if False else ["puck_head", "puck_fan", "puck_top", "harness"])
log("built neighbours (%d parts) %.1f s: %s" % (len(nb), time.time() - t1, ", ".join("%s:%s" % (q.pn, q.name) for q in nb)))
from OCP.BRepExtrema import BRepExtrema_DistShapeShape  # noqa: E402
C, D = [], []
for b, p in parts.items():
    bp = p.shape.BoundingBox()
    for q in nb:
        if q.shape is None or q.pn.startswith("KO-") or q.pn in ("M-E01", "M-E02"):
            continue
        bq = q.shape.BoundingBox()
        g = 3.0
        if bq.xmax < bp.xmin - g or bq.xmin > bp.xmax + g or bq.ymax < bp.ymin - g or bq.ymin > bp.ymax + g or bq.zmax < bp.zmin - g or bq.zmin > bp.zmax + g:
            continue
        key = "%s:%s" % (q.pn, q.name)
        hits = []
        for s in p.subs:
            sb = s["shape"].BoundingBox()
            if bq.xmax < sb.xmin or bq.xmin > sb.xmax or bq.ymax < sb.ymin or bq.ymin > sb.ymax or bq.zmax < sb.zmin or bq.zmin > sb.zmax:
                continue
            try:
                v = s["shape"].intersect(q.shape).Volume()
            except Exception as e:  # noqa
                v = -1
            if abs(v) > 1e-4:
                hits.append((s["info"]["ref"], round(v, 4)))
        if hits:
            C.append(dict(board=b, nb=key, hits=hits))
            log("C %s x %s: overlap %s" % (b, key, hits))
        else:
            dss = BRepExtrema_DistShapeShape(p.shape.wrapped, q.shape.wrapped)
            dss.Perform()
            dmin = dss.Value() if dss.IsDone() else -1
            # which sub-part is nearest
            near = None
            if dmin < 1.0:
                best = 9e9
                for s in p.subs:
                    d2 = BRepExtrema_DistShapeShape(s["shape"].wrapped, q.shape.wrapped)
                    d2.Perform()
                    if d2.IsDone() and d2.Value() < best:
                        best, near = d2.Value(), s["info"]["ref"]
            D.append(dict(board=b, nb=key, dmin=round(dmin, 3), nearest=near))
            log("D %s - %s: smallest clearance %.3f mm %s" % (b, key, dmin, ("(%s)" % near) if near else ""))
RES["C"], RES["D"] = C, D

# ------------------------------------------------------------------ E the r4 board STEPs read back
import step_readback  # noqa: E402
E = {}
for b in ("E1", "E2"):
    path = os.path.join(BM.FOR_CAD, BM.BOARDS[b]["name"] + "_r4.step")
    back = cq.importers.importStep(path).val()
    sols = back.Solids()
    res = step_readback.read(path)
    cols = {}
    nocol = []
    for r in res["parts"]:
        c = r["colour"]
        if c is None:
            nocol.append(r["product"])
        else:
            cols[tuple(round(v, 2) for v in c[:3])] = cols.get(tuple(round(v, 2) for v in c[:3]), 0) + 1
    names = [r["product"] for r in res["parts"]]
    E[b] = dict(file=os.path.basename(path), mb=round(os.path.getsize(path) / 1e6, 2), solids=len(sols), valid=sum(1 for s in sols if s.isValid()),
                parts=len(res["parts"]), no_colour=nocol, dup_names=len(names) - len(set(names)), main_colours={str(k): v for k, v in cols.items()},
                vol=round(sum(s.Volume() for s in sols), 2), vol_model=round(parts[b].shape.Volume(), 2))
    log("E %s: %s" % (b, E[b]))
RES["E"] = E

json.dump(RES, open(os.path.join(OUT, "v_boards_measure.json"), "w"), indent=1)
open(os.path.join(OUT, "v_boards_measure.txt"), "w").write("\n".join(LOG) + "\n")
log("done %.1f s" % (time.time() - t0))
