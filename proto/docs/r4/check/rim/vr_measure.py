"""Independent check of the r4 rim (V-rim): measurements on the solids READ BACK from STEP files.

    cd proto/cad/p1 && python3 ../../docs/r4/check/rim/vr_measure.py      (about 5 minutes)

Writes vr_measure.out and vr_measure.json next to this file. Nothing in the model is changed: the model modules are
imported, the parts are exported to a scratch folder, read back, and every number below is measured on what came back.
"""
import json
import os
import sys
import tempfile
from math import cos, degrees, pi, radians, sin, atan2

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.abspath(os.path.join(HERE, "..", "..", "..", "..", "cad", "p1"))
sys.path.insert(0, P1)
os.chdir(P1)

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402
from OCP.BRepExtrema import BRepExtrema_DistShapeShape  # noqa: E402
from OCP.BRepGProp import BRepGProp  # noqa: E402
from OCP.GProp import GProp_GProps  # noqa: E402

import lid_glass  # noqa: E402
import lid_rim as M  # noqa: E402
from lib import box, cylinder, polar_xy, rect_profile, rot, sector  # noqa: E402
from params import P  # noqa: E402

OUT = []
RES = {}


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    OUT.append(s)


def dist(a, b):
    d = BRepExtrema_DistShapeShape(a.wrapped, b.wrapped)
    d.Perform()
    if not d.IsDone():
        return float("nan"), None, None
    p1, p2 = d.PointOnShape1(1), d.PointOnShape2(1)
    return d.Value(), (p1.X(), p1.Y(), p1.Z()), (p2.X(), p2.Y(), p2.Z())


def cv(a, b):
    try:
        return a.intersect(b).Volume()
    except Exception:  # noqa
        return float("nan")


def loc(shape, ang, box6):
    """shape turned by -ang (feature at ang comes to +x), clipped to box6"""
    s = shape.rotate(V(0, 0, 0), V(0, 0, 1), -ang)
    x0, x1, y0, y1, z0, z1 = box6
    return s.intersect(box(x0, x1, y0, y1, z0, z1))


# ------------------------------------------------------------------ 1. build, export, read back
say("== V-rim independent measurements (solids read back from STEP) ==")
g = lid_glass.build()[0][0]
parts, D = M.build(glass=g.shape)
parts = list(parts) + [g]
tmp = tempfile.mkdtemp(prefix="vr_rim_")
back = {}
rt = []
for p in parts:
    f = os.path.join(tmp, "%s.step" % p.pn)
    cq.exporters.export(cq.Workplane("XY").add(p.shape), f)
    b = cq.importers.importStep(f).val()
    sol = b.Solids()
    v0, v1 = p.shape.Volume(), sum(s.Volume() for s in sol)
    a0, a1 = p.shape.Area(), sum(s.Area() for s in sol)
    nf0, nf1 = len(p.shape.Faces()), len(b.Faces())
    ok = all(s.isValid() for s in sol) and b.isValid()
    row = dict(pn=p.pn, n0=len(p.shape.Solids()), n1=len(sol), valid=ok, v0=v0, v1=v1, ppm=(v1 - v0) / v0 * 1e6, da=a1 - a0, faces=(nf0, nf1),
               mb=os.path.getsize(f) / 1e6)
    rt.append(row)
    say("RT %-6s solids %d->%d valid %s vol %.2f->%.2f (%.1f ppm) area %+.3f faces %d->%d  %.2f MB" % (
        p.pn, row["n0"], row["n1"], ok, v0, v1, row["ppm"], row["da"], nf0, nf1, row["mb"]))
    back[p.pn] = b if len(sol) != 1 else sol[0]
RES["roundtrip"] = rt
seat, top, scr, s1, s2, s3, glass = (back[k] for k in ("M-D02", "M-D05", "BP-17", "S1", "S2", "S3", "M-D01"))
screws = scr.Solids()
Zb, Zt, Zr, Zwt, Zpad, Zboss = M.Z_WEB_BOT, M.Z_TOP, M.Z_ROOF, M.Z_WEB_TOP, M.Z_PAD, M.Z_BOSS
RS, ANG, DPM = M.RS, M.BOSS_ANG, M.DPM
rho = P["rho"]["AL"]

