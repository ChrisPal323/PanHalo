"""PanHalo P1, round r4 - the visible artwork of the two boards from their RELEASED gerber files (brief 10.20 item 1;
independent check boards_check.md finding 1): the solder-mask openings (bare ENIG gold: every pad, placed or not, test
points, the fan board's bare ring) and the white print (silkscreen), each face separately.

    python3 board_artwork.py          read the 8 gerbers, write proto/pcb/for_cad/P1_M-E0x_*_r4_artwork.json (needs shapely)

The JSON holds polygons in the lid's CAD frame (mm, board centre at x 0, y 0, seen from above), so that building the model
needs no gerber reader and no shapely: board_models.board_body() inlays them 0.035 (gold) and 0.015 (print) deep into the
board, so the board's outside does not change (brief 10.20 item 3). The gerbers themselves are not changed.

Frame: the gerbers use the placement files' origin (checked: every placed part's pads fall on mask openings, row BRD-34),
so CAD = gerber - BOARDS[b]["centre"]. Mask gerbers are negative (drawn = opening). The print gerbers end with a clear
layer (KiCad subtracts the mask openings from the print); dark and clear layers are applied in order.
"""
import json
import os
import re
import sys
from math import atan2, cos, pi, radians, sin

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
PCB = os.path.normpath(os.path.join(HERE, "..", "..", "pcb"))
FOR_CAD = os.path.join(PCB, "for_cad")

LAYERS = {   # board -> {key: gerber file}
    "E1": dict(dir="head_board", stem="P1_M-E01_head-board"),
    "E2": dict(dir="fan_board", stem="P1_M-E02_fan-board"),
}
FILES = {"mask_top": "F_Mask.gts", "mask_bot": "B_Mask.gbs", "silk_top": "F_Silkscreen.gto", "silk_bot": "B_Silkscreen.gbo"}


def artwork_path(board):
    return os.path.join(FOR_CAD, LAYERS[board]["stem"] + "_r4_artwork.json")


# ------------------------------------------------------------------ a small gerber reader (RS-274X as KiCad 9 writes it)
def _macro_eval(expr, args):
    e = expr.strip()
    e = re.sub(r"\$(\d+)", lambda m: repr(args[int(m.group(1)) - 1] if int(m.group(1)) <= len(args) else 0.0), e)
    e = e.replace("x", "*").replace("X", "*")
    if not re.fullmatch(r"[0-9.+\-*/() eE]*", e):
        raise ValueError("macro expression " + expr)
    return float(eval(e, {"__builtins__": {}}, {}))  # noqa: S307 (digits and operators only, checked above)


def _rot(pts, deg):
    c, s = cos(radians(deg)), sin(radians(deg))
    return [(x * c - y * s, x * s + y * c) for x, y in pts]


def _macro_shape(body, args, res):
    """Shape of an aperture macro instance (primitives 1 circle, 4 outline, 20 vector line, 21 centre line; 0 comment)."""
    from shapely.affinity import rotate
    from shapely.geometry import LineString, Point, Polygon, box
    from shapely.ops import unary_union
    dark, clear = [], []
    for prim in body:
        prim = prim.strip()
        if not prim or prim.startswith("0"):
            continue
        f = [_macro_eval(v, args) for v in prim.split(",")]
        code, expo = int(f[0]), f[1]
        if code == 1:
            g = Point(f[3], f[4]).buffer(f[2] / 2, res)
            if len(f) > 5 and f[5]:
                g = rotate(g, f[5], origin=(0, 0))
        elif code == 4:
            n = int(f[2])
            pts = [(f[3 + 2 * i], f[4 + 2 * i]) for i in range(n + 1)]
            g = Polygon(_rot(pts, f[3 + 2 * (n + 1)]))
        elif code == 20:
            w, x0, y0, x1, y1, a = f[2:8]
            g = rotate(LineString([(x0, y0), (x1, y1)]).buffer(w / 2, cap_style="flat"), a, origin=(0, 0))
        elif code == 21:
            w, h, x, y, a = f[2:7]
            g = rotate(box(x - w / 2, y - h / 2, x + w / 2, y + h / 2), a, origin=(0, 0))
        else:
            raise ValueError("macro primitive %d" % code)
        (dark if expo else clear).append(g)
    g = unary_union(dark)
    return g.difference(unary_union(clear)) if clear else g


