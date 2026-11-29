#!/usr/bin/env python3
"""Height and keep-out check of the placed board (host Python with CadQuery):  python3 check_layout.py
Heights come from each footprint's own 3D model (the same files the release's STEP uses). Limits: DESIGN.md 2.
Writes reports/layout_check.txt; exit code 1 on any failure."""
import json, math, os, re, sys
import cadquery as cq
from shapely.geometry import Polygon, Point, box
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import geom
KM = "/opt/kicad9-root/usr/share/kicad/3dmodels"
d = json.load(open(os.path.join(HERE, "reports", "board_dump.json")))
pcb = open(os.path.join(HERE, "P1_M-E02_fan-board.kicad_pcb")).read()
models = {}
for m in re.finditer(r'\(property "Reference" "([^"]+)".*?(?=\(footprint |\Z)', pcb, re.S):
    mm = re.findall(r'\(model "([^"]+)"\s*\(offset\s*\(xyz ([-\d.e]+) ([-\d.e]+) ([-\d.e]+)\)\s*\)', m.group(0))
    models[m.group(1)] = mm
cache = {}
def zmax(path, dz):
    p = path.replace("${KICAD9_3DMODEL_DIR}", KM).replace("${KIPRJMOD}", HERE)
    if p not in cache:
        if not os.path.exists(p):
            cache[p] = None
        else:
            bb = cq.importers.importStep(p).val().BoundingBox()
            cache[p] = bb.zmax
    return None if cache[p] is None else cache[p] + float(dz)
out, fails = [], 0
P = lambda s: (out.append(s), print(s))
P("ref   side  height  limit  model")
TOP_MAX, BOT_MAX = 4.5, 3.4
tall = {"F": [], "B": []}
for ref, p in sorted(d["parts"].items()):
    if not models.get(ref):
        if not ref.startswith(("TP", "P", "H", "NT", "JP")):
            P(f"{ref:5s} {p['side']}  NO MODEL"); fails += 1
        continue
    h = max((zmax(path, dz) or 0) for path, dx, dy, dz in models[ref])
    lim = TOP_MAX if p["side"] == "F" else BOT_MAX
    ok = h <= lim + 1e-6
    fails += not ok
    tall[p["side"]].append((h, ref))
    P(f"{ref:5s} {p['side']}  {h:6.2f}  {lim:4.1f}  {'OK' if ok else 'TOO TALL'}")
for side in "FB":
    P(f"tallest on {'top' if side == 'F' else 'underside'}: " + ", ".join(f"{r} {h:.2f}" for h, r in sorted(tall[side], reverse=True)[:5]))
# the thermostat's two leads lie across the top face from the slot's outer end to J3 (DESIGN 2.1): parts in that lane
lane = box(-13.5, -3.6, 17.0, -0.8)
inlane = []
BODY = {"J6": box(-18.7, -4.2, -14.5, 4.2)}     # J6's housing (DESIGN 2.1); only its flat signal pads reach the lane
for ref, p in d["parts"].items():
    if ref == "J3":
        continue                                 # the leads end in J3's entries
    g = BODY.get(ref) or (Polygon(p["crt"]) if p["crt"] else None)
    if p["side"] == "F" and g is not None and g.intersects(lane) and models.get(ref):
        inlane.append((max((zmax(path, dz) or 0) for path, dx, dy, dz in models[ref]), ref))
P("thermostat lead lane (x -13.5..17, y -3.6..-0.8), tallest parts under the leads: " +
  ", ".join(f"{r} {h:.2f}" for h, r in sorted(inlane, reverse=True)[:6]) +
  (f"; leads (about 1.5 thick, est.) resting on them reach {max(inlane)[0] + 1.5:.2f} "
   f"({'OK, under' if max(inlane)[0] + 1.5 <= TOP_MAX else 'OVER'} the 4.5 limit)" if inlane else ""))
fails += bool(inlane) and max(inlane)[0] + 1.5 > TOP_MAX
# underside keep-outs: boss r 15.5, posts, pilasters, thermostat can
bad = []
can = geom.rot(box(19.5 - 3.7, -10.0, 19.5 + 3.7, 10.0), 75)
for ref, p in d["parts"].items():
    if p["side"] != "B" or not p["crt"]:
        continue
    g = Polygon(p["crt"])
    rmin = min(math.hypot(*c) for c in g.exterior.coords)
    body = g.buffer(-0.25)                       # the part's body and pads: its courtyard less the 0.25 mm margin
    if body.distance(Point(0, 0)) < 15.5 and not ref.startswith(("TP",)):
        bad.append(f"{ref} inside r 15.5 (boss r 15.0 + 0.5; body nearest r {body.distance(Point(0, 0)):.2f})")
    for a, xy in geom.HOLES.items():
        if g.distance(Point(*xy)) < 3.25 + 0.3:
            bad.append(f"{ref} {g.distance(Point(*xy)):.2f} from the post at {a} deg (needs 3.55 from the post's centre)")
    if g.intersects(can.buffer(0.3)):
        bad.append(f"{ref} over the thermostat can")
    # a test pad has no body: its copper (not its courtyard margin) is what meets the pilaster's sponge
    pts = [c for q in p["pads"] for c in q["poly"]] if ref.startswith("TP") else list(g.exterior.coords)
    for lo, hi in geom.PILASTERS:
        for x, y in pts:
            a = math.degrees(math.atan2(y, x)) % 360
            if lo <= a <= hi and math.hypot(x, y) > 24.2:
                bad.append(f"{ref} over the pilaster {lo}-{hi}"); break
P("underside keep-outs: " + ("all clear" if not bad else "; ".join(sorted(set(bad)))))
fails += len(set(bad))
P(f"RESULT: {'PASS' if not fails else 'FAIL'} ({fails} findings)")
open(os.path.join(HERE, "reports", "layout_check.txt"), "w").write("\n".join(out) + "\n")
sys.exit(1 if fails else 0)
