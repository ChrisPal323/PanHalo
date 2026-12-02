"""Printed test version of P1 (FDM, PLA): what every package uses, so that all parts are exported and checked the same way.

A package module (fdm/pkg_<name>.py) builds a list of FdmPart and calls run_package():

    from fdm.tools import FdmPart, place, run_package
    body = ...                                  # the printed part as it sits in the assembly (the r4 frame), no supports
    pb, ops = place(body, [("x", 180)])         # print position: turned, lowest point on z 0, centred on x = y = 0
    parts = [FdmPart("M-H01", "hub", 1, body, pb, ops, supports=[...], replaces=["M-H01"], differs="...", remove="...")]
    if __name__ == "__main__":
        sys.exit(run_package("joint", parts))

run_package writes, for every part:
    fdm/out/stl/<pn>_<name>.stl     the print file: the part in print position together with its designed supports
    fdm/out/brep/<pn>_<name>.brep   the part alone in the ASSEMBLED position (for the whole-lid fit check); for a part of
                                    several identical pieces: all of them in their places (FdmPart.asm)
    fdm/out/png/<pn>_<name>.png     picture of the print position (part grey, designed supports orange): look at it
and for the package:
    fdm/out/<name>_parts.json       the table the lead's integration and BUILD_PROTO.md read
    fdm/out/<name>_report.txt       printcheck and slicecheck of every STL (exit code 1 if any part fails printcheck,
                                    or fails slicecheck while it has no designed support)
One heavy python job at a time on this machine; run under:  bash -c "ulimit -v 4500000; timeout 900 python3 fdm/pkg_<name>.py"
"""
import json
import os
import sys
from dataclasses import dataclass, field

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.dirname(HERE)
if P1 not in sys.path:
    sys.path.insert(0, P1)

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402

OUT = os.path.join(HERE, "out")

# ---------------------------------------------------------------------------------------------------------------- the rules
# (proto/docs/proto_print/DEFINITION.md section 2 explains each; a package may not loosen them without the lead)
RULES = dict(
    material="PLA", nozzle=0.4, line=0.45, layer=0.20, bed=350.0, part_max=335.0,
    walls=3, top_bottom=5, infill=25,
    overhang_deg=45.0,          # from the vertical; faces flatter than this need reshaping or a designed support
    bridge_max=10.0,            # mm free span, flat, held at both ends; never a functional face
    ledge_max=0.6,              # mm unsupported step in one layer
    wall_min=0.9,               # two lines; a designed support's fin may be 0.5 (one line)
    gap_no_fuse=0.3,            # mm in plan between faces that must stay apart (0.2 in z = one layer, only over designed supports)
    foot_chamfer=0.4,           # x 45 deg on the bed-face edge of every fit, bore and thread start (first-layer squash)
    fit_free=0.30,              # per side: parts that slide or turn in use (twist-lock, bayonets, bolt, button, threads' flanks 0.25)
    fit_locate=0.20,            # per side: put together by hand once, must not be tight
    fit_bought=0.30,            # per side to a bought part's outline (board, pack, motor body)
    crush=0.15,                 # per side: interference of a crush rib (0.8 wide, three or more, 30 deg lead-in); never plain interference
    hole_M3_clear=3.5, hole_M2_clear=2.5,       # screw passes (vertical axis as printed)
    hole_M3_form=2.7, hole_M2_form=1.75, hole_M4_form=3.6,   # the screw cuts its own thread in PLA; depth 6 / 5 / 6 or more
    insert_M3=(4.1, 5.8), insert_M2=(3.3, 4.0),  # heat-set insert hole (dia, depth) in PLA for McMaster 94459A130 / 94459A120: the r4 hole + 0.1, 0.8 deeper; 0.5 x 45 lead-in
    thread=dict(pitch=3.0, depth=1.0, flank_deg=45.0, flat=0.5, radial_gap=0.50),   # the printed hub / nut thread (section 2.6; gap 0.50 by ruling 36, was 0.35)
    strain_once=0.018, strain_use=0.010, strain_held=0.003,   # PLA: snapped once / flexed in use / held bent for good
    stress_in_plane=20.0, stress_across_layers=8.0,           # MPa design values, PLA
    E=3300.0,
)


