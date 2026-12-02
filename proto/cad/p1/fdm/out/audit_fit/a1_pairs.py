"""A-fit audit, step 1: interface gaps and overlaps of the printed parts (assembled BREPs) with each other and with the
bought parts (r4 STEP files in out/step, placed as in r4). One row per pair: overlap mm3, smallest distance mm, where.
Run from proto/cad/p1:  bash -c "ulimit -v 4500000; timeout 1500 python3 fdm/out/audit_fit/a1_pairs.py"
"""
import json
import os
import sys
import time

sys.path.insert(0, os.getcwd())
import cadquery as cq  # noqa: E402
from OCP.BRepExtrema import BRepExtrema_DistShapeShape  # noqa: E402

B = "fdm/out/brep/"
S = "out/step/"
OUT = "fdm/out/audit_fit/a1_pairs.jsonl"


def brep(n):
    return cq.Shape.importBrep(B + n + ".brep")


def step(n):
    return cq.importers.importStep(S + n + ".step").val()


def dist(a, b):
    d = BRepExtrema_DistShapeShape(a.wrapped, b.wrapped)
    d.Perform()
    if not d.IsDone():
        return float("nan"), None, None
    p1, p2 = d.PointOnShape1(1), d.PointOnShape2(1)
    return d.Value(), (round(p1.X(), 2), round(p1.Y(), 2), round(p1.Z(), 2)), (round(p2.X(), 2), round(p2.Y(), 2), round(p2.Z(), 2))


def common(a, b):
    try:
        return a.intersect(b).Volume()
    except Exception as e:  # noqa
        return float("nan")


P = {}
for n in ["M-H01_hub", "M-H02_clamp-nut", "M-D01_dome", "M-D02_seat-ring", "M-D05_top-ring", "M-FW01_lower-drum", "M-F02_pilot-sleeve",
          "M-F01_inlet-guard", "M-F04_plunger-plugs", "M-F05_screw-caps", "M-T01_drum-top", "M-T02_hat", "M-FW02_fan-wheel", "M-FW02b_fan-shroud",
          "M-G01_head-base", "M-G02_head-cap", "M-G03_button", "M-G03b_button-keeper", "M-G05_spreader-plate", "M-G06_light-tray",
          "M-G07_usb-plug", "M-G08_window-segment", "M-G09_latch-bolt", "M-C01_cartridge-cap", "M-C02_nozzle-ring", "M-C10_filter-frame",
          "M-C11_top-grid", "M-K01_basket"]:
    P[n.split("_")[0]] = brep(n)
BT = {}
for n in ["P1_BP-50_motor_r2", "P1_BP-50_motor-leads_r2", "P1_BP-52_pack_r2", "P1_BP-52_pack-wires_r2", "P1_M-E01_head-board_r4",
          "P1_M-E02_fan-board_r4", "P1_BP-16_fan-board-screws_r4", "P1_BP-16_column-screws_r4", "P1_BP-16_collar-screws_r4",
          "P1_BP-17_rim-screws_r4", "P1_BP-50(lid)_lock-screw_r2", "P1_BP-59_motor-screws_r2", "P1_BP-59_cup-screws_r2",
          "P1_BP-59_tray-screws_r4", "P1_BP-70_collar-inserts_r4", "P1_BP-70_column-inserts_r4", "P1_BP-71_post-inserts_r4",
          "P1_BP-72_ball-plungers_r4", "P1_BP-54_head-cable_r2", "P1_BP-54_fan-board-plugs_r2", "P1_BP-55_supply-wires_r2",
          "P1_BP-55_J3-wire-link_r2"]:
    try:
        BT[n[3:].rsplit("_", 1)[0]] = step(n)
    except Exception as e:  # noqa
        print("STEP fail", n, e)

