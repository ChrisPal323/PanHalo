"""Lens review of the r4 cartridge (strength, physics, tolerances): geometry measured on the r3 model.

Independent of the definition's mock-up: it probes the real r3 solids (cap M-C01, basket M-K01, nut, hub) along lines,
builds its own mock of the frame M-C10 from R4_cartridge.md 10.2, and the lip G11 folded as a straight hinged strip,
and measures what the review needs. Run:  python3 proto/docs/r4/review/cart_physics/cp_geom.py   (about 1 minute)
Writes cp_geom.json next to this file. Frame: r from the axis, z up, mm, cap locked; z = 0 glass outer face at r 46.
"""
import json
import os
import sys
from math import pi, cos, sin, radians, acos, degrees, sqrt

HERE = os.path.dirname(os.path.abspath(__file__))
CAD = os.path.abspath(os.path.join(HERE, "..", "..", "..", "..", "cad", "p1"))
sys.path.insert(0, CAD)
import cadquery as cq  # noqa: E402
from lib import box, cylinder, poly_profile, rect_profile, rot  # noqa: E402
from params import P  # noqa: E402
import assembly  # noqa: E402

OUT = {}
ROT = P["nut_rot"]                     # the cap's features are turned by the nut's angle


def probe_z(shape, r, ang, z0=-45.0, z1=12.0, w=0.02):
    """z intervals of material along a vertical line at radius r, angle ang (deg, cap frame)."""
    b = rot(box(r - w, r + w, -w, w, z0, z1), ang + ROT)
    res = shape.intersect(b)
    iv = sorted((round(s.BoundingBox().zmin, 3), round(s.BoundingBox().zmax, 3)) for s in res.Solids())
    return iv


def probe_r(shape, z, ang, r0=25.0, r1=80.0, w=0.02):
    """r intervals of material along a radial line at height z, angle ang."""
    b = rot(box(r0, r1, -w, w, z - w, z + w), ang + ROT)
    res = shape.intersect(b)
    iv = []
    for s in res.Solids():
        bb = s.BoundingBox()
        c = rot(s, -(ang + ROT)).BoundingBox()
        iv.append((round(c.xmin, 3), round(c.xmax, 3)))
    return sorted(iv)


print("building the r3 lower-lid parts (cartridge group, basket, hub and nut) ...")
parts, D, _ = assembly.build(verbose=False, only=["lid_hub_nut", "lid_cartridge", "lid_basket"])
by = {}
for p in parts:
    by.setdefault(p.pn, p)
print("parts:", sorted(by))
cap, bk = by["M-C01"].shape, by["M-K01"].shape

# ------------------------------------------------------------ 1. the cap, measured (angle 100: away from keys, ears, stops)
A = 100.0
cap_v = {}
for r in (33.5, 34.0, 35.0, 36.0, 38.0, 40.0, 42.0, 45.0, 50.0, 55.0, 60.0, 64.5, 66.0, 66.6, 67.4, 67.8, 68.4, 69.0, 69.5, 70.5):
    cap_v[r] = probe_z(cap, r, A)
OUT["cap_vertical"] = {str(k): v for k, v in cap_v.items()}
under = {r: min(iv[0] for iv in v if iv[1] > -25) for r, v in cap_v.items() if v}
OUT["cap_underside_z"] = {str(k): v for k, v in under.items()}
print("cap underside z (measured):", {k: round(v, 2) for k, v in under.items()})
cap_h = {}
for z in (-26.95, -26.9, -26.85, -26.8, -26.5, -25.0, -23.5, -22.0, -21.2, -10.0, 0.0, 4.0):
    cap_h[z] = probe_r(cap, z, A)
OUT["cap_horizontal"] = {str(k): v for k, v in cap_h.items()}
for z, v in cap_h.items():
    print("  cap at z %6.2f: material at r %s" % (z, v))
# skirt bore and its lower edge
bore = min(iv[0] for iv in cap_h[-25.0] if iv[0] > 69)
OUT["skirt_bore_r"] = bore
edge = {z: min((iv[0] for iv in cap_h[z] if iv[0] > 69), default=None) for z in (-26.8, -26.85, -26.9, -26.95)}
OUT["skirt_bore_lower_edge"] = {str(k): v for k, v in edge.items()}
# skirt bottom face
skirt_bot = min(iv[0] for iv in cap_v[70.5 if 70.5 in cap_v else 69.5]) if cap_v.get(70.5) else None
sk = probe_z(cap, 71.5, A)
OUT["skirt_bottom_z"] = min(iv[0] for iv in sk)
# plug stops: find them by probing round the chimney at r 32.5 just under z 5.75 .. 8.25
stops = []
for a in range(0, 360, 5):
    iv = probe_z(cap, 32.5, a - ROT, -14.0, 9.0)
    lowest = [i for i in iv if i[0] > -12 and i[0] < 7.0]
    if lowest:
        stops.append((a, lowest[0][0]))