def read_gerber(path, res=4):
    """The gerber's image as a shapely geometry (dark minus clear, in order). res = quarter-circle segments."""
    from shapely.affinity import rotate, translate
    from shapely.geometry import LineString, Point, Polygon, box
    from shapely.ops import unary_union
    txt = open(path).read()
    macros, aps = {}, {}
    for m in re.finditer(r"%AM([A-Za-z0-9_]+)\*(.*?)%", txt, re.S):
        macros[m.group(1)] = [p for p in m.group(2).replace("\n", "").split("*")]
    scale = 1e-6     # %FSLAX46Y46*%: 6 decimals, mm (checked below)
    assert "%FSLAX46Y46*%" in txt and "%MOMM*%" in txt, path
    for m in re.finditer(r"%ADD(\d+)([A-Za-z0-9_]+),?([^*]*)\*%", txt):
        num, kind, a = int(m.group(1)), m.group(2), [float(v) for v in m.group(3).split("X") if v.strip()]
        if kind == "C":
            g = Point(0, 0).buffer(a[0] / 2, res) if a[0] > 0 else None
            aps[num] = ("C", a[0], g)
        elif kind == "R":
            aps[num] = ("R", 0, box(-a[0] / 2, -a[1] / 2, a[0] / 2, a[1] / 2))
        elif kind == "O":
            w, h = a[0], a[1]
            r = min(w, h) / 2
            ln = LineString([(-(w / 2 - r), 0), (w / 2 - r, 0)]) if w >= h else LineString([(0, -(h / 2 - r)), (0, h / 2 - r)])
            aps[num] = ("O", 0, ln.buffer(r, res))
        elif kind in macros:
            aps[num] = ("M", 0, _macro_shape(macros[kind], a[:-1] if len(a) > 1 and kind.startswith("FreePoly") else a, res)
                        if not kind.startswith("FreePoly") else rotate(_macro_shape(macros[kind], [0.0], res), a[0] if a else 0.0, origin=(0, 0)))
        else:
            raise ValueError("aperture %s in %s" % (kind, path))
    # body: statements between '*', skipping the % blocks
    body = re.sub(r"%.*?%", "", txt, flags=re.S)
    layers = []                    # list of (dark?, [geoms])
    cur = []
    dark = True
    for m in re.finditer(r"%LP([DC])\*%", txt):
        pass
    # walk the file in order, tracking polarity changes by position
    tokens = re.split(r"(%LP[DC]\*%)", txt)
    x = y = 0.0
    ap, interp, region, rpts = None, "G01", False, []
    rpolys = []
    for tok in tokens:
        if tok.startswith("%LP"):
            if cur:
                layers.append((dark, cur))
            cur, dark = [], tok[3] == "D"
            continue
        tok = re.sub(r"%.*?%", "", tok, flags=re.S)
        for st in tok.replace("\n", "").split("*"):
            st = st.strip()
            if not st or st.startswith("G04") or st.startswith("M02"):
                continue
            for g in re.findall(r"G0?([123])(?!\d)", st):
                interp = "G0" + g
            if st.startswith("G36"):
                region, rpts, rpolys = True, [], []
                continue
            if st.startswith("G37"):
                if len(rpts) > 2:
                    rpolys.append(rpts)
                for pp in rpolys:
                    if len(pp) > 2:
                        poly = Polygon(pp).buffer(0)
                        if not poly.is_empty:
                            cur.append(poly)
                region, rpts = False, []
                continue
            md = re.fullmatch(r"(?:G54)?D(\d+)", st)
            if md and int(md.group(1)) >= 10:
                ap = aps[int(md.group(1))]
                continue
            mc = re.fullmatch(r"(?:G0?[123])?(?:X(-?\d+))?(?:Y(-?\d+))?(?:I(-?\d+))?(?:J(-?\d+))?D0?([123])", st)
            if not mc:
                continue
            nx = int(mc.group(1)) * scale if mc.group(1) is not None else x
            ny = int(mc.group(2)) * scale if mc.group(2) is not None else y
            i = int(mc.group(3)) * scale if mc.group(3) is not None else 0.0
            j = int(mc.group(4)) * scale if mc.group(4) is not None else 0.0
            d = int(mc.group(5))
            if d == 1:
                if interp == "G01":
                    path_pts = [(x, y), (nx, ny)]
                else:      # G75 multi-quadrant arc, centre = start + (I, J)
                    cx, cy = x + i, y + j
                    a0, a1 = atan2(y - cy, x - cx), atan2(ny - cy, nx - cx)
                    r = ((x - cx) ** 2 + (y - cy) ** 2) ** 0.5
                    if interp == "G02":            # clockwise
                        while a1 >= a0 - 1e-12:
                            a1 -= 2 * pi
                    else:
                        while a1 <= a0 + 1e-12:
                            a1 += 2 * pi
                    n = max(4, int(abs(a1 - a0) / (pi / 16)) + 1)
                    path_pts = [(cx + r * cos(a0 + (a1 - a0) * k / n), cy + r * sin(a0 + (a1 - a0) * k / n)) for k in range(n + 1)]
                if region:
                    if not rpts:
                        rpts = [(x, y)]
                    rpts += path_pts[1:]
                elif ap is not None and ap[0] == "C" and ap[1] > 0:
                    cur.append(LineString(path_pts).buffer(ap[1] / 2, res) if (path_pts[0] != path_pts[-1] or len(path_pts) > 2) else Point(path_pts[0]).buffer(ap[1] / 2, res))
                elif ap is not None and ap[2] is not None:      # a stroke with a non-round aperture: sweep its hull (rare)
                    from shapely.geometry import MultiPoint
                    cur.append(unary_union([translate(ap[2], px, py) for px, py in path_pts]).convex_hull)
            elif d == 2:
                if region and len(rpts) > 2:
                    rpolys.append(rpts)
                rpts = []
            elif d == 3 and ap is not None and ap[2] is not None:
                cur.append(translate(ap[2], nx, ny))
            x, y = nx, ny
    if cur:
        layers.append((dark, cur))
    img = None
    for dk, geoms in layers:
        u = unary_union(geoms)
        img = u if img is None else (img.union(u) if dk else img.difference(u))
    return img


