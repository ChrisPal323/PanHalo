"""A second, independent judge of every STL: slice it with PrusaSlicer (command line), once with supports OFF (print time,
filament) and once with the slicer's automatic supports ON. If the slicer wants to add support material, the part is not
self-supporting as drawn: the places are listed.

    python3 fdm/slicecheck.py FILE.stl [FILE2.stl ...] [--json OUT.json] [--keep DIR] [--layer 0.2] [--infill 25]

Bridges: the slicer lays every bridge of one region in ONE direction. A ring-shaped ceiling between two round walls is
therefore bridged along the ring in places, however narrow the ring is. The G-code's "Bridge infill" lines are laid over the
STL's own layers (fdm/printcheck.py): the longest stretch of one bridge line with NO material in the two layers under it
(part or designed support) is measured; more than BRIDGE_LINE_MAX (15 mm) is a fault (the place is listed). Bridge lines that
lie on the part's own infill are not counted.

Settings (the ones BUILD_PROTO.md tells the founder to use): PLA, nozzle 0.4, layer 0.20, 3 walls, 5 top and bottom layers,
infill 25 % (--infill), bed 350 x 350, no brim, no raft. Support test: automatic supports for faces flatter than 40 degrees from the bed (steeper than 50 degrees from the vertical),
bridges not supported. Tolerance: SUPPORT_OK mm of support filament (a few specks the slicer puts under facets) passes.
Needs the package prusa-slicer (apt). Exit code 1 if a file needs slicer supports or cannot be sliced.
"""
import json
import os
import re
import subprocess
import sys
import tempfile

SUPPORT_OK = 15.0      # mm of 1.75 filament (about 0.04 cm3) of slicer support that is ignored
BRIDGE_LINE_MAX = 15.0 # mm: the longest free stretch of one bridge line (a 10 mm span crossed at 45 degrees is 14)
BASE = dict(
    printer_technology="FFF", bed_shape="0x0,350x0,350x350,0x350", max_print_height="350", nozzle_diameter="0.4",
    filament_diameter="1.75", filament_type="PLA", filament_density="1.24", temperature="215", first_layer_temperature="215",
    bed_temperature="60", first_layer_bed_temperature="60", layer_height="0.2", first_layer_height="0.2", perimeters="3",
    top_solid_layers="5", bottom_solid_layers="5", fill_density="25%", fill_pattern="gyroid", extrusion_width="0.45",
    first_layer_extrusion_width="0.45", perimeter_speed="50", external_perimeter_speed="30", infill_speed="80",
    solid_infill_speed="60", top_solid_infill_speed="40", travel_speed="180", first_layer_speed="25", bridge_speed="30",
    skirts="0", brim_width="0", raft_layers="0", gcode_comments="0", gcode_flavor="marlin2", use_relative_e_distances="1",
    retract_length="0.8", cooling="1", fan_always_on="1", thin_walls="1", gap_fill_enabled="1", ensure_vertical_shell_thickness="1",
    complete_objects="0", start_gcode="G28", end_gcode="M104 S0", layer_gcode="G92 E0",
)
SUP = dict(support_material="1", support_material_auto="1", support_material_threshold="40", support_material_buildplate_only="0",
           dont_support_bridges="1", support_material_contact_distance="0.2", support_material_spacing="2", support_material_style="grid")


def slice_one(stl, cfg, out):
    with tempfile.NamedTemporaryFile("w", suffix=".ini", delete=False) as f:
        for k, v in cfg.items():
            f.write("%s = %s\n" % (k, v))
        ini = f.name
    cmd = ["prusa-slicer", "--export-gcode", "--center", "175,175", "--load", ini, "--output", out, stl]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=3000)
    os.unlink(ini)
    return r.returncode, (r.stdout + r.stderr)[-1500:]