# ------------------------------------------------------------------ 2. masses
m = dict(seat=seat.Volume() * rho / 1000, top=top.Volume() * rho / 1000)
say("MASS seat ring %.2f g, top ring %.2f g (read-back volumes x %.5f g/mm3)" % (m["seat"], m["top"], rho / 1000))
RES["mass"] = m

# ------------------------------------------------------------------ 3. fits at every one of the 12 screw places
BOX = (138.0, 160.0, -14.0, 14.0, -75.0, -55.0)
fits = []
for i, a in enumerate(ANG):
    sl = loc(seat, a, BOX)
    tl = loc(top, a, BOX)
    boss = tl.intersect(box(140, 156, -6, 6, -80, Zr - 0.6))          # boss below its root radius
    root = tl.intersect(box(140, 156, -6, 6, Zr - 0.6, Zr - 1e-4))   # root radius zone
    gland = sl.intersect(box(138, 145.51, -14, 14, Zpad + 0.1, Zr))
    outer = sl.intersect(box(150.79, 160, -14, 14, Zpad + 0.1, Zr))
    # stop web: between the bay's cw end and the pocket's ccw end, at mid-channel (local y < 0 = clockwise)
    web = sl.intersect(box(145.4, 150.9, -8.0, -2.0, Zpad + 0.1, Zr))
    pad = sl.intersect(box(145.4, 150.9, -4.5, 4.5, Zwt - 0.01, Zpad + 0.01))
    r = dict(i=i, ang=a)
    r["gland"] = dist(boss, gland)[0]
    r["outer"] = dist(boss, outer)[0]
    r["web"] = dist(boss, web)[0]
    r["pad"] = dist(tl.intersect(box(140, 156, -6, 6, -80, Zboss + 0.5)), pad)[0]
    d, p1, p2 = dist(root, sl)
    r["root"] = d
    r["root_pt"] = p1
    r["cv_top_seat"] = cv(tl, sl)
    # screw i: head under the underside, clearance to its hole and cone, common volume with seat ring
    s = screws[min(range(len(screws)), key=lambda k: abs(atan2(screws[k].Center().y, screws[k].Center().x) - radians(a if a <= 180 else a - 360)))]
    sb = s.BoundingBox()
    r["head_under"] = sb.zmin - Zb
    r["tip_z"] = sb.zmax
    r["screw_seat_d"] = dist(s, seat)[0]
    r["cv_screw_seat"] = cv(s, seat)
    sll = loc(s, a, BOX)
    shank = sll.intersect(box(140, 156, -6, 6, Zb + 1.75, Zpad + 0.2))   # shank inside the plain hole
    r["shank_hole"] = dist(shank, sl)[0]
    v_thr = cv(sll, tl)
    out_thr = sll.intersect(tl).cut(cylinder(1.5001, -80, -50, RS, 0.0)).Volume()
    r["cv_screw_top"], r["cv_screw_top_out"] = v_thr, out_thr
    fits.append(r)
for k in ("gland", "outer", "web", "pad", "root", "cv_top_seat", "head_under", "screw_seat_d", "cv_screw_seat", "shank_hole", "cv_screw_top", "cv_screw_top_out", "tip_z"):
    vals = [f[k] for f in fits]
    say("FIT %-16s min %.4f max %.4f (12 places)" % (k, min(vals), max(vals)))
say("FIT root closest point (local, screw at +x): %s" % (tuple(round(c, 3) for c in fits[0]["root_pt"]),))
RES["fits"] = fits

# ------------------------------------------------------------------ 4. the closing turn: whole movement, small steps
a0 = ANG[0]
sl0 = loc(seat, a0, BOX)
tl0 = loc(top, a0, (138.0, 160.0, -14.0, 14.0, -75.0, Zt + 0.1))


def turn(shape, mm, dr=0.0):
    s = shape.translate(V(dr, 0, 0)) if dr else shape
    return s.rotate(V(0, 0, 0), V(0, 0, 1), mm * DPM)


sweep = []
first_contact = None
steps = [3.0 - 0.1 * k for k in range(29)] + [0.2 - 0.01 * k for k in range(0, 51)]
tl0b = tl0.intersect(box(130, 170, -20, 20, -80, Zr - 0.001))      # boss and root only (the plate rests on the wall tops)
for mm in steps:
    t = turn(tl0, mm)
    c = cv(t, sl0)
    d, p1, p2 = dist(turn(tl0b, mm), sl0)
    sweep.append((round(mm, 3), c, d))
    if first_contact is None and (c > 1e-4 or d < 1e-4):
        first_contact = (round(mm, 3), c, d, p1)
