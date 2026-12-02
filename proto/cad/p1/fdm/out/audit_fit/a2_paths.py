"""A-fit audit, step 2: the paths across packages, in steps, on the assembled solids (fdm/out/brep).
Each step: the moving group placed by (turn about z in deg, lift dz in mm); every moving part against every fixed part:
overlap mm3 (only computed when the smallest distance is 0) and the smallest distance with its place.
Run from proto/cad/p1:  bash -c "ulimit -v 4500000; timeout 2400 python3 fdm/out/audit_fit/a2_paths.py [PATH ...]"
"""
import json
import os
import sys
import time

sys.path.insert(0, os.getcwd())
import cadquery as cq  # noqa: E402
from OCP.BRepExtrema import BRepExtrema_DistShapeShape  # noqa: E402

B = "fdm/out/brep/"
OUT = "fdm/out/audit_fit/a2_paths.jsonl"
CACHE = {}


def part(pn):
    if pn not in CACHE:
        import glob
        f = [x for x in glob.glob(B + pn + "_*.brep") if "slice" not in x and "320" not in x]
        CACHE[pn] = cq.Shape.importBrep(f[0])
    return CACHE[pn]


def step_shape(name):
    if name not in CACHE:
        CACHE[name] = cq.importers.importStep("out/step/" + name + ".step").val()
    return CACHE[name]


def get(k):
    if k in CACHE:
        return CACHE[k]
    if k == "HUBTOP":
        CACHE[k] = part("M-H01").intersect(cq.Workplane().box(200, 200, 20, centered=(True, True, False)).translate((0, 0, 0.6)).val())
    elif k == "HUBIN":
        CACHE[k] = part("M-H01").intersect(cq.Workplane().circle(41.0).extrude(40).translate((0, 0, -20)).val())
    elif k == "NUTIN":
        CACHE[k] = part("M-H02").intersect(cq.Workplane().circle(41.0).extrude(40).translate((0, 0, -20)).val())
    elif k == "NUTOUT":
        CACHE[k] = part("M-H02").cut(cq.Workplane().circle(44.8).extrude(40).translate((0, 0, -20)).val())
    else:
        return step_shape(k) if k.startswith("P1_") else part(k)
    return CACHE[k]


def dist(a, b):
    d = BRepExtrema_DistShapeShape(a.wrapped, b.wrapped)
    d.Perform()
    if not d.IsDone():
        return float("nan"), None
    p = d.PointOnShape1(1)
    return d.Value(), (round(p.X(), 2), round(p.Y(), 2), round(p.Z(), 2))


def near(a, b, tol=2.0):
    A, Bb = a.BoundingBox(), b.BoundingBox()
    return not (A.xmin > Bb.xmax + tol or Bb.xmin > A.xmax + tol or A.ymin > Bb.ymax + tol or Bb.ymin > A.ymax + tol
                or A.zmin > Bb.zmax + tol or Bb.zmin > A.zmax + tol)


def place(s, deg, dz):
    return s.rotate((0, 0, 0), (0, 0, 1), deg).translate((0, 0, dz))


def run(name, moving, fixed, steps, out):
    for deg, dz in steps:
        t = time.time()
        rows = []
        for m in moving:
            M = place(get(m), deg, dz)
            for fx in fixed:
                F = get(fx)
                if not near(M, F):
                    continue
                d, p = dist(M, F)
                ov = 0.0
                if d < 1e-4:
                    try:
                        ov = M.intersect(F).Volume()
                    except Exception:  # noqa
                        ov = float("nan")
                rows.append((m, fx, round(d, 3), round(ov, 3), p))
        worst = max([r[3] for r in rows] or [0])
        dmin = min(rows, key=lambda r: r[2]) if rows else None
        r = dict(path=name, deg=deg, dz=dz, worst_ov=round(worst, 3), nearest=dmin, rows=rows, s=round(time.time() - t, 1))
        print(json.dumps(r), flush=True)
        out.write(json.dumps(r) + "\n")
        out.flush()