def _polys(g):
    if g is None or g.is_empty:
        return []
    return [g] if g.geom_type == "Polygon" else [p for p in getattr(g, "geoms", []) if p.geom_type == "Polygon"]


KICAD = {"E1": ("head_board", "P1_M-E01_head-board.kicad_pcb"), "E2": ("fan_board", "P1_M-E02_fan-board.kicad_pcb")}


def kicad_footprints(board):
    """Every footprint of the released KiCad board file: {ref: dict(fp, x, y, rot, layer, pads=[(num, cad_x, cad_y, layers)])}.
    Pad centres in the CAD frame: KiCad (x, y) -> (x - 50, 50 - y) (checked: pin 1 of E1-J5 at 10.44, -31.42 and of E2-J4 at
    0.67, -11.20 as in the outline notes; every placed part's CPL centre equals its KiCad origin so moved)."""
    d, fn = KICAD[board]
    t = open(os.path.join(PCB, d, fn)).read()
    out = {}
    starts = [m.start() for m in re.finditer(r'\n\t\(footprint "', t)] + [len(t)]
    for j, k in zip(starts[:-1], starts[1:]):
        blk = t[j:k]
        fp = re.match(r'\n\t\(footprint "([^"]+)"', blk).group(1)
        ref = re.search(r'\(property "Reference" "([^"]+)"', blk)
        at = re.search(r'\n\t\t\(at ([-\d.]+) ([-\d.]+)(?: ([-\d.]+))?\)', blk)
        layer = re.search(r'\(layer "([^"]+)"\)', blk).group(1)
        fx, fy, rot = float(at.group(1)), float(at.group(2)), float(at.group(3) or 0)
        th = radians(rot)
        pads = []
        for m in re.finditer(r'\(pad "([^"]*)" \w+ \w+\s*\(at ([-\d.]+) ([-\d.]+)[^)]*\)\s*\(size [^)]*\)[\s\S]*?\(layers ([^)]*)\)', blk):
            px, py = float(m.group(2)), float(m.group(3))
            wx = fx + px * cos(th) + py * sin(th)
            wy = fy - px * sin(th) + py * cos(th)
            pads.append((m.group(1), wx - 50.0, 50.0 - wy, m.group(4)))
        if ref:
            out[ref.group(1)] = dict(fp=fp, x=fx - 50.0, y=50.0 - fy, rot=rot, layer=layer, pads=pads)
    return out


def _pad_shape(p):
    """A mask opening drawn with as few edges as its look allows: a near-rectangle becomes its rectangle (4 edges)."""
    r = p.minimum_rotated_rectangle
    return r if p.area >= 0.85 * r.area else p