say("TURN from +3.00 mm (ccw of its place) clockwise to -0.30: largest common volume before contact %.4f mm3; first contact at %s" % (
    max(s[1] for s in sweep if first_contact is None or s[0] > first_contact[0]), first_contact))
RES["turn"] = dict(first_contact=first_contact, sweep=sweep)
# the same turn with the ring pushed against one wall (not centred)
for dr in (-0.24, 0.24):
    worst = max(cv(turn(tl0, mm, dr), sl0) for mm in (3.0, 2.0, 1.0, 0.5, 0.2, 0.0, -0.2))
    say("TURN with the ring shifted %+.2f mm radially: largest common volume over +3.0..-0.2 mm: %.4f mm3" % (dr, worst))
    RES["turn_dr_%+.2f" % dr] = worst
# drop: the ring lowered at 2.0 mm ccw of its place (tape tick 1 to 3 mm), from 10 mm above
drop = []
for dz in (10.0, 7.5, 7.0, 6.0, 4.0, 2.0, 1.0, 0.5, 0.1, 0.0):
    t = turn(tl0, 2.0).translate(V(0, 0, dz))
    drop.append((dz, cv(t, sl0)))
say("DROP at +2.0 mm ccw, dz 10 -> 0: largest common volume %.4f mm3" % max(d[1] for d in drop))
RES["drop"] = drop
# the whole top ring against the tube S3 and the glass while it is lowered (dz 0 .. 8)
dz_tube = [(dz, cv(top.translate(V(0, 0, dz)), s3), cv(top.translate(V(0, 0, dz)), glass)) for dz in (8.0, 4.0, 1.0, 0.0)]
say("DROP whole top ring vs tube S3 / glass: %s" % [(d, round(a, 4), round(b, 4)) for d, a, b in dz_tube])
d_tube = dist(top, s3)[0]
d_glass = dist(top, glass)[0]
say("PLACE top ring to tube S3 %.3f, to glass %.3f" % (d_tube, d_glass))
RES["drop_whole"] = dz_tube

# ------------------------------------------------------------------ 5. screw path from below (L7b): the screw pushed up its axis
sc0 = loc(screws[0], a0, BOX)
path = []
for dz in (-12.0, -9.0, -7.0, -6.0, -5.0, -4.0, -3.0, -2.0, -1.0, -0.5, 0.0):
    s = sc0.translate(V(0, 0, dz))
    path.append((dz, cv(s, sl0), cv(s, tl0)))
say("SCREW path along +z (dz, common with seat ring, common with top ring): %s" % [(a, round(b, 4), round(c, 3)) for a, b, c in path])
RES["screw_path"] = path
# screw start with the ring held at its stop (0.25 mm clockwise of its place): offset between thread and hole
tl_stop = turn(tl0, -0.25)
s_in = sc0.translate(V(0, 0, -4.0))        # tip just at the boss mouth
off = 0.25
say("START at the stop: thread axis %.2f mm from the hole axis; hole radius %.2f, screw radius %.2f: radial room in the hole %.2f" % (
    off, M.HOLE_D / 2, 1.5, M.HOLE_D / 2 - 1.5))

# ------------------------------------------------------------------ 6. hex key 2.0 from below along each axis (S1 not yet fitted)
vk = 0.0
for i, a in enumerate(ANG):
    x, y = polar_xy(RS, a)
    key = cylinder(2.0 / 0.8660254 / 2, Zb - 80.0, M.Z_HEAD_TOP - 0.03, x, y)
    for o in (seat, top, glass, s2, s3):
        vk += cv(key, o)
say("KEY 2.0 along the 12 axes from 80 mm below up to the head: common volume with any part %.4f mm3" % vk)

# ------------------------------------------------------------------ 7. smallest walls on the read-back solids (faces of the same solid)
def faces_near(shape, ang, pred):
    out = []
    for f in shape.Faces():
        c = f.Center()
        cr = (c.x ** 2 + c.y ** 2) ** 0.5
        ca = degrees(atan2(c.y, c.x)) % 360
        da = ((ca - ang + 180) % 360) - 180
        if pred(cr, da / DPM, c.z, f):
            out.append(f)
    return cq.Compound.makeCompound(out) if out else None


