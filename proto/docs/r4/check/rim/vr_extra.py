"""Independent check of the r4 rim (V-rim), part 2: comparison with the RELEASED r3 STEP files (git), the bought screw's
dimensions on the read-back solid, two wall measurements, the off-centre turn, and the strength figures recomputed from the
sections measured on the solids (vr_measure.json).

    cd proto/cad/p1 && python3 ../../docs/r4/check/rim/vr_extra.py      -> vr_extra.out
"""
import json
import os
import sys
import tempfile
from math import cos, pi, radians, sin

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.abspath(os.path.join(HERE, "..", "..", "..", "..", "cad", "p1"))
sys.path.insert(0, P1)
os.chdir(P1)

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402
from OCP.BRepExtrema import BRepExtrema_DistShapeShape  # noqa: E402

import lid_glass  # noqa: E402
import lid_rim as M  # noqa: E402
from lib import box, cylinder, polar_xy, rect_profile, sector  # noqa: E402
from params import P  # noqa: E402

OUT = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    OUT.append(s)


def dist(a, b):
    d = BRepExtrema_DistShapeShape(a.wrapped, b.wrapped)
    d.Perform()
    p = d.PointOnShape2(1)
    return d.Value(), (round(p.X(), 2), round(p.Y(), 2), round(p.Z(), 2))


g = lid_glass.build()[0][0]
parts = {p.pn: p for p in M.build(glass=g.shape)[0]}
tmp = tempfile.mkdtemp(prefix="vr_rim_x_")
back = {}
for pn in ("M-D02", "M-D05", "BP-17"):
    f = os.path.join(tmp, pn + ".step")
    cq.exporters.export(cq.Workplane("XY").add(parts[pn].shape), f)
    b = cq.importers.importStep(f).val()
    back[pn] = b.Solids()[0] if len(b.Solids()) == 1 else b
seat, top, scr = back["M-D02"], back["M-D05"], back["BP-17"]
seat3 = cq.importers.importStep("out/step/P1_M-D02_seat-ring_r3.step").val()
top3 = cq.importers.importStep("out/step/P1_M-D05_top-ring_r3.step").val()
say("r3 released STEP files read: seat ring %.2f mm3 valid %s, top ring %.2f mm3 valid %s" % (seat3.Volume(), seat3.isValid(), top3.Volume(), top3.isValid()))
Zb, Zt, Zr, Zwt, Zpad, Zboss, RS, ANG = M.Z_WEB_BOT, M.Z_TOP, M.Z_ROOF, M.Z_WEB_TOP, M.Z_PAD, M.Z_BOSS, M.RS, M.BOSS_ANG


def sym(a, b, zone):
    x, y = a.intersect(zone), b.intersect(zone)
    return x.Volume() + y.Volume() - 2 * x.intersect(y).Volume()


# ---- 1. what must not change, against the RELEASED r3 files
z_in = rect_profile(110.0, 144.95, -80, -50).revolve()
for a in ANG:
    z_in = z_in.cut(cylinder(3.5, -80, Zwt, *polar_xy(RS, a)))        # the countersink mouths reach r 144.70 below the web top
say("KEEP seat ring r < 144.95 (web, inner lip, recess, gland wall; countersink mouths excepted) r4 vs released r3: %.4f mm3" % sym(seat, seat3, z_in))
z_out = rect_profile(151.60, 170.0, -80, -50).revolve()
say("KEEP seat ring r > 151.60 (outer wall's outside, root, brim, joint V, vents) r4 vs released r3: %.4f mm3" % sym(seat, seat3, z_out))
t_in = rect_profile(110.0, 144.65, -80, -50).revolve()
t_out = rect_profile(151.30, 170.0, -80, -50).revolve()
say("KEEP top ring r < 144.65 / r > 151.30 r4 vs released r3: %.4f / %.4f mm3" % (sym(top, top3, t_in), sym(top, top3, t_out)))
plate = rect_profile(110.0, 170.0, Zr, Zt + 1).revolve()
rest = plate
for a in ANG:
    rest = rest.cut(cylinder(3.4, -80, -50, *polar_xy(RS, a))).cut(cylinder(3.4, -80, -50, *polar_xy(148.0, a)))
say("KEEP top ring plate (z -61.32 to -59.32) away from the 12 screw places r4 vs released r3: %.4f mm3" % sym(top, top3, rest))
up = rect_profile(110.0, 170.0, Zt - 0.5, Zt + 1).revolve()
say("TOP FACE: top 0.5 mm of the plate, r4 vs released r3: r4 has %.3f mm3 more (the 12 r3 countersinks filled); r4 holes reaching into it: %.4f mm3" % (
    top.intersect(up).Volume() - top3.intersect(up).Volume(), up.intersect(cq.Compound.makeCompound([M.blind_hole(a)[0] for a in ANG])).Volume()))