PAIRS = [
    # printed - printed, interfaces of definition 3 and the neighbours
    ("M-H01", "M-D01"), ("M-H02", "M-D01"), ("M-H01", "M-H02"), ("M-H01", "M-FW01"), ("M-H01", "M-F02"), ("M-H02", "M-FW01"),
    ("M-D01", "M-FW01"), ("M-H02", "M-C01"), ("M-H01", "M-C01"), ("M-F02", "M-C01"), ("M-FW01", "M-C01"), ("M-C01", "M-D01"),
    ("M-C02", "M-D01"), ("M-C02", "M-C01"), ("M-C02", "M-H02"), ("M-K01", "M-C01"), ("M-K01", "M-D01"), ("M-C10", "M-C01"),
    ("M-C10", "M-K01"), ("M-C11", "M-C10"), ("M-C11", "M-C01"), ("M-C10", "M-H02"), ("M-D01", "M-D02"), ("M-D01", "M-D05"),
    ("M-D02", "M-D05"), ("M-FW01", "M-T01"), ("M-FW01", "M-FW02"), ("M-FW01", "M-FW02b"), ("M-T01", "M-FW02"), ("M-T01", "M-FW02b"),
    ("M-T01", "M-T02"), ("M-T02", "M-FW02"), ("M-FW02", "M-FW02b"), ("M-F02", "M-FW02"), ("M-C01", "M-FW02"), ("M-F01", "M-FW01"),
    ("M-F01", "M-F02"), ("M-F01", "M-FW02"), ("M-F02", "M-FW01"), ("M-F04", "M-FW01"), ("M-F05", "M-FW01"), ("M-T01", "M-G01"),
    ("M-G01", "M-G02"), ("M-G09", "M-G01"), ("M-G09", "M-G02"), ("M-G09", "M-T01"), ("M-G05", "M-G01"), ("M-G06", "M-G02"),
    ("M-G06", "M-G01"), ("M-G03", "M-G02"), ("M-G03b", "M-G02"), ("M-G03", "M-G03b"), ("M-G07", "M-G02"), ("M-G08", "M-G02"),
    ("M-G08", "M-G06"), ("M-G07", "M-G01"), ("M-G02", "M-T01"),
    # printed - bought
    ("BP-50_motor", "M-T02"), ("BP-50_motor", "M-FW02"), ("BP-50_motor", "M-T01"), ("BP-50_motor-leads", "M-T02"),
    ("BP-50_motor-leads", "M-T01"), ("M-E02_fan-board", "M-T02"), ("M-E02_fan-board", "M-T01"), ("M-E02_fan-board", "M-G01"),
    ("M-E02_fan-board", "M-FW02"), ("BP-16_fan-board-screws", "M-T02"), ("BP-16_fan-board-screws", "M-G01"),
    ("BP-59_motor-screws", "M-T02"), ("BP-59_motor-screws", "BP-50_motor"), ("BP-59_cup-screws", "M-FW02"), ("BP-59_cup-screws", "BP-50_motor"),
    ("BP-59_cup-screws", "M-FW01"), ("BP-59_cup-screws", "M-F01"),
    ("BP-16_column-screws", "M-FW01"), ("BP-16_column-screws", "M-T01"), ("BP-16_column-screws", "M-F05"), ("BP-70_column-inserts", "M-T01"),
    ("BP-70_collar-inserts", "M-T01"), ("BP-16_column-screws", "BP-70_column-inserts"), ("BP-16_collar-screws", "M-G01"),
    ("BP-16_collar-screws", "M-T01"), ("BP-16_collar-screws", "BP-70_collar-inserts"), ("BP-16_collar-screws", "M-G05"),
    ("M-E01_head-board", "M-G01"), ("M-E01_head-board", "M-G02"), ("M-E01_head-board", "M-G06"), ("M-E01_head-board", "M-G03"),
    ("M-E01_head-board", "M-G03b"), ("M-E01_head-board", "M-G09"), ("M-E01_head-board", "M-G07"), ("M-E01_head-board", "M-G05"),
    ("BP-52_pack", "M-G01"), ("BP-52_pack", "M-G05"), ("BP-52_pack", "M-E01_head-board"), ("BP-52_pack", "M-G09"),
    ("BP-71_post-inserts", "M-G01"), ("BP-59_tray-screws", "M-G06"), ("BP-59_tray-screws", "M-G01"), ("BP-59_tray-screws", "BP-71_post-inserts"),
    ("BP-59_tray-screws", "M-G02"),
    ("BP-72_ball-plungers", "M-FW01"), ("BP-72_ball-plungers", "M-H01"), ("BP-72_ball-plungers", "M-F04"),
    ("BP-17_rim-screws", "M-D02"), ("BP-17_rim-screws", "M-D05"), ("BP-17_rim-screws", "M-D01"),
    ("BP-50(lid)_lock-screw", "M-H02"), ("BP-50(lid)_lock-screw", "M-H01"),
    ("BP-54_head-cable", "M-G01"), ("BP-54_head-cable", "M-T01"), ("BP-54_head-cable", "M-T02"), ("BP-54_head-cable", "M-G05"),
    ("BP-55_supply-wires", "M-G01"), ("BP-55_supply-wires", "M-T01"), ("BP-55_supply-wires", "M-G05"), ("BP-54_fan-board-plugs", "M-T01"),
    ("BP-54_fan-board-plugs", "M-G01"), ("BP-52_pack-wires", "M-G01"), ("BP-52_pack-wires", "M-G05"), ("BP-55_J3-wire-link", "M-G01"),
    ("BP-55_J3-wire-link", "M-T01"),
]
# thread lofts make the distance very slow: the hub and nut are cut to the region the partner can reach (said in the audit)
_hub, _nut = P["M-H01"], P["M-H02"]
HUB_TOP = _hub.intersect(cq.Workplane().box(200, 200, 20, centered=(True, True, False)).translate((0, 0, 0.6)).val())
HUB_IN = _hub.intersect(cq.Workplane().circle(41.0).extrude(40).translate((0, 0, -20)).val())
NUT_IN = _nut.intersect(cq.Workplane().circle(41.0).extrude(40).translate((0, 0, -20)).val())
NUT_OUT = _nut.cut(cq.Workplane().circle(44.8).extrude(40).translate((0, 0, -20)).val())
SUB = {("M-H01", "M-FW01"): (HUB_TOP, None), ("M-H01", "M-F02"): (HUB_TOP, None), ("M-H01", "M-C01"): (HUB_IN, None),
       ("M-H02", "M-C01"): (NUT_IN, None), ("M-H02", "M-FW01"): (NUT_OUT, None), ("BP-72_ball-plungers", "M-H01"): (None, HUB_TOP),
       ("BP-50(lid)_lock-screw", "M-H01"): (None, HUB_IN.fuse(_hub.intersect(cq.Workplane().box(200, 200, 8, centered=(True, True, False)).translate((0, 0, -7.2)).val())))}