walls = {}
a = ANG[0]
csk = faces_near(seat, a, lambda r, s, z, f: abs(s) < 4 and abs(r - RS) < 4 and Zb - 0.01 < z < Zwt and f.geomType() == "CONE")
x0, y0 = polar_xy(RS, a)
void = sector(144.8, 151.5, Zwt - 0.7, Zr, a, 140.0 * DPM).cut(seat).cut(cylinder(1.75, -80, -50, x0, y0))
air_gland = rect_profile(123.5, 144.3, Zwt - 0.5, Zr).revolve().cut(seat)
air_brim = rect_profile(152.0, 166.0, Zwt - 0.5, Zwt + 8.0).revolve().cut(seat)
bay_end = faces_near(seat, a, lambda r, s, z, f: -4.0 < s < -2.0 and 145.0 < r < 151 and f.geomType() == "CYLINDER" and z > Zpad)
web_back = faces_near(seat, a, lambda r, s, z, f: -8.0 < s < -5.0 and 145.0 < r < 151 and f.geomType() == "CYLINDER" and z > Zpad)
for name, A, B in (("csk (dia 6.8) to bay / pockets (hole excepted)", csk, void), ("csk to S2's space inside the gland wall", csk, air_gland),
                   ("csk to the brim's top outside the band", csk, air_brim), ("stop web: bay end to pocket end", bay_end, web_back)):
    d, p1, p2 = dist(A, B) if (A is not None and B is not None) else (float("nan"), None, None)
    walls[name] = d
    say("WALL seat ring %-46s %.3f  at %s" % (name, d, tuple(round(c, 2) for c in p2) if p2 else ""))
# with the countersink at its largest (dia 6.9): the cone moves 0.05 outward
say("WALL seat ring: with the countersink at dia 6.9 every csk wall above is 0.05 x cos45 = 0.035 thinner")
# top ring: drill to boss side, drill point to the top face, root to drill
drill = faces_near(top, a, lambda r, s, z, f: abs(s) < 2 and abs(r - RS) < 2 and f.geomType() in ("CYLINDER", "CONE") and z > Zboss)
bside = faces_near(top, a, lambda r, s, z, f: abs(s) < 4.5 and abs(r - RS) < 3 and Zboss + 0.3 < z < Zr - 0.5 and f.geomType() != "PLANE"
                   and not (abs(r - RS) < 1.4 and abs(s) < 1.4))
topf = faces_near(top, a, lambda r, s, z, f: abs(z - Zt) < 1e-3)
walls["top: drill to boss side"] = dist(drill, bside)[0]
walls["top: drill point to top face"] = dist(drill, topf)[0]
say("WALL top ring %-41s %.3f (a dia 3.10 thread major takes 0.30 more: %.3f)" % ("drill dia 2.5 to boss side", walls["top: drill to boss side"],
                                                                                    walls["top: drill to boss side"] - 0.30))
say("WALL top ring %-41s %.3f" % ("drill point to the seen face", walls["top: drill point to top face"]))
RES["walls"] = walls

# ------------------------------------------------------------------ 8. boss sections on the solid (for the strength figures)
secs = []
for z in [Zboss + 0.35 + 0.25 * k for k in range(int((Zr - 0.55 - Zboss - 0.35) / 0.25) + 1)]:
    sl_ = loc(top, a, (140, 156, -6, 6, z - 0.005, z + 0.005))
    A = sl_.Volume() / 0.01
    secs.append((round(z, 3), A))
