"""PanHalo P1 - lid group K: basket M-K01 (machined 6061, wall 1.0, 114 radial slots), mesh sleeve BP-28,
retainer M-K02.

Level: REAL for the basket body and slots (ready for a drawing); the snap/detent detail with the cartridge
is set at the interface (bead position) and finished by the lid engineer with the cap. Source: params.py.

Inside shape of CAD V4 kept: drum r 73.65 inside, rim top -19.4, flange top -35.65 at r 50 falling 1.0
outward, cone food-side line r 41 -> 50 (38 deg), dish underside -43.0 (food room 30.0).
The wall grows into the food side only under the flange (0.65 mm) and inward elsewhere.
"""
import os
import sys
from math import cos, pi, radians, sin, sqrt, tan

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402

from lib import Part, Profile, box, compound, cut_all, poly_profile, rot, sector  # noqa: E402
from params import PARAMS, derive  # noqa: E402


def _flange_top(P, r):
    return P["bk_flange_top_z"] - P["bk_flange_slope"] * (r - 50.0) / 24.0


def _flange_under(P, r):
    return _flange_top(P, r) - P["bk_t"]


def basket_geom(P, D):
    """Key points of the basket meridian (r, z)."""
    c = D["bk_cone"]
    t = P["bk_t"]
    (ax, az), _ = P["bk_cone_outer"]
    ang = c["ang"]
    # outer cone line meets the sloped flange underside
    r = ax
    for _ in range(60):
        z_line = az + (r - ax) * tan(ang)
        f = z_line - _flange_under(P, r)
        r -= f / (tan(ang) + P["bk_flange_slope"] / 24.0)
    r_oc = r
    z_oc = az + (r_oc - ax) * tan(ang)
    # inner cone line meets the sloped flange top and the dish floor
    Ai, d = c["Ai"], c["d"]
    s = c["s_corner"]
    for _ in range(60):
        rr, zz = Ai[0] + s * d[0], Ai[1] + s * d[1]
        f = zz - _flange_top(P, rr)
        s -= f / (d[1] + P["bk_flange_slope"] / 24.0 * d[0])
    corner = (Ai[0] + s * d[0], Ai[1] + s * d[1])
    floor = (Ai[0] + c["s_floor"] * d[0], D["bk_dish_floor_z"])
    return dict(r_oc=r_oc, z_oc=z_oc, corner=corner, floor=floor, s_corner_sloped=s)


def basket_profile(P, D):
    g = basket_geom(P, D)
    ri, t = P["bk_r_in"], P["bk_t"]
    ro = ri + t
    zt = P["bk_top_z"]
    zd = P["bk_dish_under_z"]
    (ax, az), _ = P["bk_cone_outer"]
    bh, bl, bz = P["bk_bead"]
    rl, zl = P["bk_ledge"]
    zb0 = zt - bz
    pts = [(0.0, zd), (ax, zd), (g["r_oc"], g["z_oc"]), (ro, _flange_under(P, ro)), (ro, zt), (ri, zt),
           (ri, zb0), (ri - bh, zb0 - bh), (ri - bh, zb0 - bl + bh), (ri, zb0 - bl)]
    if P["bk_ledge_style"] == "solid":
        pts += [(ri, zl), (rl, zl), (rl, _flange_top(P, rl))]
    else:                                       # 'lip': 1.0 ledge with an undercut below (lathe)
        pts += [(ri, zl), (rl, zl), (rl, zl - 1.0), (ri, zl - 1.0), (ri, _flange_top(P, ri))]
    pts += [g["corner"], g["floor"], (0.0, D["bk_dish_floor_z"])]
    pr = Profile("basket")
    fil = {(rl, _flange_top(P, rl)): 0.5, g["corner"]: 0.4, g["floor"]: 0.5, (ri, zl): 0.3}
    for p in pts:
        pr.pt(p[0], p[1], fil.get(p, 0.0))
    return pr, g


