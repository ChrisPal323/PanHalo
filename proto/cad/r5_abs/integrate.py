"""The whole ABS lid put together: every printed part from out/brep, the bought parts moved to where the ABS version has them, and the finished board 20.

    python3 integrate.py build           writes out/assembly: bNN.brep, parts.pkl, one STEP per sub-assembly
    python3 integrate.py clash           every pair of pieces at home, on the exact shapes
    python3 integrate.py move [name ...] the movements of use with the whole lid in place, on fine meshes
parts.pkl: list of (number, name, colour, material, density g/cm3, group) in the order of the brep files, as cad/r5/model.py writes it.
Printed parts carry the number A1 to A18 (the dome is A1 + A17, the pan rim A2 + A18: two quarters of each), bought parts the number they have in the real model.
"""
import json
import os
import pickle
import sys
from collections import OrderedDict
from multiprocessing import Pool

import numpy as np

from common import *  # noqa: F401,F403
import pkg_cap as C
import pkg_lid as K
import pkg_unit as U

ASM = os.path.join(OUT, "assembly")
BREP = os.path.join(OUT, "brep")
BOARD_STEP = os.path.join(HERE, "..", "..", "pcb", "r5_board", "fab", "P1_R5_board20.step")
RED = (0.70, 0.30, 0.26, 1)
SUB = OrderedDict([("dome", ("A1", "A17", "F1")), ("rim_and_ring", ("A2", "A18", "A3")), ("cap", ("A4", "A5")), ("basket", ("A7", "A8")), ("filter", ("A6", "8", "9"))])


def sound(s):
    """a shape read from a brep file can lose the check mark of one flat face (A5 did): mended, volume compared"""
    if s.isValid():
        return s
    f = s.fix()
    assert f.isValid() and abs(f.Volume() - s.Volume()) < 1e-3 * abs(s.Volume()), "a part in out/brep is not a sound solid"
    return f


# ---------------------------------------------------------------- pieces
def printed():
    rows = OrderedDict()
    for p in ("lid", "cap", "unit"):
        for r in json.load(open(os.path.join(OUT, p + ".json"))):
            rows[r["no"]] = r
    out = []
    grp = {"A1": "Lid", "A2": "Lid", "A3": "Lid", "A17": "Lid", "A18": "Lid", "A4": "Lid", "A5": "Lid", "A6": "Filter", "A7": "Filter", "A8": "Filter", "A13": "Turning", "A16": "Turning"}
    for no in sorted(rows, key=lambda s: int(s[1:])):
        r = rows[no]
        s = sound(cq.Shape.importBrep(os.path.join(BREP, r["stl"][:-4] + ".brep")))
        rho = round(min(1.04, r["grams"] / r["cm3"]), 3)                            # as sliced: shells and infill, so that weights come out right
        q = s.Solids()
        assert len(q) == r["qty"], no
        for i, b in enumerate(q):
            nm = r["name"].replace("-", " ").capitalize().replace("Usb", "USB") + (" %d" % (i + 1) if len(q) > 1 else "")
            out.append((no, nm, b, tuple(r["colour"]), "ABS, printed", rho, grp.get(no, "Fan unit")))
    return out