Amin = min(s[1] for s in secs)
say("BOSS gross section (with the dia 2.5 drill) from the boss end to the root: min %.3f max %.3f mm2" % (Amin, max(s[1] for s in secs)))
Anet = Amin + pi / 4 * (2.5 ** 2 - 3.10 ** 2)
say("BOSS net section beside a dia 3.10 thread (min): %.3f mm2" % Anet)
# second moments of the mid-height section face about its centroid (radial and tangential axes)
zmid = 0.5 * (Zboss + Zr)
fc = loc(top, a, (140, 156, -6, 6, zmid - 1, zmid + 1)).intersect(box(140, 156, -6, 6, zmid - 1, zmid))
face = [f for f in fc.Faces() if abs(f.Center().z - zmid) < 1e-6 and f.geomType() == "PLANE"][0]
gp = GProp_GProps()
BRepGProp.SurfaceProperties_s(face.wrapped, gp)
Mi = gp.MatrixOfInertia()
Ixx, Iyy = Mi.Value(1, 1), Mi.Value(2, 2)      # about x (local radial axis) and y (tangential axis)
cxy = gp.CentreOfMass()
say("BOSS mid-height face (with dia 2.5 hole): area %.3f mm2, centroid x %.3f y %.3f; I about the radial axis %.2f mm4 (bending along the channel), "
    "about the tangential axis %.2f mm4 (bending across the channel)" % (gp.Mass(), cxy.X(), cxy.Y(), Ixx, Iyy))
RES["boss"] = dict(secs=secs, A_gross_min=Amin, A_net=Anet, A_mid=gp.Mass(), I_radial_axis=Ixx, I_tangential_axis=Iyy)
# top ring plate section and seat ring section (for the hoop springs)
def rz_area(shape, deg):
    s = shape.rotate(V(0, 0, 0), V(0, 0, 1), -deg).intersect(box(0, 400, -0.005, 0.005, -200, 200))
    return s.Volume() / 0.01


RES["sections"] = dict(top_at_pocket=rz_area(top, 30.0), seat_at_pocket=rz_area(seat, 30.0), seat_at_screw=rz_area(seat, ANG[0]),
                       seat_at_stopweb=rz_area(seat, ANG[0] - 5.0 * DPM), top_at_screw=rz_area(top, ANG[0]))
say("SECTIONS (r-z cut areas, mm2): %s" % {k: round(v, 2) for k, v in RES["sections"].items()})

# ------------------------------------------------------------------ 9. root radius faces and small faces (slivers) on the read-back solids
tori = [f for f in top.Faces() if f.geomType() == "TORUS"]
small = {}
for nm, s in (("seat", seat), ("top", top)):
    fa = sorted((f.Area(), f.geomType(), tuple(round(c, 2) for c in f.Center().toTuple())) for f in s.Faces())
    small[nm] = [x for x in fa if x[0] < 0.05]
    ed = sorted(e.Length() for e in s.Edges())
    say("FACES %s: %d faces, %d below 0.05 mm2: %s; shortest edges %s" % (nm, len(fa), len(small[nm]), small[nm][:6], [round(x, 4) for x in ed[:5]]))
say("TORUS faces on the top ring: %d (bore edge R0.5 counted if torus)" % len(tori))
RES["small_faces"] = {k: len(v) for k, v in small.items()}

# ------------------------------------------------------------------ 10. top face unbroken, S1 covers the heads, nothing outside
tf = [f for f in top.Faces() if abs(f.Center().z - Zt) < 1e-3 and f.geomType() == "PLANE"]
say("TOP FACE: %d plane face(s) at z %.2f, inner wires %s" % (len(tf), Zt, [len(f.innerWires()) for f in tf]))
cover = sum(cv(s1, cylinder(M.CSK_D / 2 + 0.05, -80, Zb, *polar_xy(RS, a))) for a in ANG)
say("S1 over the 12 countersink mouths (dia 6.9 discs): %.1f mm3 of silicone; S1 inner/outer r %.2f / %.2f" % (
    cover, min((v.X ** 2 + v.Y ** 2) ** 0.5 for v in s1.Vertices()), max((v.X ** 2 + v.Y ** 2) ** 0.5 for v in s1.Vertices())))
# pairwise overlaps (thread excepted)
names = ["M-D02", "M-D05", "BP-17", "S1", "S2", "S3", "M-D01"]
pw = {}
for i, x in enumerate(names):
    for y in names[i + 1:]:
        pw["%s/%s" % (x, y)] = cv(back[x], back[y])
say("PAIRS common volume: %s" % {k: round(v, 4) for k, v in pw.items()})
RES["pairs"] = pw

json.dump(RES, open(os.path.join(HERE, "vr_measure.json"), "w"), indent=1, default=str)
open(os.path.join(HERE, "vr_measure.out"), "w").write("\n".join(OUT) + "\n")
say("written", os.path.join(HERE, "vr_measure.out"))