def build(P=None):
    P = P or PARAMS
    D = derive(P)
    c = D["bk_cone"]
    t = P["bk_t"]
    pr, g = basket_profile(P, D)
    solid = pr.revolve()
    # ---- key notches in the rim (for the cap's key ribs, as V4)
    kw, kd = P["bk_key_notch"]
    ri = P["bk_r_in"]
    notches = [rot(box(ri - 0.6, ri + t + 0.1, -kw / 2, kw / 2, P["bk_top_z"] - kd, P["bk_top_z"] + 0.2), a) for a in P["bk_keys"]]
    solid = cut_all(solid, notches)
    envelope = solid
    # ---- radial slots: stadium footprint (vertical cutter dia 1.5) from r_lo to r_hi on the inner surface
    w = P["bk_slot_w"]
    n = D["bk_slots"]["n"]
    r1, r2 = c["r_lo"] + w / 2, c["r_hi"] - w / 2          # centres of the end circles (plan)
    za = P["bk_dish_under_z"] - 0.5
    zb = c["z_hi"] + 1.5
    slot0 = cq.Workplane("XY").workplane(offset=za).center(0.5 * (r1 + r2), 0).slot2D(r2 - r1 + w, w, 0).extrude(zb - za).val()
    cutters = [rot(slot0, P["bk_slot_angle0"] + 360.0 * i / n) for i in range(n)]
    v0 = solid.Volume()
    solid = solid.cut(compound(cutters))
    removed = v0 - solid.Volume()
    D["bk_removed_mm3"] = removed
    D["bk_open_cad_mm2"] = removed / t                   # face area on the inner surface (V4 measure)
    parts = []
    parts.append(Part("M-K01", "basket", "Basket, machined 6061 wall %.1f: drum %.1f inside, flange, cone r 41-50 with %d radial slots %.1f wide, dish dia 82, ledge, detent bead, 3 key notches" % (
        t, 2 * ri, n, w), "lid", "CNC_METAL", "aluminium 6061-T6, clear anodised", shape=solid, density=P["rho_al6061"],
        envelope=envelope, profiles=[pr], asm_step=28, asm_dir=(0, 0, 1),
        rules=dict(wall=t, web=D["bk_slots"]["web_in"], hole=w),
        notes="turned (lathe) + 3-axis milled slots; the detent bead and the solid ledge are reachable from above with a lollipop cutter if no lathe"))
    # ---- mesh sleeve on the cone's inner surface (two layers of 40 mesh)
    Ai, d, n_in = c["Ai"], c["d"], c["n_in"]
    gg = P["contact_gap"]
    s0, s1 = c["s_floor"] + 0.5, g["s_corner_sloped"] - 0.4
    mt = P["mesh_t"]
    pts = []
    for s, off in ((s0, gg), (s1, gg), (s1, gg + mt), (s0, gg + mt)):
        pts.append((Ai[0] + s * d[0] + off * n_in[0], Ai[1] + s * d[1] + off * n_in[1]))
    mpr = poly_profile(pts, "mesh")
    mesh = mpr.revolve()
    mesh_area = pi * (pts[0][0] + pts[1][0]) * (s1 - s0) / 100.0
    parts.append(Part("BP-28", "mesh-sleeve", "Flame-trap sleeve, two layers of 304 40-mesh cloth on the cone's inside (%.1f cm2 of cloth per layer)" % mesh_area,
                      "lid", "CUT", "304 woven wire cloth 40 mesh", shape=mesh, density=P["rho_mesh"], asm_step=24))
    # ---- retainer M-K02: split ring 304 0.5 at the top of the cone, springing outward onto the mesh
    rt, rw = P["mesh_retainer"]
    s_r = c["s_hi"] + 0.35
    rr = Ai[0] + s_r * d[0] + (gg + mt + gg) * n_in[0]
    zr = Ai[1] + s_r * d[1] + (gg + mt + gg) * n_in[1]
    # horizontal annulus whose outer edge touches the mesh surface at (rr, zr): outer radius at its top face
    ret = poly_profile([(rr - rw, zr), (rr - 0.05 - rt / tan(c["ang"]), zr), (rr - 0.05, zr + rt), (rr - rw, zr + rt)], "retainer").revolve()
    ret = ret.cut(sector(0, 80, zr - 1, zr + 2, 90.0, 4.0))            # the split
    parts.append(Part("M-K02", "mesh-retainer", "Mesh retainer: split spring ring 304 0.5, %.1f wide, sprung against the mesh at the top of the cone" % rw,
                      "lid", "SHEET", "304 stainless 0.5 mm", shape=ret, density=P["rho_304"], asm_step=24, rules=dict(wall=rt)))
    return parts, D


if __name__ == "__main__":
    parts, D = build()
    for p in parts:
        print("%-7s %-14s valid %s  %6.1f g" % (p.pn, p.name, p.shape.isValid(), p.mass()))
    s = D["bk_slots"]
    print("slots: %d, analytic surface area %.2f cm2, from the CAD (removed volume / wall) %.2f cm2" % (s["n"], s["face_mm2"] / 100, D["bk_open_cad_mm2"] / 100))