def finished_board():
    """(plate, {colour: [solids]}) of pcb/r5_board in the lid's frame"""
    import cadquery.occ_impl.importers.assembly as I
    n, add0 = [0], cq.Assembly.add

    def add1(self, *a, **k):                                                        # the file uses some names twice
        n[0] += 1
        if k.get("name"):
            k["name"] = "%s~%d" % (k["name"], n[0])
        return add0(self, *a, **k)
    cq.Assembly.add = add1
    try:
        A = cq.Assembly()
        I.importStep(A, BOARD_STEP)
    finally:
        cq.Assembly.add = add0
    J = json.load(open(os.path.join(os.path.dirname(BOARD_STEP), "..", "placement.json")))
    ox, oy = J["board"]["step_origin_in_model_frame"]
    cols, best = OrderedDict(), None
    for s, name, loc, col in A:
        s = s.moved(loc)
        c = tuple(round(x, 2) for x in col.toTuple()) if col else (0.6, 0.6, 0.6, 1.0)
        for q in s.Solids():
            b = q.BoundingBox()
            if b.xlen > 60 and b.ylen > 60:
                best = b
                continue
            cols.setdefault(c[:3] + (1.0,), []).append(q)
    lows = sorted(round(q.BoundingBox().zmin, 3) for ss in cols.values() for q in ss)
    top = max(set(lows), key=lows.count)                                            # KiCad's plate is 0.91 thick, its parts stand where the real 1.0 board has its top
    assert 0 <= top - best.zmax < 0.1, "board STEP: parts do not stand on the plate"
    for c in cols:
        cols[c] = [q.translate(V(ox, oy + U.Y_BD, U.Z_BD1 - top)) for q in cols[c]]
    import check_unit
    pcb = check_unit.board20()[0]
    return pcb, cols


def csk_screw(d, l, x, y, z_face, up):
    """M3 countersunk, drawn with the core of its thread (2.6) and seated as a head of dia 5.6 really sits in the countersink; l = whole length"""
    s = 1 if up else -1
    z_face += s * (U.CSK - 5.6) / 2
    k = (5.6 - d) / 2
    b = cq.Solid.makeCone(2.8, d / 2, k, V(x, y, z_face), V(0, 0, s)).fuse(cq.Solid.makeCylinder(1.3, l, V(x, y, z_face), V(0, 0, s)))
    hx = cq.Workplane("XY").polygon(6, 2.3).extrude(1.2).val().translate(V(x, y, z_face if up else z_face - 1.2))
    return b.cut(hx)


def motor_wires():
    L = []
    for i in range(3):
        o = (i - 1) * 1.5
        f = lambda r, z: (*[p + q for p, q in zip(polar_xy(r, A_WIRE), polar_xy(o * (2.2 / 1.5 if r > 20 else 1), A_WIRE - 90))], z)       # noqa: E731,B023
        L.append(R5.poly_wire([(o, 10.1, 27.4), (o, 12.0, 27.4), (o, 12.0, 30.0), f(12.6, 36.0), f(12.6, 40.2), f(13.6, 40.95), f(16, 40.95), f(38.6, 40.95), f(39.8, 42.6), f(42.3, 47.4), f(42.3, 50.8), f(39.6, 50.8)], 1.35))
    return compound(L)


