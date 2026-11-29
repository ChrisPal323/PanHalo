"""Quick silhouette study for PanHalo V2 (revolved bodies only) -> STL per part for Blender."""
import math, os, sys
import cadquery as cq

OUT = sys.argv[1] if len(sys.argv) > 1 else "/home/user/panhalo/cad/out"
os.makedirs(OUT, exist_ok=True)

def revolve(pts, close=True):
    w = cq.Workplane("XZ").polyline(pts)
    if close:
        w = w.close()
    return w.revolve(360, (0, 0, 0), (0, 1, 0))

def export(obj, name, tol=0.05, ang=0.12):
    cq.exporters.export(obj, os.path.join(OUT, name + ".stl"), tolerance=tol, angularTolerance=ang)

# ---------------- parameters (mm) ----------------
R_GLASS = 150.0      # glass edge radius
RISE = 55.0          # dome rise (outer surface) from glass edge to hole plane
T_GLASS = 3.2
R_HOLE = 55.0        # glass hole radius
PAN_R_FLOOR, PAN_R_RIM, PAN_H = 120.0, 142.0, 50.0

# spherical cap: sphere radius from chord a=R_GLASS and sagitta h=RISE(+ extra to apex)
def sphere_R(a, h):
    return (a * a + h * h) / (2 * h)

# apex height above edge such that at r=R_HOLE the surface is RISE above the edge
# solve numerically for apex sag H: z(r) = sqrt(R^2 - r^2) - (R - H), z(R_HOLE)=RISE
def solve_H():
    lo, hi = RISE, RISE + 40
    for _ in range(60):
        H = 0.5 * (lo + hi)
        R = sphere_R(R_GLASS, H)
        z = math.sqrt(R * R - R_HOLE ** 2) - (R - H)
        if z > RISE:
            hi = H
        else:
            lo = H
    return H
H_APEX = solve_H()
R_SPH = sphere_R(R_GLASS, H_APEX)

def dome_z(r, off=0.0):
    """outer surface z at radius r (z=0 at glass edge plane), offset inward by off"""
    R = R_SPH - off
    return math.sqrt(max(R * R - r * r, 0.0)) - (R_SPH - H_APEX)

Z_RIM = PAN_H            # glass edge plane sits ~ at pan rim height
def arc_pts(r0, r1, off, n=40):
    return [(r0 + (r1 - r0) * i / n, Z_RIM + dome_z(r0 + (r1 - r0) * i / n, off)) for i in range(n + 1)]

outer = arc_pts(R_HOLE, R_GLASS, 0.0)
inner = arc_pts(R_GLASS - 0.6, R_HOLE, T_GLASS)
glass = revolve(outer + inner)
export(glass, "glass")
Z_TOP = Z_RIM + dome_z(R_HOLE)          # glass outer surface at hole edge
print("apex sag", round(H_APEX, 1), "sphere R", round(R_SPH, 1), "Z_TOP", round(Z_TOP, 1))

# silicone rim (wraps glass edge, stepped underside)
zr = Z_RIM + dome_z(R_GLASS)
rim = revolve([(R_GLASS - 9, zr + 5.5), (R_GLASS + 6, zr + 3.0), (R_GLASS + 12, zr - 1.5), (R_GLASS + 12, zr - 6.5),
               (R_GLASS + 2, zr - 6.5), (R_GLASS + 2, zr - 3.5), (R_GLASS - 11, zr - 3.5), (R_GLASS - 11, zr - 0.5),
               (R_GLASS - 24, zr - 0.5), (R_GLASS - 24, zr + 3.0), (R_GLASS - 16, zr + 6.5)])
export(rim, "rim")

# pan (simple skillet) + handle
pan = revolve([(0, 0), (PAN_R_FLOOR, 0), (PAN_R_RIM, PAN_H), (PAN_R_RIM + 4, PAN_H), (PAN_R_FLOOR + 3.5, -4), (0, -4)])
handle = (cq.Workplane("YZ").workplane(offset=PAN_R_RIM - 2).center(0, PAN_H - 14)
          .ellipse(13, 7).workplane(offset=175).center(0, 22).ellipse(15, 9).loft(combine=True))
pan = pan.union(handle)
export(pan, "pan", 0.1, 0.2)

# food prop: a steak
steak = (cq.Workplane("XY").workplane(offset=1).ellipse(78, 52).extrude(26).edges().fillet(9)
         .translate((-18, 12, 0)))
export(steak, "steak", 0.1, 0.2)

# ---------------- module ----------------
z0 = Z_TOP
R_BODY = 59.0
BODY_H = 30.0
GAP_IN = 5.0      # intake shadow gap above glass
# collar on glass (stainless) : flange ring on top of glass + sleeve
collar = revolve([(R_HOLE - 4, z0 - 6), (R_HOLE - 2.5, z0 - 6), (R_HOLE - 2.5, z0 + 1.2), (R_HOLE + 6, z0 - 0.2),
                  (R_HOLE + 6, z0 + 1.6), (R_HOLE - 4, z0 + 3.0)])
export(collar, "collar")
# basket hanging below (stainless)
BK_R, BK_DEPTH = 46.0, 34.0
basket = revolve([(0, z0 - BK_DEPTH - 1.0), (BK_R, z0 - BK_DEPTH - 1.0), (BK_R, z0 - 9.5), (BK_R + 19, z0 - 8.0 - 3.0),
                  (BK_R + 19, z0 - 8.0 - 4.2), (BK_R - 0.6, z0 - 10.8), (BK_R - 0.6, z0 - BK_DEPTH), (0, z0 - BK_DEPTH)])
export(basket, "basket")
# body (matte black) floating above the glass by GAP_IN, with exhaust shadow gap near the top
zb0 = z0 + GAP_IN
EX_Z0, EX_H = 19.0, 4.0
body_lower = revolve([(0, zb0), (R_BODY - 7, zb0), (R_BODY, zb0 + 7), (R_BODY, zb0 + EX_Z0), (R_BODY - 9, zb0 + EX_Z0), (0, zb0 + EX_Z0)])
body_lower = body_lower.edges(cq.selectors.RadiusNthSelector(0, directionMax=True)).fillet(0.01) if False else body_lower
export(body_lower, "body_lower")
ztop0 = zb0 + EX_Z0 + EX_H
body_upper = revolve([(0, ztop0), (R_BODY - 9, ztop0), (R_BODY, ztop0), (R_BODY, ztop0 + 2.0), (R_BODY - 6.5, ztop0 + 7.0), (0, ztop0 + 7.0)])
export(body_upper, "body_upper")
core = revolve([(0, zb0 - GAP_IN - 4), (R_HOLE - 6, zb0 - GAP_IN - 4), (R_HOLE - 6, ztop0), (0, ztop0)])
export(core, "core")
# neck with halo ring + knob
zn = ztop0 + 7.0
halo = revolve([(0, zn), (31.0, zn), (31.0, zn + 3.0), (0, zn + 3.0)])
export(halo, "halo")
neck = revolve([(0, zn + 3.0), (28.5, zn + 3.0), (28.5, zn + 8.0), (0, zn + 8.0)])
export(neck, "neck")
zk = zn + 8.0
KN_R, KN_H = 38.0, 20.0
knob = (cq.Workplane("XY").workplane(offset=zk).circle(KN_R).extrude(KN_H)
        .faces(">Z").edges().fillet(6.0).faces("<Z").edges().fillet(3.0))
export(knob, "knob")
print("module top z above glass:", round(zk + KN_H - z0, 1), "mm; body dia", 2 * R_BODY)