def make_artwork(board, simplify=0.01, verbose=True):
    """Read the four gerbers of one board, move them to the CAD frame, clip the print to the board and off the openings,
    write the JSON. Returns the dict."""
    from shapely.affinity import translate
    import board_models as BM
    L = LAYERS[board]
    cx, cy = BM.BOARDS[board]["centre"]
    out = dict(board=board, frame="CAD (lid) frame, mm, board centre at 0, 0; gerber minus %s" % ((cx, cy),), source={}, layers={})
    imgs = {}
    for key, suf in FILES.items():
        f = os.path.join(PCB, L["dir"], "fab", "gerbers", "%s-%s" % (L["stem"], suf))
        imgs[key] = translate(read_gerber(f), -cx, -cy)
        out["source"][key] = os.path.relpath(f, PCB)
    # which openings are covered by a placed part: an opening that holds a pad centre of a PLACED footprint (placement
    # file) is under that part's body (or at its toes) and is not drawn; every other opening shows bare gold on the real
    # board: pads of unplaced footprints, test points, mounting-hole pads, fiducials, the fan board's ring.
    from shapely.geometry import Point
    cpl, _ = BM.read_csv(board)
    fps = kicad_footprints(board)
    out["placed"], out["kicad_footprints"] = len(cpl), len(fps)
    stats = {}
    for face in ("top", "bot"):
        mask = imgs["mask_" + face].buffer(0)
        silk = imgs["silk_" + face].buffer(0).difference(mask)
        side = "F." if face == "top" else "B."
        pads = [(ref, x, y) for ref, f in fps.items() for n, x, y, lay in f["pads"] if (side + "Mask") in lay or "*.Mask" in lay]
        polys = _polys(mask)
        hit = [0] * len(polys)
        placed_hit = [False] * len(polys)
        for ref, x, y in pads:
            pt = Point(x, y)
            for k, pg in enumerate(polys):
                if pg.contains(pt):
                    hit[k] += 1
                    placed_hit[k] = placed_hit[k] or ref in cpl
                    break
        n_pads_in = sum(hit)
        visible = [_pad_shape(pg) for k, pg in enumerate(polys) if not placed_hit[k]]
        if board == "E2":     # the bare ring (underside) and the 3 hole pads (both faces) are drawn analytically by
            # boards.fan_board_gold(); their openings are left out here so that no two gold tools overlap (one boolean)
            from params import P
            from lib import polar_xy
            hd, hr, ha = P["fb"]["holes"]
            centres = [Point(*polar_xy(hr, a)) for a in ha]
            visible = [pg for pg in visible if min(pg.centroid.distance(c) for c in centres) > 1.0
                       and not (face == "bot" and pg.centroid.distance(Point(0, 0)) < 14.6)]
        stats[face] = dict(openings=len(polys), kicad_pads=len(pads), pads_on_an_opening=n_pads_in, openings_drawn=len(visible))
        from shapely.ops import unary_union
        vis = unary_union(visible) if visible else None
        for key, g in (("gold_" + face, vis), ("print_" + face, silk)):
            if g is None:
                out["layers"][key] = []
                continue
            g = g.simplify(simplify, preserve_topology=True)
            polys = [p for p in _polys(g) if p.area > 1e-4]
            out["layers"][key] = [dict(outer=[list(map(lambda v: round(v, 4), c)) for c in p.exterior.coords[:-1]],
                                       holes=[[list(map(lambda v: round(v, 4), c)) for c in h.coords[:-1]] for h in p.interiors])
                                  for p in polys]
            if verbose:
                nv = sum(len(p.exterior.coords) + sum(len(h.coords) for h in p.interiors) for p in polys)
                print("  %s %-10s %4d polygons, %6d vertices, %7.2f mm2" % (board, key, len(polys), nv, sum(p.area for p in polys)))
    out["stats"] = stats
    if verbose:
        print("  %s openings and pads: %s" % (board, stats))
    json.dump(out, open(artwork_path(board), "w"))
    return out


def load_artwork(board):
    p = artwork_path(board)
    return json.load(open(p)) if os.path.exists(p) else None


if __name__ == "__main__":
    for b in ("E1", "E2"):
        make_artwork(b)
        print(b, "->", os.path.relpath(artwork_path(b), PCB), "%.0f kB" % (os.path.getsize(artwork_path(b)) / 1e3))