# ---- 2. the bought screw on the read-back solid (McMaster 92125A128 table: M3 x 0.5, 8 overall, head 6.0 x 1.7, 2.0 hex)
s0 = scr.Solids()[0]
bb = s0.BoundingBox()
c = s0.Center()
ax = cylinder(0.3, bb.zmin - 1, bb.zmax + 1, c.x, c.y)
sock_d = s0.intersect(ax).BoundingBox().zmin - bb.zmin
sl = s0.intersect(box(c.x - 5, c.x + 5, c.y - 5, c.y + 5, bb.zmin + 0.5, bb.zmin + 0.51))
fs = [f for f in sl.Faces() if abs(f.Center().z - (bb.zmin + 0.51)) < 1e-6]
inner = fs[0].innerWires()[0] if fs and fs[0].innerWires() else None
ib = inner.BoundingBox() if inner else None
say("SCREW read back: overall %.3f, head dia %.3f, socket depth %.3f, socket bbox %.3f x %.3f (2.0 across flats = 2.0 / 2.309)" % (
    bb.zmax - bb.zmin, max(bb.xmax - bb.xmin, bb.ymax - bb.ymin), sock_d, ib.xmax - ib.xmin if ib else -1, ib.ymax - ib.ymin if ib else -1))
cone = s0.intersect(box(c.x - 5, c.x + 5, c.y - 5, c.y + 5, bb.zmin, bb.zmin + 1.7))
say("SCREW head volume (z 0 to 1.7 from the head top) %.3f mm3; part title: %s" % (cone.Volume(), parts["BP-17"].title if hasattr(parts["BP-17"], "title") else parts["BP-17"].desc if hasattr(parts["BP-17"], "desc") else ""))

# ---- 3. walls the first script measured wrongly
a = ANG[0]
x0, y0 = polar_xy(RS, a)
csk = [f for f in seat.Faces() if f.geomType() == "CONE" and ((f.Center().x - x0) ** 2 + (f.Center().y - y0) ** 2) ** 0.5 < 3.5 and Zb - 0.01 < f.Center().z < Zwt]
cskc = cq.Compound.makeCompound(csk)
void = sector(144.8, 151.5, Zwt - 0.7, Zr, a, 40.0).cut(seat).cut(cylinder(3.5, -80, Zpad - 0.001, x0, y0)).cut(cylinder(1.75, -80, -50, x0, y0))
d, p = dist(cskc, void)
say("WALL countersink (dia 6.8) to the nearest pocket / bay surface (its own hole excepted): %.3f at %s (r %.2f)" % (d, p, (p[0] ** 2 + p[1] ** 2) ** 0.5))
drill = [f for f in top.Faces() if f.geomType() == "CYLINDER" and abs(f.Center().z - (Zboss + 3.6)) < 3.0 and
         ((f.Center().x - x0) ** 2 + (f.Center().y - y0) ** 2) ** 0.5 < 0.5]
side = top.intersect(sector(140, 156, Zboss + 0.5, Zr - 0.7, a, 6.0))
outer_skin = sector(140, 156, Zboss + 0.5, Zr - 0.7, a, 6.0).cut(top).cut(cylinder(1.3, -80, -50, x0, y0))
d2, p2 = dist(cq.Compound.makeCompound(drill), outer_skin)
say("WALL top ring: drill dia 2.5 to the boss's outside (between boss end + 0.5 and the root): %.3f (thread major dia 3.10: %.3f)" % (d2, d2 - 0.30))

# ---- 4. the closing turn with the ring off-centre: where the stop comes
BOX = (138.0, 160.0, -14.0, 14.0, -75.0, -55.0)
s_loc = seat.rotate(V(0, 0, 0), V(0, 0, 1), -a).intersect(box(*BOX))
t_loc = top.rotate(V(0, 0, 0), V(0, 0, 1), -a).intersect(box(138, 160, -14, 14, -75, Zr - 0.001))
for dr in (0.24, -0.24):
    first = None
    for k in range(0, 31):
        mm = 0.30 - 0.02 * k
        t = t_loc.translate(V(dr, 0, 0)).rotate(V(0, 0, 0), V(0, 0, 1), mm * M.DPM)
        v = t.intersect(s_loc).Volume()
        if v > 1e-4:
            first = mm
            break
    say("TURN ring %+.2f radial: first overlap when turned to %s mm (+ = not yet at its place); before that 0" % (dr, first))