SUB.update({("M-C02", "M-H02"): (None, NUT_OUT), ("M-C10", "M-H02"): (None, NUT_IN)})
SKIP = {("M-H01", "M-H02")}
ALL = dict(P)
ALL.update(BT)
done = set()
if os.path.exists(OUT):
    for line in open(OUT):
        r = json.loads(line)
        done.add((r["a"], r["b"]))
f = open(OUT, "a")
if not os.path.exists(OUT + ".vol"):
    json.dump({k: [v.Volume(), [round(x, 2) for x in (v.BoundingBox().xmin, v.BoundingBox().xmax, v.BoundingBox().ymin, v.BoundingBox().ymax,
                                                     v.BoundingBox().zmin, v.BoundingBox().zmax)], len(v.Solids())] for k, v in ALL.items()},
              open(OUT + ".vol", "w"), indent=0)
for a, b in PAIRS:
    if (a, b) in done:
        continue
    if a not in ALL or b not in ALL:
        print("missing", a, b)
        continue
    t = time.time()
    if (a, b) in SKIP:
        continue
    A, Bs = ALL[a], ALL[b]
    if (a, b) in SUB:
        A = SUB[(a, b)][0] or A
        Bs = SUB[(a, b)][1] or Bs
    ba, bb = A.BoundingBox(), Bs.BoundingBox()
    if ba.xmin > bb.xmax + 3 or bb.xmin > ba.xmax + 3 or ba.ymin > bb.ymax + 3 or bb.ymin > ba.ymax + 3 or ba.zmin > bb.zmax + 3 or bb.zmin > ba.zmax + 3:
        r = dict(a=a, b=b, far=True)
    else:
        if "lock-screw" in a:
            v = common(A, Bs)
            d, p1, p2 = (0.0 if v > 1e-4 else float("nan")), None, None
        else:
            d, p1, p2 = dist(A, Bs)
            v = common(A, Bs) if d < 1e-4 else 0.0
        r = dict(a=a, b=b, ov=round(v, 3), d=round(d, 3), p=p1, q=p2, s=round(time.time() - t, 1))
    print(json.dumps(r), flush=True)
    f.write(json.dumps(r) + "\n")
    f.flush()
print("A1 DONE")