OUT["plug_stops_at_r32p5"] = stops
print("plug stops seen at r 32.5 (angle, bottom z):", stops[:12])
stop_r = None
if stops:
    a0 = stops[len(stops) // 2][0] if False else stops[0][0]
    stop_r = probe_r(cap, 6.0, a0 - ROT, 20.0, 36.0)
OUT["plug_stop_radial_at_z6"] = stop_r
print("  a stop at z 6.0 spans r", stop_r)

# ------------------------------------------------------------ 2. the basket, measured
bk_v = {}
for r in (67.5, 68.5, 69.5, 70.5, 71.0, 71.5, 72.5, 73.0, 73.5):
    bk_v[r] = probe_z(bk, r, A)
OUT["basket_vertical"] = {str(k): v for k, v in bk_v.items()}
for r, v in bk_v.items():
    print("  basket at r %5.2f: material at z %s" % (r, v))
bk_h = {z: probe_r(bk, z, A) for z in (-30.0, -28.0, -26.0, -24.0)}
OUT["basket_horizontal"] = {str(k): v for k, v in bk_h.items()}
for z, v in bk_h.items():
    print("  basket at z %6.2f: material at r %s" % (z, v))

# ------------------------------------------------------------ 3. a mock of M-C10 from R4_cartridge.md 10.2
ring = poly_profile([(67.2, -31.0), (72.5, -31.0), (72.5, -27.5), (71.3, -27.5), (71.3, -29.5), (68.4, -29.5),
                     (68.4, -25.0), (69.0, -25.0), (69.0, -24.0), (68.4, -24.0), (68.4, -23.1), (69.2, -23.1),
                     (69.2, -22.1), (68.4, -22.1), (68.4, -21.4), (67.2, -21.4)], "ring").revolve()
cup = rect_profile(32.25, 33.25, -13.75, 4.95).revolve()
floor = cylinder(32.25, -13.75, -12.75)


def spoke(ang):
    top = [(33.25, -14.75), (35.25, -14.75), (38.0, -15.5), (42.0, -15.7), (66.6, -19.08), (66.6, -21.4), (67.25, -21.4)]
    bot = [(67.25, -21.0), (66.6, -21.0), (45.0, -21.0), (33.25, -18.75), (29.5, -18.75), (29.5, -13.75)]
    pts = top + bot[::-1][::-1]
    pts = [(29.5, -13.75), (33.25, -13.75)] + top[0:5] + [(66.6, -21.0), (45.0, -21.0), (33.25, -18.75), (29.5, -18.75)]
    prof = poly_profile(pts, "sp").revolve()
    # width 2.0 to r 50, then widening linearly to 5.0 at r 64.5
    wed = cq.Solid.makeLoft([cq.Wire.makePolygon([cq.Vector(0, -1.0, -40), cq.Vector(0, 1.0, -40), cq.Vector(0, 1.0, 10),
                                                  cq.Vector(0, -1.0, 10)], close=True),
                             cq.Wire.makePolygon([cq.Vector(50, -1.0, -40), cq.Vector(50, 1.0, -40), cq.Vector(50, 1.0, 10),
                                                  cq.Vector(50, -1.0, 10)], close=True)], True)
    wed2 = cq.Solid.makeLoft([cq.Wire.makePolygon([cq.Vector(50, -1.0, -40), cq.Vector(50, 1.0, -40), cq.Vector(50, 1.0, 10),
                                                   cq.Vector(50, -1.0, 10)], close=True),
                              cq.Wire.makePolygon([cq.Vector(64.5, -2.5, -40), cq.Vector(64.5, 2.5, -40), cq.Vector(64.5, 2.5, 10),
                                                   cq.Vector(64.5, -2.5, 10)], close=True)], True)
    wed3 = box(64.5, 68.0, -2.5, 2.5, -40, 10)
    w = wed.fuse(wed2).fuse(wed3)
    return rot(prof.intersect(w), ang)


spokes = [spoke(a) for a in (0.0, 120.0, 240.0)]
tabs = [rot(box(67.5, 69.5, -7.0, 7.0, -35.3, -31.0), a) for a in (90.0, 270.0)]
frame = ring.fuse(cup).fuse(floor).fuse(*spokes).fuse(*tabs).clean()
print("mock frame valid:", frame.isValid(), "solids:", len(frame.Solids()), "volume %.1f cm3" % (frame.Volume() / 1000))
OUT["mock_volume_cm3"] = frame.Volume() / 1000


def placed(dz):
    return rot(frame.translate(cq.Vector(0, 0, dz)), 0.0)


clear = {}
for dz, lab in ((0.0, "nominal"), (0.40, "at its up stop (+0.40)"), (-0.05, "on the ledge (-0.05)")):
    f = placed(dz)
    row = {}
    for pn in ("M-C01", "M-K01", "M-H02", "M-H01", "M-C02", "S5", "BP-28"):
        if pn in by:
            o = by[pn].shape
            row[pn] = (round(f.distance(o), 3), round(f.intersect(o).Volume(), 3))
    clear[lab] = row
    print("mock frame %-24s distance / overlap:" % lab, row)
OUT["mock_clearances"] = clear
print("spoke volumes (mm3):", [round(s.Volume(), 1) for s in spokes], "frame solids' volumes:", [round(x.Volume(), 1) for x in frame.Solids()])
spokes = [s for s in spokes if s.Volume() > 1.0]
sp_d = min(s.distance(cap) for s in spokes)
OUT["spokes_to_cap_nominal"] = sp_d
OUT["spokes_to_cap_upstop"] = min(s.translate(cq.Vector(0, 0, 0.4)).distance(cap) for s in spokes)
print("spokes to the cap: nominal %.3f, at the up stop %.3f" % (sp_d, OUT["spokes_to_cap_upstop"]))
tab_d = min(t.distance(bk) for t in tabs)
OUT["tabs_to_basket"] = tab_d
print("tabs to the basket: %.3f" % tab_d)

# ------------------------------------------------------------ 4. plenum free area at radius r, net of the spokes, on the real cap
pack_top = -21.0
fa = {}
for r in (33.3, 34.0, 35.25, 36.0, 38.0, 40.0, 42.0, 45.0, 50.0):
    zc = under[r] if r in under else None
    if zc is None:
        iv = [i for i in probe_z(cap, r, A) if i[1] > -25]
        zc = min(i[0] for i in iv) if iv else -13.75
    ztop = min(zc, -13.75) if r < 33.75 else zc
    gross = 2 * pi * r * (ztop - pack_top)
    shell = rect_profile(r - 0.05, r + 0.05, pack_top, ztop).revolve()
    blk = sum(s.intersect(shell).Volume() for s in spokes) / 0.1
    fa[r] = (round(gross / 100, 3), round(blk / 100, 3), round((gross - blk) / 100, 3))
    print("  plenum at r %5.2f: height %.2f, gross %.2f cm2, spokes %.3f, net %.2f cm2" % (r, ztop - pack_top, gross / 100, blk / 100, (gross - blk) / 100))
OUT["plenum_free_area"] = {str(k): v for k, v in fa.items()}

# ------------------------------------------------------------ 5. the lip G11 as a straight strip hinged at the lower rib's edge
# tip z where it meets the bore, for cases; the bore's cylinder ends where the measured lower edge starts
cases = []
for lab, hinge_r, hinge_z, tip_len, bore_r in (
        ("cold nominal", 69.0, -24.0, 71.8 - 69.0, 70.85),
        ("cold, frame on the ledge, rib printed 0.3 low", 69.0, -24.35, 2.8, 70.85),
        ("cold, print large + lip cut large", 69.21, -24.0, 2.89, 70.85),
        ("hot 104 C, lip grows as nylon (definition)", 69.5, -24.0, 2.82, 70.85),
        ("hot 104 C, lip grows as silicone 300 ppm/K", 69.5, -24.0, 71.8 * (1 + 300e-6 * 84) - 69.0 * (1 + 110e-6 * 84), 70.85 * (1 + 23.6e-6 * 84)),
        ("hot, silicone, rib low 0.35, cut large 0.3", 69.5, -24.35, 71.8 * (1 + 300e-6 * 84) - 69.0 * (1 + 110e-6 * 84) + 0.3, 70.85 * (1 + 23.6e-6 * 84))):
    span = bore_r - hinge_r
    if tip_len <= span:
        cases.append(dict(case=lab, touches=False))
        continue
    th = acos(span / tip_len)
    tip_z = hinge_z - tip_len * sin(th)          # the lower face of the lip at its tip, straight-strip model
    cases.append(dict(case=lab, fold_deg=round(degrees(th), 1), tip_z=round(tip_z, 2),
                      above_bore_end=round(tip_z - (-26.8), 2)))
    print("  lip %-46s fold %5.1f deg, tip at z %.2f (%.2f above the end of the bore's cylinder z -26.8)" % (lab, degrees(th), tip_z, tip_z + 26.8))
OUT["lip_tip"] = cases
json.dump(OUT, open(os.path.join(HERE, "cp_geom.json"), "w"), indent=1, default=str)
print("written cp_geom.json")