# ---- 5. strength, from the sections measured on the solids
J = json.load(open(os.path.join(HERE, "vr_measure.json")))
A_net, A_g, I_t, I_r = J["boss"]["A_net"], J["boss"]["A_gross_min"], J["boss"]["I_tangential_axis"], J["boss"]["I_radial_axis"]
S = J["sections"]
say("SECTIONS from the solids: boss net %.2f mm2 (gross with dia 2.5 %.2f), I across the channel %.2f mm4, along %.2f mm4; top ring r-z %.2f mm2, seat ring %.2f mm2 (pocket)" % (
    A_net, A_g, I_t, I_r, S["top_at_pocket"], S["seat_at_pocket"]))
d2_, p_ = 2.675, 0.5


def tension(T, mu):
    k = p_ / (2 * pi) + mu * d2_ / (2 * cos(radians(30))) + mu * ((6.0 + 3.4) / 4.0) / sin(radians(45))
    return 1000 * T / k


Fs = {(T, mu): tension(T, mu) for T in (0.4, 0.5, 0.6, 1.5) for mu in (0.10, 0.15, 0.25)}
Fmax, Fmin = tension(0.6, 0.10), tension(0.4, 0.25)
say("TENSION from torque (thread + 90 deg head friction): 0.4 N m mu 0.25 -> %.0f N; 0.5/0.15 -> %.0f N; 0.6/0.10 -> %.0f N; long arm 1.5 N m mu 0.10 -> %.0f N" % (
    Fmin, tension(0.5, 0.15), Fmax, tension(1.5, 0.10)))
Le_min = 4.02
As = pi * 2 * Le_min * 2.874 * (0.25 + 0.57735 * (2.874 - 2.775))
say("THREAD strip: internal shear area at %.2f mm engaged (d min 2.874, D2 max 2.775) %.2f mm2 -> %.0f N at 207 MPa: %.1f x the largest tension" % (
    Le_min, As, As * 207, As * 207 / Fmax))
say("BOSS tension at %.0f N: %.0f MPa on the net section (yield 6061-T651 241 to 276 MPa)" % (Fmax, Fmax / A_net))
# circle mismatch 0.05 on the radius: springs in series (top ring hoop, seat ring hoop, boss)
E = 68900.0
k_top = 2 * pi * E * S["top_at_pocket"] / (RS * 12)
k_seat = 2 * pi * E * S["seat_at_pocket"] / (RS * 12)
a_l = 4.3                                                       # lever: root (z -61.32) to the middle of the engaged thread (z -65.6)
k_b = 1.0 / (a_l ** 3 / (3 * E * I_t) + a_l / (0.83 * 26000 * A_g))
k_ser = 1.0 / (1 / k_top + 1 / k_seat + 1 / k_b)
F_free = 0.05 * k_ser
F_wedge = Fmax * (1 - 0.15) / (1 + 0.15)
Z_t = I_t / 2.4
for name, F in (("rings free to change size (definition's case)", F_free), ("rings held by clamp friction, head rides up on one side (upper bound)", F_wedge)):
    sb = F * a_l / Z_t
    say("MISMATCH 0.05: %s: side force %.0f N per boss; bending %.0f MPa + tension %.0f MPa = %.0f MPa nominal; x1.75 at the root R0.5: %.0f MPa" % (
        name, F, sb, Fmax / A_net, sb + Fmax / A_net, 1.75 * (sb + Fmax / A_net)))
say("MISMATCH springs (N/mm per screw): top ring hoop %.0f, seat ring hoop %.0f, boss %.0f -> series %.0f" % (k_top, k_seat, k_b, k_ser))
# hot on gas: differential growth over the clamp, head bearing (z -70.3) to the thread's middle (z -65.6)
for dT in (140.0, 180.0, 220.0):
    dl = 4.7 * (23.6e-6 - 17.3e-6) * dT
    say("HOT dT %.0f K: differential growth %.4f mm; with a clamp stiffness of 60 to 120 kN/mm (est.) +%.0f to +%.0f N" % (dT, dl, dl * 60000, dl * 120000))
# brief 10.17 load cases through the rim
m_hang = (parts["M-D02"].mass() + parts["S1"].mass() if hasattr(parts["S1"], "mass") else 0)
say("10.17 lid lifted by the head: the seat ring, S1 and S2 (%.0f g + S2) hang at worst on the 12 screws: x3 shock = %.1f N per screw (least tension %.0f N)" % (
    m_hang, (m_hang + 17.0) / 1000 * 9.81 * 3 / 12, Fmin))
open(os.path.join(HERE, "vr_extra.out"), "w").write("\n".join(OUT) + "\n")