PATHS = {}
# 1 the upper lid lowered onto the hub at the entry angle (30 deg anticlockwise of locked, D-TL11) and turned clockwise to lock
UP = ["M-FW01", "M-F02", "M-F01", "M-F04", "M-F05", "M-FW02", "M-FW02b"]
LOW = ["HUBTOP", "NUTOUT"]   # hub above z 0.6 (no thread), nut outside r 44.8
s1 = [(30, -0.4)] + [(a, -0.2) for a in range(27, -1, -3)] + \
     [(a, 0.0) for a in (20, 10, 4, 2)] + [(a, -0.4) for a in (20, 10, 2, 0)]   # 30 deg, dz 10 to -0.2 ran first (a2.log)
PATHS["twistlock"] = (UP, LOW, s1)
# 2 the cartridge cap (lid upside down) pushed up the nut's legs at -20 deg, turned 20 deg lifted 0.4, dropped into the dips
s2 = [(-20, z) for z in (-4.0, -1.0, 0.0, 0.4)] + [(a, 0.4) for a in (-15, -10, -5, -2, 0)] + [(0, 0.2), (2, 0.0)]
PATHS["bayonet"] = (["M-C01"], ["NUTIN", "HUBIN"], s2)   # nut and hub inside r 41 (no thread)
# 3 the basket (with the frame and grid in it) pushed straight up onto the cap
s3 = [(0, z) for z in (-4.0, -2.0, -1.0, -0.5, -0.25)]
PATHS["basket"] = (["M-K01"], ["M-C01"], s3)
# 5 the head cap lowered at 12 deg clockwise of home and turned anticlockwise home (BUILD 77)
CAP = ["M-G02", "M-G03", "M-G03b", "M-G07", "M-G08"]
HEADFIX = ["M-G01", "M-G09", "M-T01", "P1_BP-52_pack_r2"]   # board and tray: too slow here (head rows HD-M01, HD-M02)
s5 = [(-12, z) for z in (6.0, 2.0, 0.5, 0.0)] + [(a, 0.0) for a in (-9, -6, -3, -1)]
PATHS["headcap"] = (CAP, HEADFIX, s5)
# 6 the top ring over the dome onto the seat ring: placed 3 / 2 / 1 / 0.5 mm of arc (r 148) to each side of its stop, lowered
s6 = []
for sgn in (1, -1):
    for mm in (3.0, 1.0, 0.5):
        s6.append((sgn * mm / 148.0 * 57.2958, 0.0))
s6 += [(3.0 / 148.0 * 57.2958, z) for z in (8.0, 2.0)] + [(-3.0 / 148.0 * 57.2958, z) for z in (8.0, 2.0)]
PATHS["rim"] = (["M-D05"], ["M-D02", "M-D01"], s6)
# 7 the nut moved down its thread (right hand, pitch 3.0) by a quarter and a whole turn, and the wrong way as a control
s7 = [(-90, -0.75), (-360, -3.0), (90, -0.75)]
PATHS["nut"] = (["M-H02"], ["M-H01", "M-D01"], s7)
# 8 the fan turning: wheel and shroud at 0, 8, 16 deg against the fixed upper lid
s8 = [(8, 0.0), (16, 0.0)]
PATHS["fan"] = (["M-FW02", "M-FW02b"], ["M-FW01", "M-T01", "M-T02", "M-F01", "M-F02", "P1_BP-50_motor_r2"], s8)

# 9 loose parts lifted until they touch: frame and grid (in the basket), nozzle ring (on the cap's rests), guard (on the sleeve)
PATHS["lift_frame"] = (["M-C10", "M-C11"], ["M-C01"], [(0, 0.5), (0, 0.9), (0, 1.0), (0, 1.1)])
PATHS["lift_ring"] = (["M-C02"], ["M-D01", "M-C01"], [(0, 0.4), (0, 0.6), (0, 0.7), (0, 0.8)])
PATHS["lift_guard"] = (["M-F01"], ["M-FW01", "M-F02"], [(0, 0.1), (0, 0.2), (0, 0.3)])

if __name__ == "__main__":
    want = sys.argv[1:] or list(PATHS)
    with open(OUT, "a") as out:
        for k in want:
            mv, fx, st = PATHS[k]
            run(k, mv, fx, st, out)
    print("A2 DONE")