@dataclass
class FdmPart:
    pn: str                     # part number as in BUILD.md ("M-H01"); a new part gets a new M-X number from the lead's list
    name: str                   # plain short name with hyphens ("hub")
    qty: int                    # pieces in one lid
    body: object                # cq shape: the printed part in the ASSEMBLED position (r4 frame), without supports
    print_body: object          # the same part in print position (z 0 = bed)
    ops: list                   # how body becomes print_body: [("x", deg) | ("y", deg) | ("z", deg) | ("t", dx, dy, dz), ...] in order
    supports: list = field(default_factory=list)   # designed supports as separate solids, in print position
    replaces: list = field(default_factory=list)   # r4 part numbers this printed part stands for (its own and any it absorbs)
    differs: str = ""           # one or two plain sentences: what differs from the real part and why
    remove: str = ""            # how the founder takes the designed supports off (empty: none)
    settings: dict = field(default_factory=dict)   # only what differs from the standard settings: layer, infill, walls, brim (mm)
    fasteners: list = field(default_factory=list)  # [(McMaster or buy-line number, quantity, where)] used with this part
    notes: str = ""             # anything the assembly text must say (inserts, order, care)
    asm: object = None          # only for a part of several identical pieces (qty > 1): ALL pieces in their assembled places
                                # (a compound of qty solids); `body` is then one of them, in its own assembled place

    @property
    def key(self):
        return "%s_%s" % (self.pn, self.name)


def apply_ops(shape, ops):
    for op in ops:
        if op[0] in ("x", "y", "z"):
            axis = {"x": V(1, 0, 0), "y": V(0, 1, 0), "z": V(0, 0, 1)}[op[0]]
            shape = shape.rotate(V(0, 0, 0), axis, float(op[1]))
        elif op[0] == "t":
            shape = shape.translate(V(float(op[1]), float(op[2]), float(op[3])))
        else:
            raise ValueError("unknown op %r" % (op,))
    return shape


def place(body, turns=(), centre=True):
    """Turn the part (list of ("x" | "y" | "z", degrees) about the frame's axes, in order), then drop its lowest point onto
    z 0 and, if centre, move the middle of its box to x = y = 0. Returns (print_body, ops)."""
    ops = [tuple(t) for t in turns]
    s = apply_ops(body, ops)
    bb = s.BoundingBox()
    t = ("t", -(bb.xmin + bb.xmax) / 2 if centre else 0.0, -(bb.ymin + bb.ymax) / 2 if centre else 0.0, -bb.zmin)
    ops.append(t)
    return apply_ops(body, ops), ops


def print_shape(p):
    return cq.Compound.makeCompound([p.print_body] + list(p.supports)) if p.supports else p.print_body


def export(p, tol=0.01, ang=0.1):
    for d in ("stl", "brep", "png"):
        os.makedirs(os.path.join(OUT, d), exist_ok=True)
    stl = os.path.join(OUT, "stl", p.key + ".stl")
    print_shape(p).exportStl(stl, tol, ang)
    (p.asm if p.asm is not None else p.body).exportBrep(os.path.join(OUT, "brep", p.key + ".brep"))    # what the whole-lid check loads
    return stl


def picture(p, elev=28, azim=-55):
    import renders_simple as R
    its = [(p.print_body, (0.62, 0.64, 0.66, 1.0))] + [(s, (0.95, 0.55, 0.10, 1.0)) for s in p.supports]
    path = os.path.join(OUT, "png", p.key + ".png")
    bb = p.print_body.BoundingBox()
    R.draw(its, path, elev, azim, "%s %s as printed: %.0f x %.0f x %.1f mm%s" % (p.pn, p.name, bb.xlen, bb.ylen, bb.zlen, "; orange = designed support" if p.supports else ""),
           tol=0.03, ang=0.1)
    return path


def self_check(p):
    """Faults of the part's own data (before any file is written)."""
    f = []
    if not p.body.isValid() or not p.print_body.isValid():
        f.append("invalid solid")
    nb = len(p.body.Solids())
    if nb != 1:
        f.append("the part is %d solids (must be one)" % nb)
    if p.qty > 1:
        if p.asm is None:
            f.append("qty %d but no 'asm' (all pieces in their assembled places, for the whole-lid check)" % p.qty)
        elif len(p.asm.Solids()) != p.qty:
            f.append("'asm' holds %d solids, qty is %d" % (len(p.asm.Solids()), p.qty))
        elif min((s_.Center() - p.body.Center()).Length for s_ in p.asm.Solids()) > 0.05:
            f.append("'body' is not one of the pieces of 'asm' (it must sit in its own assembled place, not on the axis)")
    back = apply_ops(p.body, p.ops)
    if abs(back.Volume() - p.print_body.Volume()) > 1e-3 * max(1.0, p.body.Volume()) or (back.Center() - p.print_body.Center()).Length > 0.01:
        f.append("print_body is not body moved by ops")
    bb = p.print_body.BoundingBox()
    if abs(bb.zmin) > 1e-3:
        f.append("print_body's lowest point is z %.3f, not 0" % bb.zmin)
    for i, s in enumerate(p.supports):
        if not s.isValid():
            f.append("support %d is not a valid solid" % i)
        elif s.BoundingBox().zmin < -1e-3:
            f.append("support %d goes under the bed" % i)
        else:
            v = p.print_body.intersect(s).Volume()
            if v > 0.01:
                f.append("support %d overlaps the part by %.2f mm3 (it must stand 0.2 clear in z and 0.3 in plan)" % (i, v))
    if p.supports and not p.remove:
        f.append("designed supports without a removal sentence")
    if not p.differs and p.replaces != [p.pn]:
        f.append("'differs' is empty")
    return f