def read_gcode(path):
    """Filament (mm) per feature type, the heights at which support material is drawn, time and total filament."""
    typ, z, e_by, sup_z, sup_xy = None, 0.0, {}, {}, []
    t = fil_g = fil_mm = None
    x = y = 0.0
    br = []            # bridge lines longer than the limit: (x0, y0, x1, y1, z) in G-code coordinates
    for line in open(path, errors="replace"):
        if line.startswith(";TYPE:"):
            typ = line[6:].strip()
        elif line.startswith(";Z:"):
            z = float(line[3:])
        elif line.startswith("G1 "):
            mx, my, me = re.search(r"X(-?[\d.]+)", line), re.search(r"Y(-?[\d.]+)", line), re.search(r"E(-?[\d.]+)", line)
            x0, y0 = x, y
            if mx:
                x = float(mx.group(1))
            if my:
                y = float(my.group(1))
            if me and typ == "Bridge infill" and float(me.group(1)) > 0:
                if ((x - x0) ** 2 + (y - y0) ** 2) ** 0.5 > BRIDGE_LINE_MAX and len(br) < 200000:
                    br.append((x0, y0, x, y, z))
            if me and typ:
                e = float(me.group(1))
                if e > 0:
                    e_by[typ] = e_by.get(typ, 0.0) + e
                    if typ.startswith("Support material"):
                        sup_z[z] = sup_z.get(z, 0.0) + e
                        if len(sup_xy) < 2000:
                            sup_xy.append((round(x - 175.0, 1), round(y - 175.0, 1), z))
        elif line.startswith("; estimated printing time (normal mode)"):
            t = line.split("=", 1)[1].strip()
        elif line.startswith("; filament used [g]"):
            fil_g = float(line.split("=", 1)[1].split(",")[0])
        elif line.startswith("; filament used [mm]"):
            fil_mm = float(line.split("=", 1)[1].split(",")[0])
    return dict(by_type={k: round(v, 1) for k, v in e_by.items()}, support_z=sup_z, support_xy=sup_xy, time=t, filament_g=fil_g, filament_mm=fil_mm,
                bridge_lines=br)


def free_bridges(stl, lines, layer):
    """Longest stretch of a bridge line with no material in the two layers under it: (length, (x, y, z) in the STL's frame, count over the limit)."""
    if not lines:
        return 0.0, None, 0
    import trimesh
    from shapely.geometry import LineString
    from shapely.ops import unary_union
    try:
        from fdm import printcheck
    except ImportError:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import printcheck
    m = trimesh.load(stl, force="mesh")
    m.merge_vertices()
    lo, hi = m.bounds
    cx, cy = (lo[0] + hi[0]) / 2.0, (lo[1] + hi[1]) / 2.0          # the slicer centres the object's box on the bed's middle (175, 175)
    hs, P, _ = printcheck.layers_of(m, layer)
    under = {}
    worst, where, n = 0.0, None, 0
    for x0, y0, x1, y1, z in lines:
        k = int(round(z / layer)) - 1                                # index of the layer this line belongs to
        if k < 1 or k >= len(P):
            continue
        if k not in under:
            below = [g for g in (P[k - 1], P[k - 2] if k >= 2 else None) if g is not None and not g.is_empty]
            under[k] = unary_union(below).buffer(0.25) if below else None
        seg = LineString([(x0 - 175.0 + cx, y0 - 175.0 + cy), (x1 - 175.0 + cx, y1 - 175.0 + cy)])
        free = seg if under[k] is None else seg.difference(under[k])
        if free.is_empty:
            continue
        for g in getattr(free, "geoms", [free]):
            L = g.length
            if L > BRIDGE_LINE_MAX:
                n += 1
            if L > worst:
                c = g.interpolate(0.5, normalized=True)
                worst, where = L, (round(c.x, 1), round(c.y, 1), round(z, 2))
    return round(worst, 1), where, n


def minutes(t):
    if not t:
        return None
    m = 0.0
    for v, u in re.findall(r"(\d+)([dhms])", t):
        m += int(v) * {"d": 1440, "h": 60, "m": 1, "s": 1 / 60.0}[u]
    return round(m)


