"""PanHalo P1 - lid group D: dome M-D01 and the rim stack (M-D02 seat ring, M-D03/M-D04 clamp bands,
M-D05 dome clamp ring, SR-01 silicone ring, SR-02/SR-03 dome gaskets, rim hardware BP-16..19/29).

Level: REAL (ready for drawings). Owner: lid engineer. Source of every number: params.py.
Assembled state: gaskets at their squeezed thickness, silicone at 1.5 under the bands (washer stacks).
"""
import os
import sys
from math import cos, radians, sin

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402

from fits import M3  # noqa: E402
from lib import Part, Profile, compound, cut_all, cylinder, polar_xy, rect_profile, ring  # noqa: E402
from params import PARAMS, derive  # noqa: E402


def _arc_pts(G, r0, r1, d, n=60):
    return [(r0 + (r1 - r0) * i / n, G.z_at(r0 + (r1 - r0) * i / n, d)) for i in range(n + 1)]


def dome_profile(P, D):
    G = D["dome"]
    t = P["dome_t"]
    rh = P["dome_hole_r"]
    zf0, zf1 = D["flange_z"]
    r_top, r_in = D["dome_flange_r_top"], D["dome_flange_r_in"]
    ro = P["dome_flange_r_out"]
    pr = Profile("dome")
    pr.pt(rh, G.top(rh))
    rm = 0.5 * (rh + r_top)
    pr.arc((rm, G.top(rm)), (r_top, zf1))                 # outer sphere down to the flange top
    pr.pt(ro, zf1).pt(ro, zf0)                            # flange
    pr.pt(r_in, zf0)
    rm2 = 0.5 * (r_in + rh)
    pr.arc((rm2, G.under(rm2)), (rh, G.under(rh)))       # inner sphere back up to the hole
    return pr