def run_package(name, parts, slicer=True, pictures=True):
    """Export, picture, printcheck and slicecheck every part; write fdm/out/<name>_parts.json and _report.txt. Returns 0 or 1."""
    from fdm import printcheck, slicecheck
    rows, lines, bad = [], [], 0
    for p in parts:
        faults = self_check(p)
        stl = export(p)
        if pictures:
            try:
                picture(p)
            except Exception as e:      # a picture never stops the run
                lines.append("  picture of %s failed: %s" % (p.key, e))
        pc = printcheck.check(stl, h=float(p.settings.get("layer", RULES["layer"])), bed=RULES["bed"], png=os.path.join(OUT, "png", "layers"), quiet=True)
        sc = slicecheck.check(stl, layer=float(p.settings.get("layer", RULES["layer"])), infill=int(p.settings.get("infill", RULES["infill"])), quiet=True) if slicer else {}
        faults += ["printcheck: " + f for f in pc["faults"]]
        if sc and not sc.get("ok", True):
            for f in sc["faults"]:
                if p.supports and f.startswith("the slicer would add"):
                    continue             # with designed supports the slicer's wish for supports is information only
                faults.append("slicecheck: " + f)
        ok = not faults
        bad += 0 if ok else 1
        bb = p.print_body.BoundingBox()
        rows.append(dict(pn=p.pn, name=p.name, qty=p.qty, stl="fdm/out/stl/%s.stl" % p.key, brep="fdm/out/brep/%s.brep" % p.key, ops=[list(o) for o in p.ops],
                         size=[round(bb.xlen, 1), round(bb.ylen, 1), round(bb.zlen, 1)], volume_cm3=round(p.body.Volume() / 1000.0, 2),
                         supports=len(p.supports), support_cm3=round(sum(s.Volume() for s in p.supports) / 1000.0, 2), replaces=p.replaces, differs=p.differs,
                         remove=p.remove, settings=p.settings, fasteners=[list(x) for x in p.fasteners], notes=p.notes, ok=ok, faults=faults,
                         minutes=sc.get("minutes"), filament_g=sc.get("filament_g"), slicer_support_mm=sc.get("slicer_support_mm"), bridge_line_max=sc.get("bridge_line_max"),
                         on_bed_mm2=pc.get("first_layer_mm2"), worst_bridge=pc.get("worst_bridge"), worst_ledge=pc.get("worst_ledge"),
                         on_gap_mm2=pc.get("on_gap_mm2"), thin_mm2=pc.get("thin_mm2"), fused_mm2=pc.get("fused_mm2"), bodies=pc.get("bodies")))
        lines.append("%-28s %s  x%d  %5.1f x %5.1f x %5.1f  %6.2f cm3  supports %d (%.2f cm3)  bed %5.0f mm2  bridge %4.1f  ledge %4.2f  on-gap %5.0f mm2  thin %5.1f  fused %5.1f  "
                     "print %s min, %s g, slicer support wish %s mm, longest bridge line %s mm"
                     % (p.key, "ok    " if ok else "FAILED", p.qty, bb.xlen, bb.ylen, bb.zlen, p.body.Volume() / 1000.0, len(p.supports), sum(s.Volume() for s in p.supports) / 1000.0,
                        pc.get("first_layer_mm2", 0), pc.get("worst_bridge", 0), pc.get("worst_ledge", 0), pc.get("on_gap_mm2", 0), pc.get("thin_mm2", 0), pc.get("fused_mm2", 0),
                        sc.get("minutes"), sc.get("filament_g"), sc.get("slicer_support_mm"), sc.get("bridge_line_max")))
        for f in faults:
            lines.append("    FAULT: " + f)
    os.makedirs(OUT, exist_ok=True)
    json.dump(rows, open(os.path.join(OUT, name + "_parts.json"), "w"), indent=1)
    lines.append("package %s: %d parts, %d FAILED" % (name, len(parts), bad))
    open(os.path.join(OUT, name + "_report.txt"), "w").write("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 1 if bad else 0
