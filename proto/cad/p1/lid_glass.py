"""PanHalo P1 - lower lid: the glass dome M-D01 (tempered soda-lime glass from a pan-lid factory, to our drawing).

Level: REAL (the drawing for the factory is proto/docs/fig/P1_M-D01_glass_dome.pdf, made by P1_glass_dome_drawing.py; this
solid is the same section revolved). Source: lid definition section 3; P1_r2_lid_numbers.json (glass.*).

The dome is a spherical shell (outer sphere R 172 centred on the axis at z -165.735) cut by two cones through the sphere's
centre: the edge face and the hole wall are square to the glass (as cut in the flat blank). The hole is 92.0 at the INNER
face (its smallest diameter). variant(t, od, dC) draws any glass the arrival check accepts (t 2.8 to 4.2, od 280 to 282,
height C +-2) for the stack checks; the assembly uses the design glass (3.0, 281.0, nominal).
"""
import os
import sys
from math import asin, cos, sin, sqrt

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from lib import Part, Profile  # noqa: E402
from params import GL_CZ, P  # noqa: E402


def glass_profile(t=None, od=None, R=None, cz=None):
    t = P["gl_t"] if t is None else t
    od = P["gl_od"] if od is None else od
    R = P["gl_R"] if R is None else R
    cz = GL_CZ if cz is None else cz
    ri = R - t
    th_e = asin(od / 2 / R)                      # edge face polar angle (outer corner on the OD)
    th_h = asin(P["gl_hole_d"] / 2 / ri)         # hole wall polar angle (smallest dia at the inner face)
    th_m, th_hm = 0.5 * (th_e + th_h), 0.5 * (th_e + th_h)
    pr = Profile("glass")
    pr.pt(R * sin(th_h), cz + R * cos(th_h))
    pr.arc((R * sin(th_m), cz + R * cos(th_m)), (R * sin(th_e), cz + R * cos(th_e)))
    pr.pt(ri * sin(th_e), cz + ri * cos(th_e))
    pr.arc((ri * sin(th_hm), cz + ri * cos(th_hm)), (ri * sin(th_h), cz + ri * cos(th_h)))
    return pr, dict(outer_corner=(R * sin(th_e), cz + R * cos(th_e)), inner_corner=(ri * sin(th_e), cz + ri * cos(th_e)),
                    hole_outer=(R * sin(th_h), cz + R * cos(th_h)), hole_inner=(ri * sin(th_h), cz + ri * cos(th_h)))


def build(Pp=None):
    pr, g = glass_profile()
    s = pr.revolve()
    part = Part("M-D01", "glass-dome", "Glass dome: tempered soda-lime, sphere R 172 outer, %.1f thick, dia %.0f, one hole dia 92.0 at the inner face"
                % (P["gl_t"], P["gl_od"]), "lid", "GLASS", "tempered soda-lime glass", shape=s, density=P["rho"]["GLASS"],
                profiles=[pr], asm_step="L5", asm_dir=(0, 0, -1), asm_with="glass", level="real", owner="lid",
                notes="Factory part (RFQ proto/docs/P1_glass_dome_RFQ.md). Gate G3: no machined part that follows the dome's shape is ordered before "
                      "the factory confirms the section in writing (brief 10.9). Edge points %.2f / %.2f." % (g["inner_corner"][0], g["inner_corner"][1]))
    return [part], g


if __name__ == "__main__":
    parts, g = build()
    p = parts[0]
    print(p.pn, p.shape.isValid(), "%.1f g" % p.mass(), {k: tuple(round(x, 3) for x in v) for k, v in g.items()})