def build(P=None):
    P = P or PARAMS
    D = derive(P)
    G = D["dome"]
    parts = []
    # ------------------------------------------------------------------ dome M-D01
    pr = dome_profile(P, D)
    dome = pr.revolve()
    n, dh, rr = P["dome_holes"]
    holes = []
    for i in range(n):
        x, y = polar_xy(rr, P["dome_hole_angle0"] + 360.0 * i / n)
        holes.append(cylinder(dh / 2, G.under(rr) - 3, G.top(rr) + 3, x, y))
    dome = cut_all(dome, holes)
    parts.append(Part("M-D01", "dome", "Dome, clear polycarbonate R172 x 3.0, hole dia 99, flange r %.1f-%.0f, 12 x dia 10 fall-back holes (taped)" % (
        D["dome_flange_r_in"], P["dome_flange_r_out"]), "lid", "CNC_PLASTIC", "clear polycarbonate, both faces polished",
        shape=dome, density=P["rho_pc"], envelope=pr.revolve(), profiles=[pr], asm_step=22,
        rules=dict(wall=P["dome_t"], hole=dh), notes="no screw holes in the PC; flange flatness 0.3; hole dia 99.0 +0.2/0"))
    # ------------------------------------------------------------------ rim plates
    nin, rin, lin, a_in = P["rim_screw_in"]
    nout, rout, lout, a_out = P["rim_screw_out"]
    ang_in = [a_in + 360.0 * i / nin for i in range(nin)]
    ang_out = [a_out + 360.0 * i / nout for i in range(nout)]

    def holes_at(r, angs, d, z0, z1):
        return [cylinder(d / 2, z0 - 1, z1 + 1, *polar_xy(r, a)) for a in angs]

    h34 = M3.clear_hole("SHEET")
    z0, z1 = D["seat_ring_z"]
    sr = ring(*P["seat_ring_r"], z0, z1)
    sr = cut_all(sr, holes_at(rin, ang_in, h34, z0, z1) + holes_at(rout, ang_out, h34, z0, z1))
    parts.append(Part("M-D02", "seat-ring", "Seat ring 5052 1.0, r %.0f-%.0f, 12 + 16 holes dia 3.4 (also the silicone's cutting template)" % P["seat_ring_r"],
                      "lid", "SHEET", "aluminium 5052-H32, 1.0 mm", shape=sr, density=P["rho_al5052"], profiles=[rect_profile(*P["seat_ring_r"], z0, z1)],
                      asm_step=21, rules=dict(wall=P["seat_ring_t"], hole=h34)))
    z0, z1 = D["band_z"]
    bi = cut_all(ring(*P["band_in_r"], z0, z1), holes_at(rin, ang_in, h34, z0, z1))
    parts.append(Part("M-D03", "band-inner", "Inner silicone clamp band 5052 1.0, r %.0f-%.0f" % P["band_in_r"], "lid", "SHEET", "aluminium 5052-H32, 1.0 mm",
                      shape=bi, density=P["rho_al5052"], profiles=[rect_profile(*P["band_in_r"], z0, z1)], asm_step=21, rules=dict(wall=P["band_t"], hole=h34)))
    bo = cut_all(ring(*P["band_out_r"], z0, z1), holes_at(rout, ang_out, h34, z0, z1))
    parts.append(Part("M-D04", "band-outer", "Outer silicone clamp band 5052 1.0, r %.1f-%.0f" % P["band_out_r"], "lid", "SHEET", "aluminium 5052-H32, 1.0 mm",
                      shape=bo, density=P["rho_al5052"], profiles=[rect_profile(*P["band_out_r"], z0, z1)], asm_step=21, rules=dict(wall=P["band_t"], hole=h34)))
    z0, z1 = D["clamp_z"]
    cr = cut_all(ring(*P["clamp_r"], z0, z1), holes_at(rout, ang_out, h34, z0, z1))
    parts.append(Part("M-D05", "clamp-ring", "Dome clamp ring 5052 1.0, r %.1f-%.0f" % P["clamp_r"], "lid", "SHEET", "aluminium 5052-H32, 1.0 mm",
                      shape=cr, density=P["rho_al5052"], profiles=[rect_profile(*P["clamp_r"], z0, z1)], asm_step=22, rules=dict(wall=P["clamp_t"], hole=h34)))
    # ------------------------------------------------------------------ silicone ring and gaskets (cut by the founder)
    zs0, zs1 = D["sil_z"]
    zc = zs1 - P["sil_clamped_t"]
    (ri, ro), (bi0, bi1), (bo0, bo1) = P["sil_r"], P["band_in_r"], P["band_out_r"]
    spr = Profile("silicone").pts([(ri, zc), (bi1, zc), (bi1 + 0.6, zs0), (bo0 - 0.6, zs0), (bo0, zc), (ro, zc), (ro, zs1), (ri, zs1)])
    sil = cut_all(spr.revolve(), holes_at(rin, ang_in, P["sil_hole_d"], zs0, zs1) + holes_at(rout, ang_out, P["sil_hole_d"], zs0, zs1))
    parts.append(Part("SR-01", "silicone-ring", "Rim silicone ring 2.0 (food-grade sheet, BP-07 2 mm), r %.0f-%.0f, 28 holes dia 8; its underside is the seat plane" % P["sil_r"],
                      "lid", "CUT", "silicone sheet 2 mm, 230 C", shape=sil, density=P["rho_silicone"], profiles=[spr], asm_step=19))
    g = P["contact_gap"]
    z0, z1 = D["gasket_lo_z"]
    parts.append(Part("SR-02", "dome-gasket-lower", "Lower dome gasket 1.6 (BP-08), r %.1f-%.1f, drawn squeezed to %.2f" % (*P["gasket_lo_r"], P["gasket_squeezed_t"]),
                      "lid", "CUT", "silicone sheet 1/16 in", shape=ring(*P["gasket_lo_r"], z0 + g, z1 - g), density=P["rho_silicone"], asm_step=22))
    z0, z1 = D["gasket_up_z"]
    parts.append(Part("SR-03", "dome-gasket-upper", "Upper dome gasket 1.6 (BP-08), r %.1f-%.1f, drawn squeezed to %.2f" % (*P["gasket_up_r"], P["gasket_squeezed_t"]),
                      "lid", "CUT", "silicone sheet 1/16 in", shape=ring(*P["gasket_up_r"], z0 + g, z1 - g), density=P["rho_silicone"], asm_step=22))
    # ------------------------------------------------------------------ hardware (screws from below; nuts on top)
    zb = D["band_z"][0]                                  # band underside: washer under the head below it
    wt = M3.washer[2]
    hw_in, hw_out, m_in, m_out = [], [], 0.0, 0.0
    for a in ang_in:
        x, y = polar_xy(rin, a)
        hw_in += [M3.shcs(lin, x, y, zb - wt, down=False), M3.washer_solid(x, y, zb - wt),
                  M3.washer_solid(x, y, D["band_z"][1] + g, height=D["seat_ring_z"][0] - D["band_z"][1] - 2 * g),
                  M3.nut_solid(x, y, D["seat_ring_z"][1] + g)]
    for a in ang_out:
        x, y = polar_xy(rout, a)
        zsp = D["seat_ring_z"][1] + g
        hw_out += [M3.shcs(lout, x, y, zb - wt, down=False), M3.washer_solid(x, y, zb - wt),
                   M3.washer_solid(x, y, D["band_z"][1] + g, height=D["seat_ring_z"][0] - D["band_z"][1] - 2 * g),
                   M3.spacer_solid(x, y, zsp, P["rim_spacer"][1] - g),
                   M3.washer_solid(x, y, zsp + P["rim_spacer"][1], height=D["clamp_z"][0] - g - (zsp + P["rim_spacer"][1])),
                   M3.nut_solid(x, y, D["clamp_z"][1] + g, nylock=True)]
    m_in = nin * (M3.mass("shcs", lin) + M3.mass("washer") * (1 + P["rim_washer_stack"]) + M3.mass("nut"))
    m_out = nout * (M3.mass("shcs", lout) + M3.mass("washer") * (2 + P["rim_washer_stack"]) + M3.mass("spacer", P["rim_spacer"][1]) + M3.mass("nylock"))
    parts.append(Part("BP-16/18/19", "rim-hardware-inner", "Rim inner circle: %d x M3 x %.0f SHCS from below, washer, 3-washer stop, nut on top (r %.1f)" % (nin, lin, rin),
                      "lid", "BOUGHT", "A2 stainless", shape=compound(hw_in), fixed_mass=m_in, qty=nin, asm_step=21))
    parts.append(Part("BP-16/19/29", "rim-hardware-outer", "Rim outer circle: %d x M3 x %.0f SHCS from below, washer, 3-washer stop, spacer 6 x 5, washer, nylock (r %.1f)" % (nout, lout, rout),
                      "lid", "BOUGHT", "A2 stainless, aluminium spacers", shape=compound(hw_out), fixed_mass=m_out, qty=nout, asm_step=22))
    return parts, D


if __name__ == "__main__":
    parts, D = build()
    tot = 0
    for p in parts:
        m = p.mass()
        tot += m
        print("%-12s %-22s valid %s  %7.1f g" % (p.pn, p.name, p.shape.isValid(), m))
    print("dome + rim: %.1f g" % tot)
