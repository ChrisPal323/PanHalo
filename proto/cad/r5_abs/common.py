"""R5 printed in ABS: what every package shares (definition: ../../docs/r5_abs/DEFINITION.md). Lead's file.

    from common import *                       # R5 sizes, cq helpers, the R5 model as R5, Part, run
    def parts(): return [Part("A18", "rim-quarter-plain", 2, body, [("x", 180)], ..., all=both)]
    if __name__ == "__main__": sys.exit(run("lid", parts(), sys.argv[1:]))      # optional part numbers: only those

run() moves each part to its print position (turns, then lowest point to z 0, centred), writes out/stl, out/brep (assembled
place, all pieces) and out/<package>.json, and checks: one valid solid, printcheck, supcheck (if supports), slicecheck.
"""
import json
import os
import sys
from dataclasses import dataclass, field

HERE = os.path.dirname(os.path.abspath(__file__))
CAD = os.path.dirname(HERE)
sys.path[:0] = [HERE, os.path.join(CAD, "r5"), os.path.join(CAD, "..", "docs", "r5"), os.path.join(CAD, "p1")]
sys.dont_write_bytecode = True
import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402
from lib import Profile, box, compound, cut_all, cylinder, fuse_all, poly_profile, polar_xy, ring, rot, sector  # noqa: E402,F401
from R5_geom import *  # noqa: E402,F401,F403
import model as R5  # noqa: E402,F401
from model import O, Z, A_BOSS, A_FIN, A_TAB, A_PIP, A_LEG, A_WIRE, GRAPHITE, GRAPHITE2, BLACK, STEEL, GLOW, rbox, xz_prism, radial_prism, zlow, vent_closed, blank  # noqa: E402,F401
from fdm import printcheck, slicecheck, supcheck  # noqa: E402

OUT = os.path.join(HERE, "out")
REAL = os.environ.get("R5_REAL", "/tmp/claude-0/s/560774067880/scratchpad/r5q")     # folder written by cad/r5/model.py: bNN.brep, parts.pkl
WALLS, INFILL = 4, 30
BED, BED_USE, BED_H = 220.0, 210.0, 250.0     # the owner's Creality K1: bed, the part with its brim must stay inside BED_USE, height
slicecheck.BASE.update(bed_shape="0x0,%gx0,%gx%g,0x%g" % (BED, BED, BED, BED), max_print_height="%g" % BED_H)
slicecheck.BASE.update(perimeters=str(WALLS), filament_type="ABS", filament_density="1.04", temperature="245", first_layer_temperature="245",
                       bed_temperature="100", first_layer_bed_temperature="100", fan_always_on="0", cooling="0")


@dataclass
class Part:
    no: str                         # A1 to A18
    name: str                       # short, with hyphens
    qty: int
    body: object                    # one piece in its assembled place (home, closed), without supports
    ops: list                       # turns to the print position: [("x" | "y" | "z", degrees), ...]
    colour: tuple = GRAPHITE
    note: str = ""                  # one or two plain sentences: what differs from R5
    settings: dict = field(default_factory=dict)    # only what differs: walls, infill, brim (mm)
    sup: list = field(default_factory=list)         # breakaway pieces, assembled frame
    remove: str = ""                # how they come off
    all: object = None              # qty > 1: every piece in its assembled place, as one compound

    @property
    def key(self):
        return "%s_%s" % (self.no, self.name)


def turned(s, ops):
    for ax, deg in ops:
        s = s.rotate(O, {"x": V(1, 0, 0), "y": V(0, 1, 0), "z": V(0, 0, 1)}[ax], float(deg))
    return s


def to_bed(p):
    """(part, [supports]) in print position"""
    b = turned(p.body, p.ops)
    bb = b.BoundingBox()
    t = V(-(bb.xmin + bb.xmax) / 2, -(bb.ymin + bb.ymax) / 2, -bb.zmin)
    return b.translate(t), [turned(s, p.ops).translate(t) for s in p.sup]


def run(package, plist, only=()):
    bad, rows = 0, []
    for d in ("stl", "brep"):
        os.makedirs(os.path.join(OUT, d), exist_ok=True)
    jf = os.path.join(OUT, package + ".json")
    old = {r["no"]: r for r in json.load(open(jf))} if os.path.exists(jf) else {}
    for p in plist:
        if only and p.no not in only:
            continue
        f = []
        if not p.body.isValid() or len(p.body.Solids()) != 1:
            f.append("must be one valid solid (is %d, valid %s)" % (len(p.body.Solids()), p.body.isValid()))
        if p.qty > 1 and (p.all is None or len(p.all.Solids()) != p.qty):
            f.append("'all' must hold %d pieces" % p.qty)
        b, sup = to_bed(p)
        stl = os.path.join(OUT, "stl", p.key + ".stl")
        (cq.Compound.makeCompound([b] + sup) if sup else b).exportStl(stl, 0.01, 0.1)
        (p.all if p.all is not None else p.body).exportBrep(os.path.join(OUT, "brep", p.key + ".brep"))
        pc = printcheck.check(stl, h=0.2, bed=BED, png=None, quiet=True)
        brim = float(p.settings.get("brim", 0))
        on_bed = [q + 2 * brim for q in pc["size"][:2]]
        if max(on_bed) > BED_USE or pc["size"][2] > BED_H:
            f.append("too large for the bed: %.1f x %.1f with its brim of %g (at most %g x %g), %.1f high (at most %g)" % (on_bed[0], on_bed[1], brim, BED_USE, BED_USE, pc["size"][2], BED_H))
        f += ["printcheck: " + x for x in pc["faults"]]
        slicecheck.BASE.update(perimeters=str(p.settings.get("walls", WALLS)), brim_width="%g" % brim, brim_type="outer_only")      # minutes and grams with the part's brim, as out/print_times.json
        sc = slicecheck.check(stl, layer=0.2, infill=int(p.settings.get("infill", INFILL)), quiet=True)
        f += ["slicecheck: " + x for x in sc.get("faults", []) if not (sup and x.startswith("the slicer would add"))]
        bb = b.BoundingBox()
        r = dict(no=p.no, name=p.name, qty=p.qty, stl=p.key + ".stl", size=[round(q, 1) for q in (bb.xlen, bb.ylen, bb.zlen)], cm3=round(p.body.Volume() / 1000, 2), supports=len(sup),
                 remove=p.remove, note=p.note, settings=p.settings, colour=list(p.colour), minutes=sc.get("minutes"), grams=sc.get("filament_g"), bed_mm2=pc.get("first_layer_mm2"),
                 worst_bridge=pc.get("worst_bridge"), worst_ledge=pc.get("worst_ledge"), file_size=[round(float(q), 1) for q in pc["size"]], on_bed=[round(q, 1) for q in on_bed], faults=f)
        old[p.no] = r
        bad += bool(f)
        print("%-4s %-22s x%d %s  %.1f cm3  %s min  %s g  bed %s mm2  %s" % (p.no, p.name, p.qty, r["size"], r["cm3"], r["minutes"], r["grams"], r["bed_mm2"], "OK" if not f else "FAULTS"), flush=True)
        for x in f:
            print("      -", x[:300], flush=True)
    json.dump([old[k] for k in sorted(old, key=lambda s: int(s[1:]))], open(jf, "w"), indent=1)
    return 1 if bad else 0