def bought():
    P = pickle.load(open(os.path.join(REAL, "parts.pkl"), "rb"))
    real = {p[1]: (p, cq.Shape.importBrep(os.path.join(REAL, "b%02d.brep" % i))) for i, p in enumerate(P)}

    def keep(name, dz=0.0, shape=None, as_=None):
        p, s = real[name]
        s = shape if shape is not None else s.translate(V(0, 0, dz)) if dz else s
        return (str(p[0]), as_ or p[1], s, p[2], p[3], p[4], p[5])
    cap = {n.split()[0]: s for n, s in C.bought()}
    out = []
    pk = sorted(cap["8"].Solids(), key=lambda s: s.Center().x)
    for i, side in enumerate((pk[:len(pk) // 2], pk[len(pk) // 2:])):
        out.append(keep("Pleated carbon filter", shape=compound(side), as_="Pleated filter, half %d" % (i + 1)))
    out.append(keep("Filter seal tube", shape=cap["9"]))
    x = keep("Tube-end seal", shape=cap["10"])
    out.append(x[:6] + ("Fan unit",))                                               # sits in the fan unit's tube here
    for n in ("Motor base", "Motor windings", "Motor bell", "Motor shaft", "Motor screws M2 x 5", "Wheel screws M2 x 4"):
        out.append(keep(n))
    out.append(keep("Body screws 3 x 14", shape=compound([csk_screw(3.0, 20.0, *polar_xy(R_FEET, a), U.Z_CSK, True) for a in A_BOSS]), as_="Body screws M3 x 20 countersunk"))
    out.append(keep("Body screws 3 x 14", shape=compound([csk_screw(3.0, 10.0, *polar_xy(U.R_NECK_S, a), U.Z_FL, False) for a in U.A_NECK]), as_="Neck screws M3 x 10 countersunk"))
    out += battery(keep)
    pcb, cols = finished_board()
    out.append(keep("Circuit board", shape=pcb))
    for i, (c, ss) in enumerate(cols.items()):
        out.append(("20", "Board parts %d" % (i + 1), compound(ss), c, "Electronic component", 3.0, "Fan unit"))
    out.append(keep("Motor wires", shape=motor_wires()))
    out.append(keep("Motor wires", shape=cell_wires(), as_="Cell wires"))
    out.append(("F1", "Ten pins of 1.75 filament, 12 long", K.pins(), (0.80, 0.84, 0.86, 1), "ABS filament", 1.04, "Lid"))
    k = [i for i, q in enumerate(out) if q[1] == "Motor windings"][0]               # the real model's windings overlap its motor base a little
    b = [q[2] for q in out if q[1] == "Motor base"][0]
    out[k] = out[k][:2] + (out[k][2].cut(b),) + out[k][3:]
    return out


CELL = (53.0, 34.8, 5.8)                    # largest size of one of the two cells, its protection strip included
Z_CELL = U.Z_FL + 1.0                       # they lie on 1.0 of foam
STRIP = (4.0, 32.0, 2.0)                    # protection strip at the wire end (to the right), inside the 53.0, half way up: drawn, not measured
PAD = (10.0, 8.0)                           # heat pad under the board's two cell sensors: 1.5 thick, squeezed to what is left over the cells (1.0)


def cell_blocks():
    """the whole room the two cells may take, strips included"""
    x, y, h = CELL
    return compound([box(-x / 2, x / 2, a, a + y, Z_CELL, Z_CELL + h) for a in (-y, 0.0)])


def battery(keep):
    """two cells side by side on a foam pad, their protection strips, the heat pad up to the board"""
    x1, zm = CELL[0] / 2, Z_CELL + CELL[2] / 2
    strips = compound([box(x1 - STRIP[0], x1, c - STRIP[1] / 2, c + STRIP[1] / 2, zm - STRIP[2] / 2, zm + STRIP[2] / 2) for c in (-CELL[1] / 2, CELL[1] / 2)])
    cells = [cq.Workplane(obj=box(-x1, x1 - STRIP[0], c, c + CELL[1], Z_CELL, Z_CELL + CELL[2])).edges("|X").fillet(0.8).val() for c in (-CELL[1], 0.0)]      # rounded as pouches are; clash() also tries the full blocks
    J = {p["ref"]: p for p in json.load(open(os.path.join(os.path.dirname(BOARD_STEP), "..", "placement.json")))["parts"]}
    x, y = [(J["RT1"][k] + J["RT2"][k]) / 2 for k in "xy"]
    y += U.Y_BD - 1.3                                                               # over the middle of the copper patch round the sensors (y -19.8 to -12.0), as in the real model
    foam = box(-28.0, 28.0, -34.5, 34.5, U.Z_FL, Z_CELL).cut(rot(box(10.0, 45.0, -3.0, 3.0, 40, 43), A_WIRE))      # open over the motor wires: they stand 0.4 out of their trench
    heat = box(x - PAD[0] / 2, x + PAD[0] / 2, y - PAD[1] / 2, y + PAD[1] / 2, Z_CELL + CELL[2], U.Z_BD0)
    return [keep("Battery cells", shape=compound(cells)), keep("Battery protection strip", shape=strips, as_="Battery protection strips"),
            keep("Foil-faced foam pad", shape=foam, as_="Foam pad under the cells"),
            ("19", "Heat pad under the board's cell sensors", heat, (0.55, 0.70, 0.80, 1), "Thermal pad, silicone", 2.5, "Fan unit")]


def cell_wires():
    """four wires, two from each strip, one above the other round the relieved back right corner of the bowl to the board's holes (pcb/r5_board/placement.json, BT1):
    MID takes one wire of each cell (the two lowest), then minus, plus on top; up to the board's underside"""
    x1, zm, L = CELL[0] / 2, Z_CELL + CELL[2] / 2, []
    for (x, y), z, ys, up in (((-6.8, 36.4), 42.92, -20.0, -1), ((-6.8, 36.4), 44.34, 10.0, -1), ((5.9, 36.4), 45.76, 18.0, 1), ((11.0, 36.2), 47.18, -12.0, 1)):
        y, zs = y + U.Y_BD, zm + up * 0.71
        L.append(R5.poly_wire([(x1 + .001, ys, zs), (27.4, ys, zs), (27.4, ys + 5.0, z), (27.4, 30.0, z), (27.9, 33.6, z), (27.05, 35.5, z), (25.0, 36.3, z), (22.5, 36.0, z), (x, y, z), (x, y, U.Z_BD0)], 1.4))
    return compound([L[0].fuse(L[1]), L[2], L[3]])


def sub_of(no, grp):
    for k, v in SUB.items():
        if no in v:
            return k
    return "fan" if grp == "Turning" else "fan_unit"


def build():
    import export
    items = printed() + bought()
    os.makedirs(ASM, exist_ok=True)
    for f in os.listdir(ASM):
        if f.endswith((".brep", ".step", ".pkl")):
            os.remove(os.path.join(ASM, f))
    G = {}
    for i, (no, name, s, col, mat, rho, grp) in enumerate(items):
        s.exportBrep(os.path.join(ASM, "b%02d.brep" % i))
        A = G.setdefault(sub_of(no, grp), cq.Assembly(name=sub_of(no, grp)))
        A.add(s, name="%s %s" % (no, name), color=cq.Color(*col))
    pickle.dump([(no, name, col, mat, rho, grp) for no, name, s, col, mat, rho, grp in items], open(os.path.join(ASM, "parts.pkl"), "wb"))
    m = 0.0
    for i, (no, name, s, col, mat, rho, grp) in enumerate(items):
        g = s.Volume() * rho / 1000
        m += g
        print("%02d  %-4s %-36s %-9s %7.1f g" % (i, no, name, grp, g))
    print("all together %.0f g" % m)
    for k, A in G.items():
        f = os.path.join(ASM, k + ".step")
        export.write_assembly_step(A, f)
        print("%-13s %2d pieces %6d kB" % (k, len(A.children), os.path.getsize(f) // 1000))
    return 0


def load():
    P = pickle.load(open(os.path.join(ASM, "parts.pkl"), "rb"))
    return [(p, sound(cq.Shape.importBrep(os.path.join(ASM, "b%02d.brep" % i)))) for i, p in enumerate(P)]


# ---------------------------------------------------------------- clash on the exact shapes
THREAD = [("Motor screws", "Motor base"), ("Wheel screws", "Motor bell")]           # screw in its own thread
LOAD = {}


def boxes_meet(a, b, g=0.0):
    p, q = a.BoundingBox(), b.BoundingBox()
    return p.xmin < q.xmax + g and q.xmin < p.xmax + g and p.ymin < q.ymax + g and q.ymin < p.ymax + g and p.zmin < q.zmax + g and q.zmin < p.zmax + g


def pair(ij):
    I = LOAD["items"]
    (a, sa), (b, sb) = I[ij[0]], I[ij[1]]
    v, err = 0.0, ""
    for x in sa.Solids():
        for y in sb.Solids():
            if boxes_meet(x, y):
                try:
                    r = x.intersect(y)
                    v += r.Volume()
                except Exception as e:                                              # noqa: BLE001
                    err = str(e)[:80]
    return ij, v, err


def clash():
    I = load()
    for k, (p, s) in enumerate(I):                                                  # 2,700 holes take minutes each time: a full disc says more
        if p[0] == "A7":
            I[k] = (p, C.screen_plain())
    LOAD["items"] = I
    todo = [(i, j) for i in range(len(I)) for j in range(i + 1, len(I)) if boxes_meet(I[i][1], I[j][1]) and not (I[i][0][0] == I[j][0][0] == "20")]
    n = len(I)
    print("%d pieces, %d pairs, %d of them near each other" % (n, n * (n - 1) // 2, len(todo)), flush=True)
    todo.sort(key=lambda t: -(len(I[t[0]][1].Faces()) + len(I[t[1]][1].Faces())))
    bad = 0
    with Pool(2) as pool:
        for (i, j), v, err in pool.imap_unordered(pair, todo, chunksize=1):
            a, b = I[i][0], I[j][0]
            th = any({True} == {(x in a[1] and y in b[1]) or (y in a[1] and x in b[1])} for x, y in THREAD)
            if v > 0.02 or err:
                bad += not th
                print("%s %s %s / %s %s: %.3f mm3 %s" % ("thread" if th else "CLASH ", a[0], a[1], b[0], b[1], v, err), flush=True)
    env = cell_blocks()                                                             # the cells' full size: the drawn strips are thinner
    v, k = max((sum(x.intersect(y).Volume() for x in env.Solids() for y in s.Solids() if boxes_meet(x, y)), "%s %s" % p[:2]) for p, s in I if p[0] != "18" and boxes_meet(env, s))
    bad += v > 0.02
    print("%s two full blocks of 53.0 x 34.8 x 5.8, strips included: largest overlap with any other piece %.3f mm3 (%s)" % ("CLASH " if v > .02 else "ok    ", v, k), flush=True)
    print("pairs that overlap (threads left out): %d" % bad)
    return 1 if bad else 0


# ---------------------------------------------------------------- movements, on closed meshes (0.01 fine)
def weld(q, tol, ang, r=1e-3):
    """triangles of a solid with the points of neighbouring faces joined"""
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    from scipy.spatial import cKDTree
    v, t = q.tessellate(tol, ang)
    v, t = np.array([(p.x, p.y, p.z) for p in v]), np.array(t)
    k = cKDTree(v).query_pairs(r, output_type="ndarray")
    n, lab = connected_components(coo_matrix((np.ones(len(k)), (k[:, 0], k[:, 1])), shape=(len(v),) * 2), directed=False)
    w = np.zeros((n, 3))
    w[lab] = v
    t = lab[t]
    return w, t[(t[:, 0] != t[:, 1]) & (t[:, 1] != t[:, 2]) & (t[:, 2] != t[:, 0])]


def mesh(s, tol=0.01, ang=0.06, hull=False):
    """closed meshes of the solids of s; hull=True: a solid that does not close (small bought parts) is replaced by its convex hull"""
    import manifold3d as M
    out = []
    for q in s.Solids():
        f = None
        for to, an, r in ((tol, ang, 1e-3), (tol / 2, ang / 2, 1e-3), (tol, ang, 4e-3), (tol * 2, ang * 1.7, 1e-3)):
            w, t = weld(q, to, an, r)
            try:
                f = M.Manifold(M.Mesh64(w, t.astype(np.uint64)))
                if f.status() == M.Error.NoError and abs(f.volume() - q.Volume()) < 0.02 * abs(q.Volume()) + 0.05:
                    break
            except Exception:                                                       # noqa: BLE001  not closed: try the next fineness
                pass
            f = None
        if f is None and hull:
            f = M.Manifold.hull_points(w)
        if f is None:
            raise RuntimeError("a solid of %.1f mm3 gives no closed mesh" % q.Volume())
        out.append(f)
    return out


class Lid:
    def __init__(self):
        self.p = load()
        self.m = {}

    def ids(self, *keys):
        """pieces by number ("A4"), group ("Turning") or start of the name"""
        return [i for i, (p, s) in enumerate(self.p) if any(p[0] == k or p[5] == k or p[1].startswith(k) for k in keys)]

    def mesh(self, i):
        if i not in self.m:
            s = C.screen_plain() if self.p[i][0][0] == "A7" else self.p[i][1]
            try:
                self.m[i] = mesh(s, hull=self.p[i][0][0] == "20")
            except RuntimeError as e:
                raise RuntimeError("%s %s: %s" % (self.p[i][0][0], self.p[i][0][1], e)) from None
        return self.m[i]


def T(m, z=0.0, a=0.0, x=0.0, y=0.0):
    if a:
        m = m.rotate((0, 0, a))
    return m.translate((x, y, z)) if (x or y or z) else m


def near(a, b):
    p, q = a.bounding_box(), b.bounding_box()
    return all(p[k] < q[k + 3] and q[k] < p[k + 3] for k in range(3))


BAD = []


def sweep(L, title, moving, fixed, steps, lim=0.15, soft=(), show=False, swap=None, expect=None):
    """steps: list of dict(z, a, x, y); the largest common volume of any moving with any fixed piece"""
    worst, rows = (0.0, "", ""), []
    fm = [(i, m) for i in fixed for m in (swap or {}).get(i, None) or L.mesh(i)]
    mm = [(i, m) for i in moving for m in (swap or {}).get(i, None) or L.mesh(i)]
    for st in steps:
        tot = 0.0
        for i, m in mm:
            q = T(m, **st)
            for j, f in fm:
                if (i, j) in soft or (j, i) in soft or not near(q, f):
                    continue
                v = (q ^ f).volume()
                tot += v
                if v > worst[0]:
                    worst = (v, "%s %s / %s %s" % (L.p[i][0][0], L.p[i][0][1], L.p[j][0][0], L.p[j][0][1]), st)
        rows.append(tot)
    ok = worst[0] <= lim if expect is None else expect(rows)
    if not ok:
        BAD.append(title)
    print("%s %s: %d steps, largest overlap %.3f mm3 %s" % ("ok   " if ok else "FAIL ", title, len(steps), worst[0], "(%s at %s)" % worst[1:] if worst[0] > lim / 3 else ""), flush=True)
    if show:
        print("       by step:", " ".join("%.2f" % r for r in rows), flush=True)
    return rows


def pressed_chimney():
    """the chimney with both teeth pressed in 1.6 by two fingers"""
    return [q for s in C.chimney(1.6).Solids() for q in mesh(s)]


def move(which=()):
    L = Lid()
    every = list(range(len(L.p)))
    rest = lambda *mv: [i for i in every if i not in set(sum(mv, []))]              # noqa: E731
    R = lambda **k: [dict(zip(k, v)) for v in zip(*k.values())]                     # noqa: E731
    n = lambda *a: list(np.round(np.arange(*a), 3))                                 # noqa: E731
    bk, fl = L.ids("A7", "A8"), L.ids("A6", "8")
    seal = L.ids("9")
    s_soft = [(i, j) for i in seal for j in every]
    unit = [i for i in L.ids("Fan unit", "Turning", "A3")]
    touch = [(i, j) for i in L.ids("A4") for j in L.ids("A1", "A17")]                       # the ribs lie on the glass: judged on the exact shapes, not on meshes
    cap = L.ids("A4", "A5")
    chim = L.ids("A5")[0]
    dome, rim = L.ids("A1", "A17"), L.ids("A2", "A18")
    assert len(dome) == 4 and len(rim) == 4, "four dome quarters and four rim quarters"
    on = lambda k: not which or k in which                                          # noqa: E731
    if on("basket"):
        up = 1.4
        sweep(L, "basket pushed up %.1f (filter and screen ride on it)" % up, bk + fl, rest(bk, fl, seal), R(z=[0.0, .35, .7, 1.05, up]), soft=s_soft)
        sweep(L, "basket turned off by 15 degrees while pushed up", bk, rest(bk, seal, fl), R(a=n(0, -15.1, -1), z=[up] * 16))
        lifted = {i: [T(m, z=up) for m in L.mesh(i)] for i in fl}
        sweep(L, "... past the filter that it carries", bk, fl, R(a=n(0, -15.1, -3), z=[up] * 6), swap=lifted)
        sweep(L, "basket lowered 60", bk, rest(bk, seal, fl), R(z=[up, 1, .5, 0, -.5, -1, -2, -3, -4, -5, -6, -8, -10, -15, -20, -30, -45, -60], a=[-15.0] * 18))
        sweep(L, "without pushing up it does not turn (3 degrees)", bk, rest(bk, seal, fl), R(a=[0.0, -1, -2, -3]), show=True, expect=lambda r: r[0] < .15 and r[-1] > 1)
    if on("filter"):
        sweep(L, "filter down 60 once the basket is off", fl, rest(fl, seal, bk), R(z=[1.4, .7, 0, -.5, -1, -2, -3, -4, -6, -8, -10, -12, -15, -18, -21, -24, -27, -30, -36, -45, -60]))
        sweep(L, "filter seal comes down with it", seal, rest(fl, seal, bk), R(z=[-.5, -1, -3, -8, -20, -40]))
    if on("lock"):
        moving, others = cap, rest(cap, bk, fl, seal)
        sw = {chim: pressed_chimney()}
        a4 = L.ids("A4")
        soft = [(i, j) for i in L.ids("Tube-end seal") for j in cap] + touch
        gl = compound([L.p[i][1] for i in dome])
        v = [L.p[a4[0]][1].rotate(O, Z, -float(a)).intersect(gl).Volume() for a in (0, 6, 13, 20)]
        print("%s the cap's twelve ribs only touch the glass while it turns (0, 6, 13, 20 degrees; exact shapes): %s mm3" % ("ok   " if max(v) < .02 else "FAIL ", " ".join("%.3f" % q for q in v)), flush=True)
        BAD.extend(["ribs on glass"] * (max(v) >= .02))
        sweep(L, "cap turned 20 degrees to open, both catches pressed (the seen-from-above turn of the unit is clockwise to lock)", moving, others, R(a=n(0, -20.1, -1)), swap=sw, soft=soft)
        sweep(L, "cap lowered 60", moving, others, R(a=[-20.0] * 20, z=[-.2, -.5, -1, -2, -3, -4, -5, -6, -8, -10, -12, -14, -16, -18, -20, -24, -30, -36, -45, -60]), swap=sw, soft=soft)
        sweep(L, "catches not pressed: the cap does not turn (0, 1, 2, 4 degrees)", moving, others, R(a=[0.0, -1, -2, -4]), soft=soft, show=True, expect=lambda r: r[0] < .3 and r[2] > 1 and r[3] > 4)
        sweep(L, "locked cap does not come down (0, 0.3, 0.6, 1)", moving, others, R(z=[0.0, -.3, -.6, -1.0]), soft=soft, show=True, expect=lambda r: r[0] < .3 and r[3] > 10)
        sweep(L, "stop: the cap does not turn on past home (0.9, 1.4)", moving, others, R(a=[.9, 1.4]), soft=soft, show=True, expect=lambda r: min(r) > 1)
    if on("unit"):
        sweep(L, "fan unit with the spring ring lifted 60 off the dome", unit, dome + rim, R(z=[0, .5, 1, 2, 3, 4, 6, 8, 10, 12, 14, 16, 18, 20, 25, 30, 45, 60]), show=True)
        a3 = L.ids("A3")
        sweep(L, "spring ring taken off the fan unit's tube", a3, [i for i in unit if i not in a3], R(z=[-.2, -.5, -1, -2, -3, -4, -6, -8, -10, -12, -14, -16, -20, -30]), show=True)
    if on("rim"):
        # the squeezed catches bend aside: they are the only thing in the way (proved in check_lid.py)
        sweep(L, "rim turned off by 12.5 degrees, whole lid in place; only its two catches touch", rim, rest(rim), R(a=[0, 1, 2, 3, 5, 7, 9, 11, 12.5]), lim=8.0, show=True)
        sweep(L, "rim lowered 40", rim, rest(rim), R(a=[12.5] * 12, z=[-.2, -.5, -1, -2, -3, -4, -5, -6, -8, -12, -20, -40]))
    if on("top"):
        tp = L.ids("A14")
        sweep(L, "top plate turned 14 degrees to open; only the click touches", tp, rest(tp), R(a=n(0, 14.1, 1)), lim=1.5, show=True)
        sweep(L, "top plate lifted 20", tp, rest(tp), R(a=[14.0] * 11, z=[.2, .5, 1, 1.5, 2, 3, 4, 5, 6, 10, 20]))
        sweep(L, "shut top plate cannot be lifted", tp, rest(tp), R(z=[0.0, .3, .6]), show=True, expect=lambda r: r[0] < .15 and r[2] > .5)
    if on("usb"):
        cv = L.ids("A15")
        sweep(L, "USB cover down 7.2; only the two clicks touch", cv, rest(cv), R(z=n(0, -7.21, -.4)), lim=1.3, show=True)
        sweep(L, "it stops there: 0.3 further meets the bowl", cv, rest(cv), R(z=[-7.2, -7.5]), show=True, expect=lambda r: r[0] < .15 and r[1] > .3)
        sweep(L, "it cannot come up under the top plate (0.4)", cv, L.ids("A14"), R(z=[0.0, .4]), show=True, expect=lambda r: r[0] < .15 and r[1] > .3)
        sweep(L, "it cannot be pulled out backwards: 1.0 outward, shut, half open, open", cv, L.ids("A12"), R(z=[0, -3.6, -7.2], y=[1.0] * 3), show=True, expect=lambda r: min(r) > 5)
        sweep(L, "it goes in from above before board and top plate", cv, [i for i in rest(cv) if L.p[i][0][0] not in ("A14", "20")], R(z=[15, 12, 9, 7, 5, 4, 3, 2.5, 2, 1.5, 1, .5, 0]))
        ym, zc = 46.08 + U.Y_BD, U.Z_BD1 + 0.78
        body = box(-6.25, 6.25, ym + .35, ym + 25, zc - 3.5, zc + 3.5)
        nose = cq.Workplane("XZ").center(0, zc).slot2D(8.25, 2.4).extrude(6.2).val().translate(V(0, ym + .3, 0))
        opened = {i: [T(m, z=-7.2) for m in L.mesh(i)] for i in cv}
        ys = [25.0, 15, 8, 6, 5, 4, 3, 2, 1, .5, 0]
        for name, sh, fixed in (("Plug body", body, every), ("Plug nose", nose, [i for i in every if L.p[i][0][0] != "20"])):       # the nose goes into the socket
            L.p.append((("-", name, None, "", 0, ""), sh))
            k = len(L.p) - 1
            L.m.pop(k, None)
            sweep(L, "%s goes in with the cover open (body 12.5 x 7)" % name.lower(), [k], fixed, R(y=ys), swap=opened)
            L.p.pop()
    if on("wheel"):
        w = L.ids("Turning")
        th = [(i, j) for i in w for j in L.ids("Motor")]
        sweep(L, "fan wheel with the motor's bell turns once round (every 3 degrees)", w, rest(w), R(a=n(0, 360, 3)), soft=th)
    if on("button"):
        import manifold3d as M
        bt = L.ids("A14")[0]
        disc = [m ^ M.Manifold.cylinder(20, 6.95, 6.95, 96).translate((0, 0, 45)) for m in L.mesh(bt)]
        L.p.append((("-", "Button disc", None, "", 0, ""), None))
        k = len(L.p) - 1
        r = sweep(L, "button pressed 0.45 / 0.6 / 0.75: it meets nothing but the switch", [k], rest([bt], [k]), R(z=[0, -.45, -.6, -.75]), swap={k: disc}, show=True, expect=lambda r: r[0] < .02 and r[1] < .02 and r[2] > .05)
        L.p.pop()
        del r
    print("movements that failed: %d" % len(BAD))
    return 1 if BAD else 0


if __name__ == "__main__":
    a = sys.argv[1:] or ["build", "clash", "move"]
    if a[0] == "move":
        sys.exit(move(a[1:]))
    sys.exit(max({"build": build, "clash": clash, "move": move}[k]() for k in a))
