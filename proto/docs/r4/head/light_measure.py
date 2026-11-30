"""R4 head, light and port: measure the head board's parts on the model (r3 solids + coloured board model).
Writes light_measure.json (bounding boxes of every sub-shape of the head board M-E01 in the lid frame) and
saves the solids the later scripts use as BREP files in a cache folder (not in git).
Run:  cd proto/docs/r4/head && python3 light_measure.py
"""
import json, os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
CAD = os.path.abspath(os.path.join(HERE, "..", "..", "..", "cad", "p1"))
sys.path.insert(0, CAD)
os.chdir(CAD)
import assembly  # noqa
parts, D, _ = assembly.build(verbose=False, only=["puck_top", "puck_head", "harness", "boards"])
CACHE = os.environ.get("R4_CACHE", os.path.join(HERE, "_cache"))
os.makedirs(CACHE, exist_ok=True)

def shp(s):
    return s.val() if hasattr(s, "val") else s

rows = []
for p in parts:
    s = shp(p.shape)
    s.exportBrep(os.path.join(CACHE, "%s_%s.brep" % (p.pn, p.name)))
    if p.pn == "M-E01":
        for i, sub in enumerate(p.subs):
            # a sub is (name, shape, colour) or an object: handle both
            if isinstance(sub, dict):
                name, sh, col = sub.get("name", sub.get("ref", str(i))), shp(sub["shape"]), sub.get("colour", sub.get("color"))
            elif isinstance(sub, (tuple, list)):
                name, sh = sub[0], shp(sub[1])
                col = sub[2] if len(sub) > 2 else None
            else:
                name, sh, col = getattr(sub, "name", str(i)), shp(sub.shape), getattr(sub, "colour", getattr(sub, "color", None))
            bb = sh.BoundingBox()
            c = bb.center
            rows.append(dict(name=str(name), colour=str(col), x0=round(bb.xmin, 3), x1=round(bb.xmax, 3), y0=round(bb.ymin, 3),
                             y1=round(bb.ymax, 3), z0=round(bb.zmin, 3), z1=round(bb.zmax, 3),
                             r=round(math.hypot(c.x, c.y), 3), deg=round(math.degrees(math.atan2(c.y, c.x)) % 360, 2)))
json.dump(rows, open(os.path.join(HERE, "light_measure.json"), "w"), indent=0)
print(len(rows), "sub-shapes of M-E01 written")