def check(stl, keep=None, layer=0.2, infill=25, quiet=False):
    name = os.path.splitext(os.path.basename(stl))[0]
    d = keep or tempfile.mkdtemp(prefix="slice_")
    os.makedirs(d, exist_ok=True)
    cfg = dict(BASE, layer_height=str(layer), first_layer_height=str(layer), fill_density="%d%%" % infill)
    R = dict(file=os.path.basename(stl), faults=[])
    g0 = os.path.join(d, name + "_plain.gcode")
    rc, log = slice_one(stl, cfg, g0)
    if rc != 0 or not os.path.exists(g0):
        R["faults"].append("PrusaSlicer could not slice it: " + log.strip().splitlines()[-1][:200] if log.strip() else "no output")
        R["ok"] = False
        return R
    a = read_gcode(g0)
    bmax, bat, bn = free_bridges(stl, a["bridge_lines"], layer)
    R.update(time=a["time"], minutes=minutes(a["time"]), filament_g=a["filament_g"], overhang_mm=a["by_type"].get("Overhang perimeter", 0.0),
             bridge_mm=a["by_type"].get("Bridge infill", 0.0), bridge_line_max=bmax, bridge_line_at=bat)
    if bmax > BRIDGE_LINE_MAX:
        R["faults"].append("bridge: the slicer draws %d bridge line(s) with more than %.0f mm of air under them; the longest free stretch is %.1f mm at z %.2f, x %.1f, y %.1f "
                           "(a ring-shaped ceiling is bridged along the ring: cut it into sectors of 20 degrees or less by walls, or carry it on fins)"
                           % (bn, BRIDGE_LINE_MAX, bmax, bat[2], bat[0], bat[1]))
    g1 = os.path.join(d, name + "_support.gcode")
    rc, log = slice_one(stl, dict(cfg, **SUP), g1)
    if rc != 0 or not os.path.exists(g1):
        R["faults"].append("PrusaSlicer could not slice it with supports on")
        R["ok"] = False
        return R
    b = read_gcode(g1)
    sup = sum(v for k, v in b["by_type"].items() if k.startswith("Support material"))
    R["slicer_support_mm"] = round(sup, 1)
    if sup > SUPPORT_OK:
        zs = sorted(b["support_z"])
        xs = [p[0] for p in b["support_xy"]]
        ys = [p[1] for p in b["support_xy"]]
        R["support_where"] = dict(z=[zs[0], zs[-1]], x=[min(xs), max(xs)], y=[min(ys), max(ys)])
        R["faults"].append("the slicer would add %.0f mm of support filament (z %.1f to %.1f, x %.0f to %.0f, y %.0f to %.0f from the part's centre)"
                           % (sup, zs[0], zs[-1], min(xs), max(xs), min(ys), max(ys)))
    if not keep:
        for g in (g0, g1):
            os.unlink(g)
    R["ok"] = not R["faults"]
    if not quiet:
        print("%s: %s  print time %s, filament %.1f g; overhang walls %.0f mm, bridge lines %.0f mm (longest free stretch %.1f); slicer support wanted: %.0f mm"
              % (R["file"], "ok" if R["ok"] else "FAILED", R["time"], R["filament_g"] or 0, R["overhang_mm"], R["bridge_mm"], R["bridge_line_max"], R["slicer_support_mm"]))
        for f in R["faults"]:
            print("  FAULT: " + f)
    return R


def main(argv):
    a = list(argv)
    def opt(name, default, cast=str):
        if name in a:
            i = a.index(name)
            v = cast(a[i + 1])
            del a[i:i + 2]
            return v
        return default
    js, keep = opt("--json", None), opt("--keep", None)
    layer, infill = opt("--layer", 0.2, float), opt("--infill", 25, int)
    files = [x for x in a if not x.startswith("--")]
    if not files:
        print(__doc__)
        return 2
    res = [check(f, keep=keep, layer=layer, infill=infill) for f in files]
    if js:
        json.dump(res, open(js, "w"), indent=1)
    bad = [r["file"] for r in res if not r["ok"]]
    print("slicecheck: %d file(s), %d FAILED%s" % (len(res), len(bad), (": " + ", ".join(bad)) if bad else ""))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
